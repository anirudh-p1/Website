Dürer's Problem
An interactive simulation

Take a cardboard box, and cut along its edges until can you lay the whole thing flat on the ground in one connected piece. 

For a cube, there are eleven ways to do this. In 1525, Renaissance artist Albrecht Dürer drew flat 'nets' for all kinds of different 3D shapes, showing how they could be folded up into solid shapes.

Now flip his idea around.

Suppose you are given any convex 3D polyhedron, convex meaning there are no dents in the surface. 

Can you always cut along its edges, to make a connected unfolded piece that lies completely flat, without any two faces overlapping?

This is called Dürer's Problem.

```html interactive


<div id="durer">
<style>
#durer{font:13px system-ui,sans-serif;color:#302e29;background:#f5f2eb;padding:12px;border-radius:12px}
#durer *{box-sizing:border-box}
#durer .top{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:9px}
#durer button{border:0;border-radius:6px;padding:7px 11px;background:#a64e36;color:white;cursor:pointer;font:inherit}
#durer button.alt{background:#e9e4d9;color:#38352e}
#durer button.active{background:#574b3b;color:white}
#durer button:disabled{opacity:.4}
#durer .tools{display:flex;gap:5px;flex-wrap:wrap}
#durer .views{display:grid;grid-template-columns:1fr 1fr;gap:9px}
#durer .view{min-width:0}
#durer .viewhead{display:flex;justify-content:space-between;align-items:center;margin:0 0 5px}
#durer canvas{width:100%;height:290px;display:block;background:#fbfaf7;border:1px solid #e5dfd3;border-radius:7px;touch-action:none}
#durer .controls{display:flex;align-items:center;gap:8px;margin-top:9px;flex-wrap:wrap}
#durer input{accent-color:#a64e36;flex:1;min-width:100px}
#durer .status{font-size:12px;color:#716d63;margin-top:8px;min-height:17px}
#durer .small{font-size:11px;color:#817b70}
@media(max-width:600px){#durer .views{grid-template-columns:1fr}#durer canvas{height:260px}}
</style>

<div class="top">
 <div class="tools">
  <button class="active" id="du-pull">Move vertex</button>
  <button class="alt" id="du-cut">Cut corner</button>
  <button class="alt" id="du-split">Split face</button>
 </div>
 <div class="tools">
  <button class="alt" id="du-undo">Undo</button>
  <button class="alt" id="du-redo">Redo</button>
  <button class="alt" id="du-reset">Reset</button>
 </div>
</div>

<div class="views">
 <div class="view">
  <div class="viewhead"><b>Solid</b><span class="small">Drag to rotate</span></div>
  <canvas id="du-solid"></canvas>
 </div>
 <div class="view">
  <div class="viewhead"><b>Unfolding</b><span class="small">Top view</span></div>
  <canvas id="du-net"></canvas>
 </div>
</div>

<div class="controls">
 <button id="du-find">Find net</button>
 <button id="du-play" class="alt">Play</button>
 <button id="du-pause" class="alt">Pause</button>
 <input id="du-time" type="range" min="0" max="1000" value="0">
 <span class="small" id="du-percent">0%</span>
 <label class="small">Speed <input id="du-speed" type="range" min="1" max="5" value="2" style="width:65px;vertical-align:middle"></label>
</div>
<div class="status" id="du-status">Drag a vertex, cut a corner, or split a face.</div>

<script>
(()=>{
const root=document.getElementById('durer');
if(root.dataset.ready)return;root.dataset.ready='1';
const $=id=>root.querySelector('#du-'+id);
const clone=x=>JSON.parse(JSON.stringify(x));
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const length=a=>Math.hypot(...a);
const unit=a=>{let n=length(a)||1;return a.map(x=>x/n)};
const edgeKey=(a,b)=>a<b?a+','+b:b+','+a;
let V=[],F=[],edges=[],adj=[],mode='pull',selected=-1;
let rx=-.45,ry=.65,drag=null,tree=new Set(),folds=[],progress=0,playing=false;
let history=[],future=[],raf=0,lastFrame=0;

function say(s){$('status').textContent=s}
function cube(){
 V=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]];
 F=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]];
}
function save(){history.push({V:clone(V),F:clone(F)});if(history.length>40)history.shift();future=[];buttons()}
function buttons(){$('undo').disabled=!history.length;$('redo').disabled=!future.length}
function normal(f){
 return unit(cross(sub(V[f[1]],V[f[0]]),sub(V[f[2]],V[f[0]])));
}
function rebuild(){
 edges=[];adj=F.map(()=>[]);let map=new Map();
 F.forEach((f,fi)=>f.forEach((a,i)=>{
  let b=f[(i+1)%f.length],k=edgeKey(a,b);
  if(!map.has(k))map.set(k,[]);
  map.get(k).push({face:fi,a,b});
 }));
 for(const [key,uses] of map){
  if(uses.length!==2)throw Error('Invalid surface');
  edges.push({key,a:uses[0].a,b:uses[0].b,uses});
  for(let i=0;i<2;i++){
   let p=uses[i],c=uses[1-i];
   adj[p.face].push({face:c.face,a:p.a,b:p.b,key});
  }
 }
 let seen=new Set([0]),q=[0];
 while(q.length){let f=q.shift();for(const a of adj[f])if(!seen.has(a.face)){seen.add(a.face);q.push(a.face)}}
 if(seen.size!==F.length)throw Error('Disconnected faces');
 for(let fi=0;fi<F.length;fi++){
  let p=V[F[fi][0]],n=normal(F[fi]);
  let ds=V.map(v=>dot(sub(v,p),n));
  if(ds.some(x=>x>1e-5)&&ds.some(x=>x< -1e-5))throw Error('That edit would make the solid non-convex');
 }
 tree.clear();folds=[];progress=0;playing=false;cancelAnimationFrame(raf);
 $('time').value=0;$('percent').textContent='0%';
 draw();buttons();
}
function safeEdit(fn){
 let before={V:clone(V),F:clone(F)};
 try{save();fn();rebuild();say('')}
 catch(e){V=before.V;F=before.F;try{rebuild()}catch(_){}say(e.message)}
}
function project(p){
 let cy=Math.cos(ry),sy=Math.sin(ry),cx=Math.cos(rx),sx=Math.sin(rx);
 let x=p[0]*cy-p[2]*sy,z=p[0]*sy+p[2]*cy;
 return [x,p[1]*cx-z*sx,p[1]*sx+z*cx];
}
function canvas(id){
 let c=$(id),r=c.getBoundingClientRect(),d=window.devicePixelRatio||1;
 c.width=Math.max(1,r.width*d);c.height=Math.max(1,r.height*d);
 let ctx=c.getContext('2d');ctx.setTransform(d,0,0,d,0,0);
 return {ctx,w:r.width,h:r.height};
}
function drawSolid(points){
 let {ctx,w,h}=canvas('solid');ctx.clearRect(0,0,w,h);
 let P=points.map(project);
 let max=Math.max(1,...P.flatMap(p=>[Math.abs(p[0]),Math.abs(p[1])])),
 s=Math.min(w,h)*.34/max;
 let xy=P.map(p=>[w/2+p[0]*s,h/2-p[1]*s]);
 let order=F.map((f,i)=>({f,z:f.reduce((a,id)=>a+P[id][2],0)/f.length})).sort((a,b)=>a.z-b.z);
 order.forEach(({f})=>{
  ctx.beginPath();f.forEach((id,j)=>{let p=xy[id];j?ctx.lineTo(...p):ctx.moveTo(...p)});ctx.closePath();
  ctx.fillStyle='rgba(188,166,126,.24)';ctx.fill();ctx.strokeStyle='#aaa18f';ctx.stroke();
 });
 edges.forEach(e=>{
  let a=xy[e.a],b=xy[e.b];ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);
  ctx.strokeStyle=tree.has(e.key)?'#b58a32':'#615d54';ctx.lineWidth=tree.has(e.key)?2.7:1.3;ctx.stroke();
 });
 xy.forEach((p,i)=>{
  ctx.beginPath();ctx.arc(p[0],p[1],i===selected?6:3,0,Math.PI*2);
  ctx.fillStyle=i===selected?'#b58a32':'#a64e36';ctx.fill();
 });
 return {xy,w,h};
}
function drawNet(points){
 let {ctx,w,h}=canvas('net');ctx.clearRect(0,0,w,h);
 let P=points;
 let rootFace=F[0],origin=V[rootFace[0]],u=unit(sub(V[rootFace[1]],origin)),n=normal(rootFace),v=cross(n,u);
 let coords=P.map(p=>[dot(sub(p,origin),u),dot(sub(p,origin),v)]);
 let xs=coords.map(p=>p[0]),ys=coords.map(p=>p[1]);
 let minX=Math.min(...xs),maxX=Math.max(...xs),minY=Math.min(...ys),maxY=Math.max(...ys);
 let s=Math.min((w-32)/Math.max(maxX-minX,.01),(h-32)/Math.max(maxY-minY,.01));
 let ox=(w-(maxX-minX)*s)/2-minX*s,oy=(h-(maxY-minY)*s)/2+maxY*s;
 let xy=p=>[ox+p[0]*s,oy-p[1]*s];
 F.forEach((f,i)=>{
  ctx.beginPath();f.forEach((id,j)=>{let p=xy(coords[id]);j?ctx.lineTo(...p):ctx.moveTo(...p)});ctx.closePath();
  ctx.fillStyle='rgba(190,166,126,.22)';ctx.fill();ctx.strokeStyle='#aaa18f';ctx.lineWidth=1;ctx.stroke();
 });
 edges.forEach(e=>{
  let a=xy(coords[e.a]),b=xy(coords[e.b]);
  ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);
  ctx.strokeStyle=tree.has(e.key)?'#b58a32':'#a64e36';ctx.lineWidth=tree.has(e.key)?2.5:1.4;ctx.stroke();
 });
}
function draw(points=V){drawSolid(points);drawNet(points)}
function rotateAround(p,a,b,angle){
 let axis=unit(sub(b,a)),x=sub(p,a),c=Math.cos(angle),s=Math.sin(angle);
 let r=x.map((z,i)=>z*c+cross(axis,x)[i]*s+axis[i]*dot(axis,x)*(1-c));
 return r.map((z,i)=>z+a[i]);
}
function makeTree(){
 let start=Math.floor(Math.random()*F.length),seen=new Set([start]),q=[start],t=new Set();
 while(q.length){
  let f=q.shift(),links=adj[f].slice().sort(()=>Math.random()-.5);
  for(const a of links)if(!seen.has(a.face)){seen.add(a.face);q.push(a.face);t.add(a.key)}
 }
 return t;
}
function buildTransforms(t,amount){
 let transforms=new Array(F.length),rootId=0;
 transforms[rootId]=p=>p;
 let q=[rootId],done=new Set([rootId]);
 while(q.length){
  let parent=q.shift(),pn=normal(F[parent]);
  for(const link of adj[parent]){
   if(!t.has(link.key)||done.has(link.face))continue;
   let child=link.face,cn=normal(F[child]),axis=unit(sub(V[link.b],V[link.a]));
   let target=pn.map(x=>-x);
   let theta=Math.atan2(dot(axis,cross(cn,target)),dot(cn,target));
   let parentTransform=transforms[parent];
   transforms[child]=p=>parentTransform(rotateAround(p,V[link.a],V[link.b],theta*amount));
   done.add(child);q.push(child);
  }
 }
 if(done.size!==F.length)return null;
 return transforms;
}
function transformedPoints(t,amount){
 let T=buildTransforms(t,amount);if(!T)return null;
 let facePoints=F.map((f,i)=>f.map(id=>T[i](V[id])));
 return {T,facePoints};
}
function satOverlap(a,b){
 for(const poly of [a,b])for(let i=0;i<poly.length;i++){
  let p=poly[i],q=poly[(i+1)%poly.length],axis=unit([-(q[1]-p[1]),q[0]-p[0]]);
  let x=a.map(v=>dot(v,axis)),y=b.map(v=>dot(v,axis));
  if(Math.min(Math.max(...x),Math.max(...y))-Math.max(Math.min(...x),Math.min(...y))<1e-5)return false;
 }
 return true;
}
function countOverlaps(facePoints){
 let origin=V[F[0][0]],u=unit(sub(V[F[0][1]],origin)),v=cross(normal(F[0]),u);
 let polys=facePoints.map(poly=>poly.map(p=>[dot(sub(p,origin),u),dot(sub(p,origin),v)]));
 let hits=0;
 for(let i=0;i<polys.length;i++)for(let j=i+1;j<polys.length;j++)if(satOverlap(polys[i],polys[j]))hits++;
 return hits;
}
function findNet(){
 pause();
 let best=null,bestTree=null,bestHits=Infinity;
 for(let i=0;i<350;i++){
  let t=makeTree(),result=transformedPoints(t,1);
  if(!result)continue;
  let hits=countOverlaps(result.facePoints);
  if(hits<bestHits){best=result;bestTree=t;bestHits=hits}
  if(hits===0)break;
 }
 if(!best){say('Could not build a spanning tree.');return}
 tree=bestTree;folds=best.facePoints;progress=0;
 $('time').value=0;$('percent').textContent='0%';draw();
 say(bestHits===0?'':'Best candidate still overlaps. Try another net.');
 if(bestHits===0)say('');
}
function frame(now){
 if(!playing)return;
 if(!lastFrame)lastFrame=now;
 let speed=Number($('speed').value);
 progress=Math.min(1,progress+(now-lastFrame)*speed*.00023);
 lastFrame=now;
 $('time').value=Math.round(progress*1000);$('percent').textContent=Math.round(progress*100)+'%';
 let result=transformedPoints(tree,progress);
 if(result)draw(result.facePoints.flatMap((p,i)=>p.map((v,j)=>({id:F[i][j],v}))).reduce((arr,x)=>{arr[x.id]=x.v;return arr},Array(V.length)));
 if(progress>=1){playing=false;return}
 raf=requestAnimationFrame(frame);
}
function play(){
 if(!tree.size){findNet();if(!tree.size)return}
 if(progress>=1)progress=0;
 playing=true;lastFrame=0;raf=requestAnimationFrame(frame);
}
function pause(){playing=false;cancelAnimationFrame(raf)}
$('find').onclick=()=>{findNet()};
$('play').onclick=play;$('pause').onclick=pause;
$('time').oninput=()=>{
 pause();progress=Number($('time').value)/1000;
 $('percent').textContent=Math.round(progress*100)+'%';
 if(tree.size){let result=transformedPoints(tree,progress);if(result){
  let pts=V.map((p,id)=>p);
  result.T.forEach((fn,fi)=>F[fi].forEach(id=>{pts[id]=fn(V[id])}));
  draw(pts);
 }}
};
$('pull').onclick=()=>setMode('pull');
$('cut').onclick=()=>setMode('cut');
$('split').onclick=()=>setMode('split');
function setMode(m){
 mode=m;['pull','cut','split'].forEach(x=>$(x).classList.toggle('active',x===m));
}
$('undo').onclick=()=>{
 if(!history.length)return;future.push({V:clone(V),F:clone(F)});
 let s=history.pop();V=s.V;F=s.F;selected=-1;rebuild();buttons();
};
$('redo').onclick=()=>{
 if(!future.length)return;history.push({V:clone(V),F:clone(F)});
 let s=future.pop();V=s.V;F=s.F;selected=-1;rebuild();buttons();
};
$('reset').onclick=()=>{save();cube();selected=-1;rebuild();say('')};

function cutCorner(id){
 let incident=F.filter(f=>f.includes(id));
 if(incident.length<3)throw Error('Cannot cut this vertex.');
 let ids=new Map(),t=.25;
 function cut(a){
  let k=edgeKey(id,a);
  if(!ids.has(k)){ids.set(k,V.length);V.push(V[id].map((x,i)=>x*(1-t)+V[a][i]*t))}
  return ids.get(k);
 }
 F=F.map(f=>{
  if(!f.includes(id))return f;
  let out=[];
  for(let i=0;i<f.length;i++){
   let cur=f[i];
   if(cur===id){out.push(cut(f[(i+f.length-1)%f.length]),cut(f[(i+1)%f.length]))}
   else out.push(cur);
  }
  return out;
 });
 let ring=[...ids.values()],c=ring.reduce((a,k)=>a.map((x,i)=>x+V[k][i]/ring.length),[0,0,0]);
 let n=unit(sub(c,V[id])),u=unit(sub(V[ring[0]],c)),v=cross(n,u);
 ring.sort((a,b)=>Math.atan2(dot(sub(V[a],c),v),dot(sub(V[a],c),u))-Math.atan2(dot(sub(V[b],c),v),dot(sub(V[b],c),u)));
 F.push(ring);V.splice(id,1);F=F.map(f=>f.map(x=>x>id?x-1:x));
}
function splitFace(id){
 let f=F[id],c=f.reduce((a,k)=>a.map((x,i)=>x+V[k][i]/f.length),[0,0,0]),n=V.length;V.push(c);
 F.splice(id,1,...f.map((a,i)=>[a,f[(i+1)%f.length],n]));
}
function getPoints(){
 let c=$('solid'),r=c.getBoundingClientRect(),P=V.map(project);
 let m=Math.max(1,...P.flatMap(p=>[Math.abs(p[0]),Math.abs(p[1])])),s=Math.min(r.width,r.height)*.34/m;
 return P.map(p=>[r.width/2+p[0]*s,r.height/2-p[1]*s]);
}
const c=$('solid');
c.addEventListener('pointerdown',e=>{
 let r=c.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,P=getPoints(),id=-1,d=18;
 P.forEach((p,i)=>{let z=Math.hypot(p[0]-x,p[1]-y);if(z<d){d=z;id=i}});
 if(mode==='cut'&&id>=0){safeEdit(()=>cutCorner(id));return}
 if(mode==='split'){
  let face=F.map((f,i)=>({i,p:f.reduce((a,k)=>[a[0]+P[k][0]/f.length,a[1]+P[k][1]/f.length],[0,0])})).sort((a,b)=>Math.hypot(a.p[0]-x,a.p[1]-y)-Math.hypot(b.p[0]-x,b.p[1]-y))[0];
  safeEdit(()=>splitFace(face.i));return;
 }
 if(mode==='pull'&&id>=0){
  selected=id;save();drag={kind:'vertex',id,x:e.clientX,y:e.clientY};draw();c.setPointerCapture(e.pointerId);return;
 }
 drag={kind:'rotate',x:e.clientX,y:e.clientY};c.setPointerCapture(e.pointerId);
});
c.addEventListener('pointermove',e=>{
 if(!drag)return;
 if(drag.kind==='rotate'){
  ry+=(e.clientX-drag.x)*.009;rx+=(e.clientY-drag.y)*.009;
  drag.x=e.clientX;drag.y=e.clientY;draw();return;
 }
 let id=drag.id,old=clone(V),scale=Math.min(c.clientWidth,c.clientHeight)*.34/Math.max(1,...V.flatMap(v=>project(v).slice(0,2).map(Math.abs)));
 let dx=(e.clientX-drag.x)/scale,dy=-(e.clientY-drag.y)/scale;
 let cy=Math.cos(ry),sy=Math.sin(ry),cx=Math.cos(rx),sx=Math.sin(rx);
 V[id]=V[id].map((x,i)=>x+[dx*cy+dy*sy*sx,dy*cx,-dx*sy+dy*sy*cx][i]);
 try{rebuild();drag={kind:'vertex',id,x:e.clientX,y:e.clientY}}
 catch(_){V=old;rebuild()}
});
c.addEventListener('pointerup',()=>{drag=null});
c.addEventListener('pointercancel',()=>{drag=null});
window.addEventListener('resize',()=>draw());

cube();rebuild();buttons();
})();
</script>
</div>



```
