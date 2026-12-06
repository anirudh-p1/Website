Dürer's Problem
An interactive simulation

Take a cardboard box, and cut along its edges until can you lay the whole thing flat on the ground in one connected piece. 

For a cube, there are eleven ways to do this. In 1525, Renaissance artist Albrecht Dürer drew flat 'nets' for all kinds of different 3D shapes, showing how they could be folded up into solid shapes.

Now flip his idea around.

Suppose you are given any convex 3D polyhedron, convex meaning there are no dents in the surface. 

Can you always cut along its edges, to make a connected unfolded piece that lies completely flat, without any two faces overlapping?

This is called Dürer's Problem.

```html interactive

<div id="durer-lab">
<style>
#durer-lab{font:14px/1.45 system-ui,sans-serif;color:#302e29;background:#f5f2eb;padding:16px;border-radius:14px}
#durer-lab *{box-sizing:border-box}
#durer-lab h2{font-size:22px;margin:0 0 4px}
#durer-lab h3{font-size:14px;margin:0 0 7px}
#durer-lab p{color:#716d63;margin:4px 0 12px}
#durer-lab .dl-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
#durer-lab .dl-panel{background:#fff;border:1px solid #e5dfd3;border-radius:10px;padding:12px;min-width:0}
#durer-lab canvas{display:block;width:100%;height:310px;border:1px solid #e7e1d6;border-radius:8px;background:#fbfaf7;touch-action:none}
#durer-lab button{border:0;border-radius:7px;padding:8px 11px;margin:2px 3px 2px 0;background:#a64e36;color:white;font-weight:600;cursor:pointer}
#durer-lab button.secondary{background:#eee9df;color:#38352e}
#durer-lab button.active{background:#594d3c;color:white;outline:2px solid #d6b76e}
#durer-lab button:disabled{opacity:.4;cursor:not-allowed}
#durer-lab .tools{display:flex;flex-wrap:wrap;gap:3px;margin:7px 0}
#durer-lab .hint{font-size:12px;color:#817b70}
#durer-lab .status{background:#f1eee7;border-radius:8px;padding:10px;margin-top:9px;min-height:42px}
#durer-lab .stats{display:flex;gap:15px;flex-wrap:wrap;font-size:12px;color:#777267;margin:9px 0}
#durer-lab .stats b{color:#302e29}
#durer-lab .wide{grid-column:1/-1}
#durer-lab input[type=range]{width:100%;accent-color:#a64e36}
#durer-lab .legend{font-size:12px;color:#716d63;display:flex;gap:14px;flex-wrap:wrap;margin-top:7px}
#durer-lab .dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:4px}
@media(max-width:650px){#durer-lab .dl-grid{grid-template-columns:1fr}#durer-lab .wide{grid-column:auto}}
</style>

<h2>The polyhedron workshop</h2>
<p>Make a solid. Change its shape. Then see whether you can unfold it into one flat piece.</p>

<div class="dl-grid">
 <section class="dl-panel">
  <h3>Your workshop</h3>
  <div class="tools">
   <button id="dl-pull" class="active">Pull vertex</button>
   <button id="dl-cut" class="secondary">Cut corner</button>
   <button id="dl-split" class="secondary">Split face</button>
  </div>
  <div class="hint" id="dl-instruction">Drag a vertex to move it. The solid will be adjusted to remain convex.</div>
  <div class="tools">
   <button id="dl-undo" class="secondary">↶ Undo</button>
   <button id="dl-redo" class="secondary">↷ Redo</button>
   <button id="dl-reset" class="secondary">Reset solid</button>
  </div>
  <div class="stats" id="dl-stats"></div>
  <div class="status" id="dl-status">Select a vertex and drag it to reshape the cube.</div>
  <p class="hint">Tip: rotate the solid by dragging empty space. Select a vertex to see it highlighted.</p>
 </section>

 <section class="dl-panel">
  <h3>Your solid</h3>
  <canvas id="dl-solid"></canvas>
  <div class="hint">Gold dot = selected vertex. Drag empty space to rotate.</div>
 </section>

 <section class="dl-panel wide">
  <h3>Find a net</h3>
  <p>The algorithm tries different ways of choosing which edges to cut and which to keep as hinges.</p>
  <div class="tools">
   <button id="dl-search">Find a net</button>
   <button id="dl-another" class="secondary">Try another net</button>
  </div>
  <div class="stats" id="dl-netstats"></div>
  <canvas id="dl-net"></canvas>
  <div class="legend">
   <span><i class="dot" style="background:#b58a32"></i>Hinge</span>
   <span><i class="dot" style="background:#a64e36"></i>Cut edge</span>
   <span><i class="dot" style="background:#d64a3d"></i>Overlapping face</span>
  </div>
  <div class="status" id="dl-netstatus">Build a shape and ask the algorithm to find a net.</div>
 </section>
</div>

<script>
(()=>{
const root=document.getElementById('durer-lab');
if(root.dataset.init)return;root.dataset.init='1';
const $=id=>root.querySelector('#dl-'+id);
const clone=x=>JSON.parse(JSON.stringify(x));
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const len=a=>Math.hypot(...a);
const unit=a=>{let n=len(a)||1;return a.map(x=>x/n)};
const ek=(a,b)=>a<b?a+','+b:b+','+a;
let V=[],F=[],edges=[],adj=[],mode='pull',selected=-1;
let rx=-.45,ry=.65,drag=null,net=null,netTree=new Set(),bad=[];
let undoStack=[],redoStack=[],searchCount=0;

function cube(){
 V=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]];
 F=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]];
}
function status(s){$('status').textContent=s}
function netstatus(s){$('netstatus').textContent=s}
function save(){
 undoStack.push({V:clone(V),F:clone(F)});if(undoStack.length>40)undoStack.shift();redoStack=[];
 updateHistory();
}
function updateHistory(){$('undo').disabled=!undoStack.length;$('redo').disabled=!redoStack.length}
function rebuild(){
 edges=[];adj=F.map(()=>[]);let map=new Map();
 F.forEach((f,fi)=>f.forEach((a,i)=>{
  let b=f[(i+1)%f.length],k=ek(a,b);
  if(!map.has(k))map.set(k,[]);
  map.get(k).push({face:fi,a,b});
 }));
 for(const [k,uses] of map){
  if(uses.length!==2)throw Error('The surface is no longer closed.');
  edges.push({key:k,a:uses[0].a,b:uses[0].b,uses});
  adj[uses[0].face].push({face:uses[1].face,a:uses[0].a,b:uses[0].b,key:k});
  adj[uses[1].face].push({face:uses[0].face,a:uses[0].a,b:uses[0].b,key:k});
 }
 // Closedness and convexity checks.
 let seen=new Set([0]),q=[0];
 while(q.length){let i=q.shift();for(const a of adj[i])if(!seen.has(a.face)){seen.add(a.face);q.push(a.face)}}
 if(seen.size!==F.length)throw Error('The faces are disconnected.');
 for(const f of F){
  let p=V[f[0]],n=unit(cross(sub(V[f[1]],p),sub(V[f[2]],p)));
  let d=V.map(x=>dot(sub(x,p),n));
  if(d.some(x=>x>1e-5)&&d.some(x=>x< -1e-5))throw Error('That edit would make the solid non-convex.');
 }
 if(V.some(p=>p.some(x=>!Number.isFinite(x))))throw Error('Invalid vertex position.');
 net=null;bad=[];netTree.clear();
 $('stats').innerHTML='<span><b>'+V.length+'</b> vertices</span><span><b>'+edges.length+'</b> edges</span><span><b>'+F.length+'</b> faces</span>';
 $('netstats').textContent='Run the search to inspect a net.';
 drawSolid();drawNet();
}
function safeEdit(fn){
 let old={V:clone(V),F:clone(F)};
 try{save();fn();rebuild();status('Solid updated. Try another edit or search for a net.')}
 catch(e){V=old.V;F=old.F;try{rebuild()}catch(_){}status('Edit not applied: '+e.message)}
}
function project(p){
 let cy=Math.cos(ry),sy=Math.sin(ry),cx=Math.cos(rx),sx=Math.sin(rx);
 let x=p[0]*cy-p[2]*sy,z=p[0]*sy+p[2]*cy;
 return [x,p[1]*cx-z*sx,p[1]*sx+z*cx];
}
function canvas(c){
 let r=c.getBoundingClientRect(),d=devicePixelRatio||1;
 c.width=Math.max(1,r.width*d);c.height=Math.max(1,r.height*d);
 let ctx=c.getContext('2d');ctx.setTransform(d,0,0,d,0,0);return {ctx,w:r.width,h:r.height};
}
function screenPoints(){
 let pts=V.map(project),m=Math.max(1,...pts.flatMap(p=>[Math.abs(p[0]),Math.abs(p[1])])),c=$('solid'),r=c.getBoundingClientRect(),s=Math.min(r.width,r.height)*.34/m;
 return pts.map(p=>[r.width/2+p[0]*s,r.height/2-p[1]*s,p[2]]);
}
function drawSolid(){
 let {ctx,w,h}=canvas($('solid'));ctx.clearRect(0,0,w,h);
 if(!V.length)return;
 let P=screenPoints();
 let faces=F.map((f,i)=>({f,i,z:f.reduce((s,id)=>s+P[id][2],0)/f.length})).sort((a,b)=>a.z-b.z);
 faces.forEach(({f})=>{
  ctx.beginPath();f.forEach((id,j)=>{let p=P[id];j?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1])});ctx.closePath();
  ctx.fillStyle='rgba(188,166,126,.23)';ctx.fill();ctx.strokeStyle='#bcb3a2';ctx.lineWidth=1;ctx.stroke();
 });
 edges.forEach(e=>{
  let a=P[e.a],b=P[e.b];ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.strokeStyle='#615d54';ctx.lineWidth=1.6;ctx.stroke();
 });
 P.forEach((p,i)=>{
  ctx.beginPath();ctx.arc(p[0],p[1],i===selected?6:3.5,0,Math.PI*2);
  ctx.fillStyle=i===selected?'#b58a32':'#a64e36';ctx.fill();
 });
}
function localFaces(){
 return F.map(f=>{
  let p=V[f[0]],u=unit(sub(V[f[1]],p)),n=unit(cross(sub(V[f[1]],p),sub(V[f[2]],p))),w=cross(n,u);
  return f.map(id=>{let d=sub(V[id],p);return [dot(d,u),dot(d,w)]});
 });
}
function center(p){return [p.reduce((s,x)=>s+x[0],0)/p.length,p.reduce((s,x)=>s+x[1],0)/p.length]}
function reflect(p,a,b){
 let d=sub(b,a),t=((p[0]-a[0])*d[0]+(p[1]-a[1])*d[1])/dot(d,d);
 let f=[a[0]+t*d[0],a[1]+t*d[1]];return [2*f[0]-p[0],2*f[1]-p[1]];
}
function placeChild(parentPoly,child,link,locals){
 let pf=F[link.parent],cf=F[child],ia=pf.indexOf(link.a),ib=pf.indexOf(link.b),ja=cf.indexOf(link.a),jb=cf.indexOf(link.b);
 let A=parentPoly[ia],B=parentPoly[ib],C=locals[child][ja],D=locals[child][jb];
 let angle=Math.atan2(B[1]-A[1],B[0]-A[0])-Math.atan2(D[1]-C[1],D[0]-C[0]);
 let cs=Math.cos(angle),sn=Math.sin(angle);
 let out=locals[child].map(p=>{let x=p[0]-C[0],y=p[1]-C[1];return [A[0]+x*cs-y*sn,A[1]+x*sn+y*cs]});
 let side=p=>(B[0]-A[0])*(p[1]-A[1])-(B[1]-A[1])*(p[0]-A[0]);
 if(side(center(parentPoly))*side(center(out))>0)out=out.map(p=>reflect(p,A,B));
 return out;
}
function overlaps(a,b){
 for(const poly of [a,b])for(let i=0;i<poly.length;i++){
  let p=poly[i],q=poly[(i+1)%poly.length],axis=unit([-(q[1]-p[1]),q[0]-p[0]]);
  let x=a.map(v=>dot(v,axis)),y=b.map(v=>dot(v,axis));
  if(Math.min(Math.max(...x),Math.max(...y))-Math.max(Math.min(...x),Math.min(...y))<=1e-6)return false;
 }
 return true;
}
function collision(polys){
 let hits=[];
 for(let i=0;i<polys.length;i++)for(let j=i+1;j<polys.length;j++)if(overlaps(polys[i],polys[j]))hits.push([i,j]);
 return hits;
}
function randomTree(){
 let start=Math.floor(Math.random()*F.length),seen=new Set([start]),tree=new Set(),q=[start];
 while(q.length){
  let f=q.shift(),links=adj[f].slice().sort(()=>Math.random()-.5);
  for(const a of links)if(!seen.has(a.face)){seen.add(a.face);tree.add(a.key);q.push(a.face)}
 }
 return tree;
}
function flatten(tree){
 let locals=localFaces(),placed=new Map([[0,locals[0]]]),q=[0];
 while(q.length){
  let p=q.shift();
  for(const a of adj[p])if(tree.has(a.key)&&!placed.has(a.face)){
   placed.set(a.face,placeChild(placed.get(p),a.face,{...a,parent:p},locals));q.push(a.face);
  }
 }
 if(placed.size!==F.length)return null;
 return F.map((_,i)=>placed.get(i));
}
function search(){
 let best=null,bestHits=Infinity,bestTree=null;
 for(let i=0;i<500;i++){
  let tree=randomTree(),polys=flatten(tree);if(!polys)continue;
  let hits=collision(polys);
  if(hits.length<bestHits){best=polys;bestHits=hits.length;bestTree=tree}
  if(!hits.length)break;
 }
 net=best;bad=best?collision(best):[];netTree=bestTree||new Set();searchCount++;
 $('netstats').innerHTML='<span><b>'+netTree.size+'</b> hinges</span><span><b>'+bad.length+'</b> overlapping face pairs</span><span><b>500</b> candidate trees tried at most</span>';
 drawNet();drawSolid();
 if(net&&bad.length===0)netstatus('Found a non-overlapping net! Try another arrangement to see a different possible unfolding.');
 else if(net)netstatus('The best candidate still overlaps in '+bad.length+' face pair(s). That does not prove the solid has no net: the search may simply not have found one.');
 else netstatus('Could not unfold this mesh.');
}
function drawNet(){
 let {ctx,w,h}=canvas($('net'));ctx.clearRect(0,0,w,h);
 if(!net){ctx.fillStyle='#817b70';ctx.fillText('Your net will appear here.',16,25);return}
 let all=net.flat(),xs=all.map(p=>p[0]),ys=all.map(p=>p[1]),minX=Math.min(...xs),maxX=Math.max(...xs),minY=Math.min(...ys),maxY=Math.max(...ys);
 let s=Math.min((w-44)/Math.max(maxX-minX,.01),(h-44)/Math.max(maxY-minY,.01));
 let ox=(w-(maxX-minX)*s)/2-minX*s,oy=(h-(maxY-minY)*s)/2+maxY*s;
 let xy=p=>[ox+p[0]*s,oy-p[1]*s];
 net.forEach((poly,i)=>{
  ctx.beginPath();poly.forEach((p,j)=>{let q=xy(p);j?ctx.lineTo(...q):ctx.moveTo(...q)});ctx.closePath();
  ctx.fillStyle=bad.some(pair=>pair.includes(i))?'rgba(214,74,61,.27)':'rgba(190,166,126,.26)';
  ctx.fill();ctx.strokeStyle='#b9b0a0';ctx.stroke();
  let c=xy(center(poly));ctx.fillStyle='#403d36';ctx.font='12px system-ui';ctx.textAlign='center';ctx.fillText('Face '+i,c[0],c[1]);
 });
 edges.forEach(e=>{
  let f=e.uses[0].face,face=F[f],a=xy(net[f][face.indexOf(e.a)]),b=xy(net[f][face.indexOf(e.b)]);
  ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);
  ctx.strokeStyle=netTree.has(e.key)?'#b58a32':'#a64e36';ctx.lineWidth=netTree.has(e.key)?3:1.7;ctx.stroke();
 });
}
function selectMode(m){
 mode=m;['pull','cut','split'].forEach(x=>$(x).classList.toggle('active',x===m));
 $('instruction').textContent={
  pull:'Drag a vertex to move it. The solid is checked for convexity.',
  cut:'Click a vertex to truncate that corner and create a new face.',
  split:'Click a face to divide it into triangular faces.'
 }[m];
}
$('pull').onclick=()=>selectMode('pull');
$('cut').onclick=()=>selectMode('cut');
$('split').onclick=()=>selectMode('split');
$('undo').onclick=()=>{
 if(!undoStack.length)return;redoStack.push({V:clone(V),F:clone(F)});
 let s=undoStack.pop();V=s.V;F=s.F;selected=-1;rebuild();status('Undid the last operation.');updateHistory();
};
$('redo').onclick=()=>{
 if(!redoStack.length)return;undoStack.push({V:clone(V),F:clone(F)});
 let s=redoStack.pop();V=s.V;F=s.F;selected=-1;rebuild();status('Restored the operation.');updateHistory();
};
$('reset').onclick=()=>{save();cube();selected=-1;rebuild();status('Back to the original cube.')};
$('search').onclick=search;$('another').onclick=search;

function truncateVertex(v){
 let incident=F.filter(f=>f.includes(v));
 if(incident.length<3)throw Error('That vertex does not have enough incident faces.');
 let newIds=new Map(),t=.28;
 function cut(a){let k=ek(v,a);if(!newIds.has(k)){newIds.set(k,V.length);V.push(V[v].map((x,i)=>x*(1-t)+V[a][i]*t))}return newIds.get(k)}
 F=F.map(f=>{
  if(!f.includes(v))return f;
  let out=[];
  for(let i=0;i<f.length;i++){
   let cur=f[i],prev=f[(i+f.length-1)%f.length],next=f[(i+1)%f.length];
   if(cur===v){out.push(cut(prev),cut(next))}
   else out.push(cur);
  }
  return out;
 });
 let ids=[...newIds.values()],c=ids.reduce((a,id)=>a.map((x,i)=>x+V[id][i]/ids.length),[0,0,0]);
 let normal=unit(sub(c,V[v])),u=unit(sub(V[ids[0]],c)),w=cross(normal,u);
 ids.sort((a,b)=>Math.atan2(dot(sub(V[a],c),w),dot(sub(V[a],c),u))-Math.atan2(dot(sub(V[b],c),w),dot(sub(V[b],c),u)));
 F.push(ids);V.splice(v,1);
 // Re-index after deleting the old vertex.
 F=F.map(f=>f.map(id=>id>v?id-1:id));
}
function splitFace(fi){
 let f=F[fi],c=f.reduce((a,id)=>a.map((x,i)=>x+V[id][i]/f.length),[0,0,0]),id=V.length;
 V.push(c);
 let tris=f.map((a,i)=>[a,f[(i+1)%f.length],id]);
 F.splice(fi,1,...tris);
}
function nearestFace(x,y){
 let best=-1,dist=Infinity,P=screenPoints();
 F.forEach((f,i)=>{
  let c=f.reduce((a,id)=>[a[0]+P[id][0]/f.length,a[1]+P[id][1]/f.length],[0,0]),d=Math.hypot(c[0]-x,c[1]-y);
  if(d<dist){dist=d;best=i}
 });
 return best;
}
const canvas3=$('solid');
canvas3.addEventListener('pointerdown',e=>{
 let r=canvas3.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,P=screenPoints(),best=-1,d=19;
 P.forEach((p,i)=>{let z=Math.hypot(p[0]-x,p[1]-y);if(z<d){d=z;best=i}});
 if(mode==='cut'&&best>=0){safeEdit(()=>truncateVertex(best));return}
 if(mode==='split'){let fi=nearestFace(x,y);safeEdit(()=>splitFace(fi));return}
 if(mode==='pull'&&best>=0){selected=best;drag={kind:'vertex',id:best,x:e.clientX,y:e.clientY};drawSolid();return}
 drag={kind:'rotate',x:e.clientX,y:e.clientY};
 canvas3.setPointerCapture(e.pointerId);
});
canvas3.addEventListener('pointermove',e=>{
 if(!drag)return;
 if(drag.kind==='rotate'){
  ry+=(e.clientX-drag.x)*.009;rx+=(e.clientY-drag.y)*.009;
  drag.x=e.clientX;drag.y=e.clientY;drawSolid();return;
 }
 if(drag.kind==='vertex'){
  let id=drag.id,old=clone(V),p=project(V[id]);
  let scale=Math.min(canvas3.clientWidth,canvas3.clientHeight)*.34/Math.max(1,...V.flatMap(v=>project(v).slice(0,2).map(Math.abs)));
  let dx=(e.clientX-drag.x)/scale,dy=-(e.clientY-drag.y)/scale;
  let cy=Math.cos(ry),sy=Math.sin(ry),cx=Math.cos(rx),sx=Math.sin(rx);
  // Convert screen-plane movement back into a world-space movement.
  let world=[dx*cy+dy*sy*sx,dy*cx,-dx*sy+dy*sy*cx];
  V[id]=V[id].map((x,i)=>x+world[i]);
  try{rebuild();drag={kind:'vertex',id,x:e.clientX,y:e.clientY};}
  catch(_){V=old;rebuild()}
 }
});
canvas3.addEventListener('pointerup',()=>{
 if(drag?.kind==='vertex'){save();status('Vertex moved. The solid remains convex.')}
 drag=null;
});
canvas3.addEventListener('pointercancel',()=>drag=null);

cube();rebuild();updateHistory();
})();
</script>
</div>


```
