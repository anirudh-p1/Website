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
#durer-lab {
  --paper:#FAF9F6;--ink:#1E1E1E;--muted:#77736B;
  --line:#E5E2DC;--rust:#B45635;--gold:#D5A24E;
  background:var(--paper);color:var(--ink);
  padding:16px;border-radius:9px;
  font:14px/1.5 system-ui,sans-serif;
}
#durer-lab *{box-sizing:border-box}
#durer-lab .card{
  background:white;border:1px solid var(--line);
  border-radius:7px;padding:15px;margin-bottom:12px;
}
#durer-lab .heading{font-weight:650;margin-bottom:10px}
#durer-lab .controls{display:flex;gap:18px;flex-wrap:wrap}
#durer-lab .control{flex:1;min-width:170px}
#durer-lab input[type=range]{width:100%;accent-color:var(--rust)}
#durer-lab .value{
  color:var(--rust);font:600 14px ui-monospace,monospace;
}
#durer-lab .stage{
  border:1px solid var(--line);border-radius:6px;
  background:#FDFCFB;overflow:hidden;
}
#durer-lab canvas{width:100%;height:310px;display:block;touch-action:none;cursor:grab}
#durer-lab canvas:active{cursor:grabbing}
#durer-lab .net{
  width:100%;height:auto;display:block;
  background:#FDFCFB;border:1px solid var(--line);border-radius:6px;
}
#durer-lab button{
  border:1px solid var(--rust);border-radius:5px;
  padding:7px 12px;background:var(--rust);color:white;
  font:600 13px system-ui;cursor:pointer;
}
#durer-lab button.alt{background:white;color:var(--rust)}
#durer-lab button:hover{filter:brightness(.94)}
#durer-lab .actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:11px}
#durer-lab .hint{font-size:12px;color:var(--muted);margin-top:8px}
#durer-lab .stats{display:flex;gap:20px;flex-wrap:wrap;margin-top:12px;color:var(--muted);font-size:12px}
#durer-lab .stats strong{color:var(--ink);font:600 14px ui-monospace,monospace}
#durer-lab .status{
  background:var(--paper);border:1px solid var(--line);
  border-radius:5px;padding:10px 12px;margin-top:10px;font-size:13px;
}
#durer-lab .legend{display:flex;gap:15px;flex-wrap:wrap;margin-top:9px;color:var(--muted);font-size:12px}
#durer-lab .key{display:inline-block;width:17px;height:3px;vertical-align:middle;margin-right:4px}
#durer-lab .small{font-size:12px;color:var(--muted)}
@media(max-width:500px){#durer-lab{padding:9px}#durer-lab canvas{height:260px}}
</style>

<div class="card">
  <div class="heading">1. Choose your solid</div>
  <div class="controls">
    <div class="control">
      <label for="du-sides">Sides around the base</label>
      <div class="value" id="du-n">5</div>
      <input id="du-sides" type="range" min="3" max="9" value="5">
    </div>
  </div>
  <div class="stats">
    <span>Vertices <strong id="du-v">10</strong></span>
    <span>Edges <strong id="du-e">15</strong></span>
    <span>Faces <strong id="du-f">7</strong></span>
  </div>
</div>

<div class="card">
  <div class="heading">2. Cut your solid</div>
  <div class="stage">
    <canvas id="du-3d" aria-label="Rotatable three-dimensional prism. Click edges to cut them."></canvas>
  </div>
  <div class="hint">Drag to rotate the solid. Click an edge to cut it. Click it again to reconnect it.</div>
  <div class="legend">
    <span><i class="key" style="background:#B45635"></i>Cut</span>
    <span><i class="key" style="background:#D5A24E"></i>Connected hinge</span>
  </div>
  <div class="actions">
    <button id="du-reset">Reset cuts</button>
    <button class="alt" id="du-view">Reset rotation</button>
    <button class="alt" id="du-all">Cut every edge</button>
  </div>
</div>

<div class="card">
  <div class="heading">3. Unfold it</div>
  <div class="controls">
    <div class="control">
      <label for="du-unfold">Amount unfolded</label>
      <div class="value" id="du-amount">100%</div>
      <input id="du-unfold" type="range" min="0" max="100" value="100">
    </div>
  </div>
  <svg id="du-net" class="net" viewBox="0 0 640 440" role="img" aria-label="Calculated unfolding of the prism. Overlapping faces are highlighted red."></svg>
  <div class="legend">
    <span><i class="key" style="background:#B45635"></i>Cut edge / collision</span>
    <span><i class="key" style="background:#D5A24E"></i>Hinge</span>
    <span><i class="key" style="background:#B9B2A7"></i>Face boundary</span>
  </div>
  <div class="status" id="du-status" aria-live="polite"></div>
  <div class="actions">
    <button id="du-flat">Unfold completely</button>
    <button class="alt" id="du-fold">Fold back up</button>
  </div>
</div>

<div class="card">
  <div class="heading">4. What have you discovered?</div>
  <div class="stats">
    <span>Connected groups <strong id="du-groups">1</strong></span>
    <span>Hinges used <strong id="du-hinges">6</strong></span>
    <span>Overlapping pairs <strong id="du-collisions">0</strong></span>
  </div>
  <p class="small">
    A net must contain every face, with the faces connected along edges.
    But being connected isn't enough: the unfolded faces must not overlap.
    Try to find a set of cuts that produces a single, non-overlapping net.
  </p>
</div>

<script>
(()=>{
const root=document.getElementById("durer-lab");
if(root.dataset.ready)return;
root.dataset.ready="1";
const $=id=>root.querySelector("#"+id);
const canvas=$("du-3d"),ctx=canvas.getContext("2d"),svg=$("du-net");
const NS="http://www.w3.org/2000/svg";
let n=5,vertices=[],edges=[],faces=[],adj={},cuts=new Set();
let yaw=-.55,pitch=.45,down=null,dragged=false;
let unfold=1,layout=[],collisions=[],treeEdges=new Set(),groups=1;

const edgeKey=(a,b)=>[a,b].sort((x,y)=>x-y).join(":");
const add=(tag,attrs,parent=svg)=>{
 const el=document.createElementNS(NS,tag);
 for(const [k,v] of Object.entries(attrs))el.setAttribute(k,v);
 parent.appendChild(el);return el;
};
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
const cross=(a,b)=>a[0]*b[1]-a[1]*b[0];
const len=a=>Math.hypot(a[0],a[1]);
const norm=a=>{let l=len(a)||1;return[a[0]/l,a[1]/l]};
const mix=(a,b,t)=>[a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t];

function build(){
 vertices=[];edges=[];faces=[];adj={};cuts=new Set();
 for(let r=0;r<2;r++)for(let i=0;i<n;i++){
  const a=2*Math.PI*i/n+Math.PI/2;
  vertices.push([1.2*Math.cos(a),r?0.85:-0.85,1.2*Math.sin(a)]);
 }
 const vi=(r,i)=>r*n+(i+n)%n;
 const faceDefs=[];
 faceDefs.push({name:"Bottom",ids:Array.from({length:n},(_,i)=>vi(0,n-i-1))});
 faceDefs.push({name:"Top",ids:Array.from({length:n},(_,i)=>vi(1,i))});
 for(let i=0;i<n;i++)faceDefs.push({
  name:"Side "+(i+1),
  ids:[vi(0,i),vi(0,i+1),vi(1,i+1),vi(1,i)]
 });
 for(let f=0;f<faceDefs.length;f++){
  const def=faceDefs[f],p=def.ids.map(i=>vertices[i]);
  const origin=p[0];
  const u=norm3(sub3(p[1],origin));
  const normal=norm3(cross3(sub3(p[1],origin),sub3(p[2],origin)));
  const v=cross3(normal,u);
  const local=def.ids.map(id=>{
   const d=sub3(vertices[id],origin);
   return [dot3(d,u),dot3(d,v)];
  });
  faces.push({...def,local,edges:[]});
 }
 function register(a,b,face,localA,localB){
  const k=edgeKey(a,b);
  if(!adj[k])adj[k]=[];
  adj[k].push({face, a,b,localA,localB});
 }
 for(let fi=0;fi<faces.length;fi++){
  const f=faces[fi];
  for(let j=0;j<f.ids.length;j++){
   const a=f.ids[j],b=f.ids[(j+1)%f.ids.length],k=edgeKey(a,b);
   register(a,b,fi,j,(j+1)%f.ids.length);
   f.edges.push(k);
  }
 }
 for(const [k,entries] of Object.entries(adj)){
  const [a,b]=k.split(":").map(Number);
  edges.push({a,b,k,entries});
 }
 // Keep a simple tree as the starting net: one side strip with caps.
 const keep=new Set([
  edgeKey(0,1),
  edgeKey(n, n+1),
  edgeKey(0,n)
 ]);
 for(const e of edges)if(!keep.has(e.k))cuts.add(e.k);
 $("du-n").textContent=n;
 $("du-v").textContent=vertices.length;
 $("du-e").textContent=edges.length;
 $("du-f").textContent=faces.length;
 update();
}

function sub3(a,b){return a.map((x,i)=>x-b[i])}
function dot3(a,b){return a.reduce((s,x,i)=>s+x*b[i],0)}
function cross3(a,b){return[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]}
function norm3(a){const l=Math.hypot(...a)||1;return a.map(x=>x/l)}

function rotate3(p){
 let [x,y,z]=p,cy=Math.cos(yaw),sy=Math.sin(yaw);
 [x,z]=[x*cy-z*sy,x*sy+z*cy];
 let cp=Math.cos(pitch),sp=Math.sin(pitch);
 [y,z]=[y*cp-z*sp,y*sp+z*cp];
 return[x,y,z];
}
let projected=[];
function project(p){
 const q=rotate3(p),depth=q[2]+4.8;
 return {x:canvas.clientWidth/2+q[0]*235/depth,
 y:canvas.clientHeight/2-q[1]*235/depth,z:q[2]};
}
function resize(){
 const r=canvas.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);
 canvas.width=r.width*d;canvas.height=r.height*d;
 ctx.setTransform(d,0,0,d,0,0);draw3d();
}
function draw3d(){
 const w=canvas.clientWidth,h=canvas.clientHeight;
 if(!w||!h)return;
 ctx.clearRect(0,0,w,h);
 projected=vertices.map(project);
 const ordered=faces.map((f,i)=>{
  const ps=f.ids.map(id=>projected[id]);
  return {i,ps,z:ps.reduce((s,p)=>s+p.z,0)/ps.length};
 }).sort((a,b)=>a.z-b.z);
 for(const f of ordered){
  ctx.beginPath();f.ps.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));
  ctx.closePath();
  ctx.fillStyle=f.i===0?"#E9E3D9":f.i===1?"#F2E6D4":"#F8F3EB";
  ctx.fill();ctx.strokeStyle="#D9D3C9";ctx.lineWidth=1;ctx.stroke();
 }
 for(const e of edges){
  const a=projected[e.a],b=projected[e.b];
  ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);
  ctx.strokeStyle=cuts.has(e.k)?"#B45635":"#D5A24E";
  ctx.lineWidth=cuts.has(e.k)?3:2.5;ctx.stroke();
 }
 for(const p of projected){
  ctx.beginPath();ctx.arc(p.x,p.y,3,0,Math.PI*2);
  ctx.fillStyle="#1E1E1E";ctx.fill();
 }
}

function transformFace(face, edgeEntry, targetA,targetB, parentCentre){
 const pA=face.local[edgeEntry.localA],pB=face.local[edgeEntry.localB];
 const axis=norm(sub(pB,pA)),perp=[-axis[1],axis[0]];
 const qAxis=norm(sub(targetB,targetA)),qPerp=[-qAxis[1],qAxis[0]];
 const centre=face.local.reduce((s,p)=>[s[0]+p[0]/face.local.length,s[1]+p[1]/face.local.length],[0,0]);
 const h=dot(sub(centre,pA),perp);
 const parentSide=Math.sign(cross(sub(targetB,targetA),sub(parentCentre,targetA)))||1;
 const sign= -parentSide*(Math.sign(h)||1);
 return face.local.map(p=>{
  const d=sub(p,pA),t=dot(d,axis),v=dot(d,perp)*sign;
  return [targetA[0]+qAxis[0]*t+qPerp[0]*v,
          targetA[1]+qAxis[1]*t+qPerp[1]*v];
 });
}

function getLayout(){
 const placed=Array(faces.length).fill(null);
 const parent=Array(faces.length).fill(-1);
 const used=new Set();
 const components=[];
 const hingeEdges=edges.filter(e=>!cuts.has(e.k));
 for(let start=0;start<faces.length;start++){
  if(placed[start])continue;
  placed[start]=faces[start].local.map(p=>p.slice());
  const queue=[start],component=[];
  while(queue.length){
   const fi=queue.shift();component.push(fi);
   const f=faces[fi];
   for(const k of f.edges){
    if(cuts.has(k))continue;
    const e=adj[k];
    const other=e.find(x=>x.face!==fi);
    if(!other||placed[other.face])continue;
    const here=e.find(x=>x.face===fi);
    const ia=faces[fi].ids.indexOf(here.a),ib=faces[fi].ids.indexOf(here.b);
    const targetA=placed[fi][ia],targetB=placed[fi][ib];
    const parentCentre=placed[fi].reduce((s,p)=>[s[0]+p[0]/placed[fi].length,s[1]+p[1]/placed[fi].length],[0,0]);
    placed[other.face]=transformFace(faces[other.face],other,targetA,targetB,parentCentre);
    parent[other.face]=fi;
    used.add(k);
    queue.push(other.face);
   }
  }
  components.push(component);
 }
 // Separate disconnected components for visibility.
 let offset=0;
 for(const comp of components){
  const pts=comp.flatMap(i=>placed[i]);
  const minX=Math.min(...pts.map(p=>p[0])),maxX=Math.max(...pts.map(p=>p[0]));
  const width=maxX-minX;
  for(const i of comp)placed[i]=placed[i].map(p=>[p[0]-minX+offset,p[1]]);
  offset+=width+0.8;
 }
 const all=placed.flat();
 const minX=Math.min(...all.map(p=>p[0])),maxX=Math.max(...all.map(p=>p[0]));
 const minY=Math.min(...all.map(p=>p[1])),maxY=Math.max(...all.map(p=>p[1]));
 const spanX=maxX-minX||1,spanY=maxY-minY||1;
 const scale=Math.min(560/spanX,365/spanY);
 const centreX=(minX+maxX)/2,centreY=(minY+maxY)/2;
 const normalised=placed.map(poly=>poly.map(p=>[
  320+(p[0]-centreX)*scale,
  220-(p[1]-centreY)*scale
 ]));
 return {normalised,components,used};
}

function overlap(a,b){
 // Separating-axis test. Positive overlap on every axis means
 // the interiors of the two polygons intersect.
 for(const poly of [a,b]){
  for(let i=0;i<poly.length;i++){
   const p=poly[i],q=poly[(i+1)%poly.length];
   const axis=norm([-(q[1]-p[1]),q[0]-p[0]]);
   const A=a.map(v=>dot(v,axis)),B=b.map(v=>dot(v,axis));
   const amount=Math.min(Math.max(...A),Math.max(...B))-
                Math.max(Math.min(...A),Math.min(...B));
   if(amount<=0.8)return false;
  }
 }
 return true;
}

function renderNet(){
 const result=getLayout();
 layout=result.normalised;
 collisions=[];
 for(let i=0;i<faces.length;i++)for(let j=i+1;j<faces.length;j++){
  // Faces joined by an edge naturally touch; they are not collisions.
  const shared=faces[i].edges.some(k=>faces[j].edges.includes(k));
  if(!shared&&overlap(layout[i],layout[j]))collisions.push([i,j]);
 }
 // Also interpolate between the original face layout and the unfolded layout.
 svg.innerHTML="";
 add("rect",{x:0,y:0,width:640,height:440,fill:"#FDFCFB"});
 const flat=layout;
 const start=flat.map(poly=>poly.map(p=>[320+(p[0]-320)*.03,220+(p[1]-220)*.03]));
 const current=flat.map((poly,i)=>poly.map((p,j)=>mix(start[i][j],p,unfold)));
 for(let i=0;i<faces.length;i++){
  const poly=current[i];
  const collision=collisions.some(pair=>pair.includes(i));
  add("polygon",{
   points:poly.map(p=>p.join(",")).join(" "),
   fill:collision?"#E9B7A7":i===0?"#E9E3D9":i===1?"#F2E6D4":i%2?"#F7F1E8":"#F2EBDD",
   stroke:collision?"#B45635":"#B9B2A7",
   "stroke-width":collision?2.5:1.5
  });
  const c=poly.reduce((s,p)=>[s[0]+p[0]/poly.length,s[1]+p[1]/poly.length],[0,0]);
  add("text",{x:c[0],y:c[1]+4,"text-anchor":"middle",
   "font-size":12,fill:"#625D55"}).textContent=faces[i].name;
 }
 // Mark cut edges and hinge edges in the net.
 for(const e of edges){
  const pair=adj[e.k];
  if(pair.length<2)continue;
  for(const entry of pair){
   const fi=entry.face,idx=faces[fi].ids.indexOf(e.a);
   const next=(idx+1)%faces[fi].ids.length;
   const p=current[fi][idx],q=current[fi][next];
   const isCut=cuts.has(e.k);
   add("line",{x1:p[0],y1:p[1],x2:q[0],y2:q[1],
    stroke:isCut?"#B45635":"#D5A24E",
    "stroke-width":isCut?2.7:3.2,
    "stroke-dasharray":isCut?"4 3":"none",
    "stroke-linecap":"round"});
  }
 }
 $("du-groups").textContent=result.components.length;
 $("du-hinges").textContent=result.used.size;
 $("du-collisions").textContent=collisions.length;
 const cycleEdges=edges.filter(e=>!cuts.has(e.k)&&!result.used.has(e.k)).length;
 const status=$("du-status");
 if(collisions.length){
  status.innerHTML="<strong>There's a collision.</strong> "+collisions.length+
   " pair(s) of faces overlap in the flat arrangement. Try changing your cuts.";
 }else if(result.components.length>1){
  status.innerHTML="<strong>Your solid has split apart.</strong> There are "+
   result.components.length+" separate groups of faces. Reconnect some edges to make one net.";
 }else if(cycleEdges>0){
  status.innerHTML="<strong>Connected, but over-constrained.</strong> "+
   cycleEdges+" extra uncut hinge(s) close cycles. A tree of hinges is used to calculate this unfolding.";
 }else{
  status.innerHTML="<strong>A non-overlapping connected unfolding!</strong> "+
   "All "+faces.length+" faces are connected, and no face interiors overlap. Can you find another net?";
 }
}
function update(){
 draw3d();renderNet();
}
function nearestEdge(x,y){
 let best=null,bd=14;
 for(const e of edges){
  const a=projected[e.a],b=projected[e.b],dx=b.x-a.x,dy=b.y-a.y;
  const t=Math.max(0,Math.min(1,((x-a.x)*dx+(y-a.y)*dy)/(dx*dx+dy*dy)));
  const d=Math.hypot(x-a.x-t*dx,y-a.y-t*dy);
  if(d<bd){bd=d;best=e;}
 }
 return best;
}
canvas.addEventListener("pointerdown",ev=>{
 down={x:ev.clientX,y:ev.clientY,lastX:ev.clientX,lastY:ev.clientY};
 dragged=false;canvas.setPointerCapture(ev.pointerId);
});
canvas.addEventListener("pointermove",ev=>{
 if(!down)return;
 const dx=ev.clientX-down.lastX,dy=ev.clientY-down.lastY;
 if(Math.hypot(ev.clientX-down.x,ev.clientY-down.y)>4)dragged=true;
 if(dragged){
  yaw+=dx*.009;
  pitch=Math.max(-1.35,Math.min(1.35,pitch+dy*.009));
  draw3d();
 }
 down.lastX=ev.clientX;down.lastY=ev.clientY;
});
canvas.addEventListener("pointerup",ev=>{
 if(!down)return;
 if(!dragged){
  const r=canvas.getBoundingClientRect();
  const e=nearestEdge(ev.clientX-r.left,ev.clientY-r.top);
  if(e){cuts.has(e.k)?cuts.delete(e.k):cuts.add(e.k);update();}
 }
 down=null;
});
$("du-sides").addEventListener("input",ev=>{
 n=Number(ev.target.value);build();
});
$("du-unfold").addEventListener("input",ev=>{
 unfold=Number(ev.target.value)/100;
 $("du-amount").textContent=ev.target.value+"%";
 renderNet();
});
$("du-reset").addEventListener("click",build);
$("du-view").addEventListener("click",()=>{yaw=-.55;pitch=.45;draw3d();});
$("du-all").addEventListener("click",()=>{cuts=new Set(edges.map(e=>e.k));update();});
$("du-flat").addEventListener("click",()=>{$("du-unfold").value=100;$("du-unfold").dispatchEvent(new Event("input"));});
$("du-fold").addEventListener("click",()=>{$("du-unfold").value=0;$("du-unfold").dispatchEvent(new Event("input"));});
if(window.ResizeObserver)new ResizeObserver(resize).observe(canvas);
else window.addEventListener("resize",resize);
build();resize();
})();
</script>
</div>

```
