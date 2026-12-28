"""IR85 R3 enclosure. Run in Python 3.11 with manifold3d 4, numpy, trimesh.
Coordinates are in mm. X right, Y towards the IR emitters, Z up.
"""
from pathlib import Path
import manifold3d as md
import numpy as np
import trimesh

M=md.Manifold
out=Path(__file__).resolve().parent
holes=[(x,64-y) for x in (3.7,36.3) for y in (36.5,60.3)]
ledge=6.0
pcbz=ledge+1.6
split=pcbz+4.4
top=23.5
wall=2
clearance=.6
pilot=2.05

def shell(z,h,extra,r):
    sketch=md.CrossSection.square((40+2*extra-2*r,64+2*extra-2*r),True).offset(r,quality=48)
    return sketch.extrude(h).translate((20,32,z))

def post(x,y,z,r,h):
    return M.cylinder(h,r,quality=48).translate((x,y,z))

def build():
    base=shell(0,split,wall+clearance,3.2)-shell(wall,split,clearance,1.2)
    lid=shell(split,top-split,wall+clearance,3.2)-shell(split-1,top-split-wall+1,clearance,1.2)
    for x,y in holes:
        base+=post(x,y,1.8,2.95,ledge-1.8)
        base-=post(x,y,1.7,pilot/2,6)
        lid+=post(x,y,pcbz+.08,2.95,top-pcbz-.12)
        lid-=post(x,y,pcbz-1,1.5,top)
        lid-=post(x,y,top-1.25,2.62,2)
    for x in (8,16,24,32):
        aperture=post(0,0,0,3.25,7).rotate((-90,0,0)).translate((x,62,split))
        base-=aperture
        lid-=aperture
    wire=M.cube((9,6,5.6),True).translate((20,-1,split))
    base-=wire
    lid-=wire
    lid-=post(20,12.75,top-4,5,6)
    lid-=post(32.43,15,top-4,3.15,6)
    lid-=post(20,12.75,top-.5,7.3,1)-post(20,12.75,top-.6,6.6,1.5)
    for y in (44,48,52):
        for direction in (-1,1):
            lid-=M.cube((10,1.3,1),True).rotate((0,0,-direction*24)).translate((20+direction*4.4,y,top))
    # Shallow IR85 legend
    glyphs=['a g d h i','a b f g e k','a b c d e f g','a f g c d']
    seg={'a':(0,6,4,6),'b':(4,6,4,3),'c':(4,3,4,0),'d':(0,0,4,0),'e':(0,0,0,3),'f':(0,3,0,6),'g':(0,3,4,3),'h':(2,0,2,6),'i':(2,0,2,6),'k':(1,3,4,0)}
    for j,glyph in enumerate(glyphs):
        for s in (['a','d','h'] if not j else glyph.split()):
            x,y,u,v=seg[s]
            lid-= (post(9+j*6+x,27+y,top-.5,.49,1)+post(9+j*6+u,27+v,top-.5,.49,1)).hull()
    return base,lid

if __name__=='__main__':
    base,lid=build()
    pcb=M.cube((40,64,1.6)).translate((0,0,ledge))
    assert (base^lid).volume()<1e-5
    for part in (base,lid):
        assert (part^pcb).volume()<1e-5
    for name,m in [('base',base),('lid',lid.rotate((180,0,0)).translate((0,64,top)))]:
        mesh=m.to_mesh()
        t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
        assert t.is_volume and len(m.decompose())==1 and t.is_watertight
        t.apply_translation(-t.bounds[0])
        t.export(out/(name+'.stl'))
        test=trimesh.load(out/(name+'.stl'))
        assert test.is_volume and test.is_watertight
        print(name,t.extents,t.volume,len(t.faces))
