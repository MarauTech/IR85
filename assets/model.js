(async()=>{
 const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d'),slide=document.querySelector('#explode');
 let yaw=-.48,pitch=.74,drag=null,frame=0;
 async function read(name,lid){
  const res=await fetch('case/'+name+'.stl');
  if(!res.ok)throw Error('STL');
  const bytes=new DataView(await res.arrayBuffer()),triangles=[];
  for(let i=0;i<bytes.getUint32(80,true);i++){
   const at=84+i*50,vec=k=>[0,4,8].map(j=>bytes.getFloat32(at+k+j,true));
   const [x,y,z]=vec(0);
   triangles.push({lid,n:[x,lid?-y:y,lid?-z:z],p:[12,24,36].map(k=>{
    const [a,b,c]=vec(k);return [a-22.6,lid?34.6-b:b-34.6,lid?11.5-c:c-12]
   })});
  }
  return triangles;
 }
 try{
 const mesh=(await Promise.all([read('base',false),read('lid',true)])).flat();
 function draw(){
  frame=0;
  const u=Math.cos(yaw),v=Math.sin(yaw),c=Math.cos(pitch),s=Math.sin(pitch),gap=slide.value*.18;
  function rotate([x,y,z],dz=0){
   const t=x*v+y*u;return [x*u-y*v,t*c+(z+dz)*s,-t*s+(z+dz)*c]
  }
  const scale=7.15-gap*.046;
  const width=840,height=650;
  const image=ctx.createImageData(width,height),rgba=image.data;
  const depth=new Float32Array(width*height).fill(-Infinity);
  for(const f of mesh){
   const [x,y,z]=rotate(f.n);if(z<0.0001)continue;
   const [[ax,ay,az],[bx,by,bz],[cx,cy,cz]]=f.p.map(p=>{
    const [u,v,w]=rotate(p,f.lid?gap:-gap);return [420+u*scale,325-v*scale,w]
   });
   const light=.5+.46*Math.max(0,-x*.45+y*.6+z*.66)+.07*z;
   const [red,green,blue]=(f.lid?[255,185,69]:[131,157,175]).map(a=>a*light);
   const denom=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy);
   if(Math.abs(denom)<1e-8)continue;
   const left=Math.max(0,Math.floor(Math.min(ax,bx,cx))),right=Math.min(width-1,Math.ceil(Math.max(ax,bx,cx)));
   const top=Math.max(0,Math.floor(Math.min(ay,by,cy))),bottom=Math.min(height-1,Math.ceil(Math.max(ay,by,cy)));
   for(let j=top;j<=bottom;j++)for(let i=left;i<=right;i++){
    const u=((by-cy)*(i-cx)+(cx-bx)*(j-cy))/denom, v=((cy-ay)*(i-cx)+(ax-cx)*(j-cy))/denom;
    if(u<-.00001||v<-.00001||u+v>1.00001)continue;
    const d=u*az+v*bz+(1-u-v)*cz,idx=j*width+i;
    if(d<=depth[idx])continue;
    depth[idx]=d;rgba[4*idx]=red;rgba[4*idx+1]=green;rgba[4*idx+2]=blue;rgba[4*idx+3]=255;
   }
  }
  ctx.putImageData(image,0,0);
  canvas.dataset.ready='true';
 }
 function refresh(){if(!frame)frame=requestAnimationFrame(draw)}
 canvas.onpointerdown=e=>{drag=[e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId)};
 canvas.onpointermove=e=>{if(!drag)return;yaw+=(e.clientX-drag[0])*.012;pitch+=(e.clientY-drag[1])*.012;drag=[e.clientX,e.clientY];refresh()};
 canvas.onlostpointercapture=canvas.onpointerup=canvas.onpointercancel=()=>drag=null;
 slide.oninput=refresh;document.querySelector('#reset').onclick=()=>{yaw=-.48;pitch=.74;slide.value=36;refresh()};draw();
 }catch{const img=new Image();img.src='assets/case.png';img.alt='Obudowa IR85';img.style.width='100%';canvas.replaceWith(img);slide.parentElement.hidden=true;slide.parentElement.style.display='none'}
})();
