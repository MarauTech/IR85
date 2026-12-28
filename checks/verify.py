"""Run with python checks/verify.py. Static checks do not replace a bench test."""
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import re, struct, hashlib

root=Path(__file__).resolve().parents[1]
fw=root/'firmware'
binary=b''
for row in (fw/'Pilot-8MHz.hex').read_text().splitlines():
    b=bytes.fromhex(row[1:])
    assert sum(b)%256==0 and b[0]+5==len(b)
    if b[3]==0:
        assert int.from_bytes(b[1:3],'big')==len(binary)
        binary+=b[4:-1]
assert len(binary)==4164 and binary in (fw/'program.bin').read_bytes()
assert hashlib.sha256((fw/'program.bin').read_bytes()).hexdigest() in (fw/'program.py').read_text()
assert binary==bytes(map(int,re.search(r'tv\[\]=\{([^}]+)',(fw/'program.c').read_text())[1].strip(',').split(',')))
# These addresses apply to the bundled AVR image only.
def word(i):
    return int.from_bytes(binary[i:i+2],'little')
duration=0
for i in range(113):
    p=word(30+2*i)
    freq,num,bits=binary[p:p+3]
    table=word(p+3)
    assert 256<=p<3700 and 1<=bits<=4 and num>0 and 256<=table<3700
    for j in range(num):
        ix=sum(((binary[p+5+k//8]>>(7-k%8))&1)<<(bits-1-k%bits) for k in range(j*bits,(j+1)*bits))
        a=table+4*ix
        assert a+3<3700 and word(a)>0
        duration+=(word(a)+word(a+2))/100000
print('EU table: 113 entries, nominal duration %.2fs'%(duration+113*.25))
for name,width,height in [('IR85-R3',40,64),('Flash85-A',48,38),('Flash85-B',68,50),('Flash85-C',76,54)]:
    folder=root/'hardware'/name
    pcb=(folder/(name+'.kicad_pcb')).read_text()
    assert pcb.count('(')==pcb.count(')')
    with ZipFile(folder/'Gerber.zip') as archive:
        assert archive.testzip() is None
        files={n:archive.read(n).decode('ascii') for n in archive.namelist()}
        for ext in ['GTL','GBL','GTO','GBO','GTS','GBS','GKO']:
            data,=[v for n,v in files.items() if n.endswith('.'+ext)]
            assert 'M02*' in data
        scale=10**int(re.search('FSLAX4([56])',data)[1])
        x,y=zip(*[(int(x),int(y)) for x,y in re.findall(r'X(-?\d+)Y(-?\d+)D0[12]',data)])
        assert (max(x)-min(x),max(y)-min(y))==(width*scale,height*scale)
        holes=[v for n,v in files.items() if n.lower().endswith('.drl')]
        assert len(holes)==2
        drills=sum(len(re.findall('^X',v,re.M)) for v in holes)
        assert drills==pcb.count('(drill '),(drills,name)
        print(name,width,height,drills,'drills')
for part in ['lid','base']:
    stl=(root/'case'/(part+'.stl')).read_bytes()
    size=struct.unpack_from('<I',stl,80)[0]
    assert len(stl)==84+50*size
    edges=Counter()
    for i in range(size):
        xyz=struct.unpack_from('<9f',stl,96+50*i)
        a,b,c=xyz[:3],xyz[3:6],xyz[6:]
        for edge in [(a,b),(b,c),(c,a)]:
            edges[tuple(sorted(edge))]+=1
    assert set(edges.values())=={2}
    print(part,size,'triangles, closed mesh')
with ZipFile(fw/'IR85-EU.zip') as z:
    for name in z.namelist():
        assert z.read(name)==((root if name.endswith('NOTICE.md') else fw)/Path(name).name).read_bytes()
print('OK')
