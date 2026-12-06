Dürer's Problem
An interactive simulation

Take a cardboard box, and cut along its edges until can you lay the whole thing flat on the ground in one connected piece. 

For a cube, there are eleven ways to do this. In 1525, Renaissance artist Albrecht Dürer drew flat 'nets' for all kinds of different 3D shapes, showing how they could be folded up into solid shapes.

Now flip his idea around.

Suppose you are given any convex 3D polyhedron, convex meaning there are no dents in the surface. 

Can you always cut along its edges, to make a connected unfolded piece that lies completely flat, without any two faces overlapping?

This is called Dürer's Problem.

```html interactive

<div id="poly-lab">
  <style>
    #poly-lab{font:14px/1.45 system-ui,sans-serif;color:#292923;background:#f6f3ec;padding:18px;border-radius:14px}
    #poly-lab *{box-sizing:border-box}
    #poly-lab h2{font-size:22px;margin:0 0 5px}
    #poly-lab h3{font-size:15px;margin:0 0 8px}
    #poly-lab p{margin:5px 0 12px;color:#68665e}
    #poly-lab .grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
    #poly-lab .panel{background:#fff;border:1px solid #e5e0d5;border-radius:10px;padding:12px;min-width:0}
    #poly-lab textarea{width:100%;height:130px;resize:vertical;border:1px solid #d8d2c7;border-radius:7px;padding:9px;background:#fbfaf7;font:12px/1.5 ui-monospace,monospace;color:#292923}
    #poly-lab button{border:0;border-radius:7px;padding:9px 12px;background:#a84f36;color:white;font-weight:600;cursor:pointer;margin:3px 3px 3px 0}
    #poly-lab button.secondary{background:#eae5da;color:#38362f}
    #poly-lab button:disabled{opacity:.5;cursor:wait}
    #poly-lab canvas{width:100%;height:300px;display:block;background:#fbfaf7;border:1px solid #e5e0d5;border-radius:8px;touch-action:none}
    #poly-lab .status{padding:10px;border-radius:8px;background:#f0ede5;margin-top:10px;min-height:42px}
    #poly-lab .stats{display:flex;gap:16px;flex-wrap:wrap;margin:9px 0;color:#68665e;font-size:12px}
    #poly-lab .stats b{color:#292923}
    #poly-lab .hint{font-size:12px;color:#77736a}
    #poly-lab .wide{grid-column:1/-1}
    @media(max-width:650px){#poly-lab .grid{grid-template-columns:1fr}#poly-lab .wide{grid-column:auto}}
  </style>

  <h2>Can you unfold your own polyhedron?</h2>
  <p>Invent a solid, give its faces, and challenge the algorithm to find a net. Drag the solid to rotate it.</p>

  <div class="grid">
    <section class="panel">
      <h3>1. Define your vertices</h3>
      <p class="hint">One x, y, z coordinate per line. Vertex indices start at 0.</p>
      <textarea id="pl-verts" spellcheck="false">-1,-1,-1
1,-1,-1
1,1,-1
-1,1,-1
-1,-1,1
1,-1,1
1,1,1
-1,1,1</textarea>
      <h3 style="margin-top:12px">2. Define your faces</h3>
      <p class="hint">One face per line: list its vertex indices in order, separated by commas.</p>
      <textarea id="pl-faces" spellcheck="false">0,3,2,1
4,5,6,7
0,1,5,4
1,2,6,5
2,3,7,6
3,0,4,7</textarea>
      <button id="pl-build">Build solid</button>
      <button class="secondary" id="pl-cube">Cube example</button>
      <button class="secondary" id="pl-tetra">Tetrahedron example</button>
      <div id="pl-status" class="status">Ready to build. Try changing the coordinates or faces.</div>
      <div class="stats" id="pl-stats"></div>
    </section>

    <section class="panel">
      <h3>3. Your solid</h3>
      <p class="hint">Drag to rotate. The highlighted edges are the hinges used by the current net.</p>
      <canvas id="pl-3d"></canvas>
      <div class="hint">The 3D view is a wireframe-style projection; it is not a physical simulation.</div>
    </section>

    <section class="panel wide">
      <h3>4. Find a net</h3>
      <p>The search tries different spanning trees of the face-adjacency graph. Each tree determines which edges remain as hinges and which are cut.</p>
      <button id="pl-search">Search for a non-overlapping net</button>
      <button class="secondary" id="pl-next">Try another arrangement</button>
      <button class="secondary" id="pl-reset">Reset view</button>
      <div class="stats" id="pl-result-stats"></div>
      <canvas id="pl-net"></canvas>
      <div class="hint">Gold = hinge. Terracotta = cut. Red = overlapping faces. The net is scaled to fit the canvas.</div>
    </section>
  </div>
</div>

<script>
(()=>{
const root=document.getElementById('poly-lab');
if(root.dataset.ready)return;root.dataset.ready='1';
const $=id=>root.querySelector('#pl-'+id);
const v3=(a,b)=>a.map((x,i)=>x-b[i]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const norm=a=>Math.hypot(...a);
const unit=a=>{let n=norm(a);return a.map(x=>x/n)};
const key=(a,b)=>a<b?a+','+b:b+','+a;
let V=[],F=[],edges=[],adj=[],local=[],layout=null,overlaps=[],hinges=new Set();
let rotX=-.45,rotY=.65,drag=null,valid=false,lastCandidates=0;

function say(s){$('status').textContent=s}
function parse(){
 const verts=$('verts').value.trim().split(/\n/).map(x=>x.trim().split(/[,\s]+/).map(Number));
 const faces=$('faces').value.trim().split(/\n/).map(x=>x.trim().split(/[,\s]+/).map(Number));
 if(verts.length<4||verts.some(p=>p.length!==3||p.some(x=>!Number.isFinite(x))))throw Error('Enter at least four vertices, each with three finite coordinates.');
 if(faces.length<4||faces.some(f=>f.length<3||f.some(i=>!Number.isInteger(i)||i<0||i>=verts.length)||new Set(f).size!==f.length))throw Error('Each face needs at least three distinct, valid vertex indices.');
 V=verts;F=faces;edges=[];adj=[];local=[];
 const edgeMap=new Map();
 F.forEach((f,fi)=>f.forEach((a,i)=>{
  let b=f[(i+1)%f.length],k=key(a,b);
  if(!edgeMap.has(k))edgeMap.set(k,[]);
  edgeMap.get(k).push({face:fi,a,b});
 }));
 for(const [k,uses] of edgeMap){
  if(uses.length!==2)throw Error('Not a closed 2-manifold: edge '+k+' belongs to '+uses.length+' faces, not exactly two.');
  edges.push({key:k,a:uses[0].a,b:uses[0].b,uses});
 }
 // Check that the face-adjacency graph is connected.
 adj=F.map(()=>[]);
 edges.forEach(e=>{
  let [u,w]=e.uses;
  adj[u.face].push({face:w.face,a:e.a,b:e.b,key:e.key});
  adj[w.face].push({face:u.face,a:e.a,b:e.b,key:e.key});
 });
 let seen=new Set([0]),q=[0];
 while(q.length){let i=q.shift();for(const a of adj[i])if(!seen.has(a.face)){seen.add(a.face);q.push(a.face)}}
 if(seen.size!==F.length)throw Error('The faces do not form one connected solid.');
 // Face-local coordinates and planarity.
 local=F.map((f,fi)=>{
  const p=V[f[0]],u=unit(v3(V[f[1]],p));
  let n=null;
  for(let i=2;i<f.length;i++){let c=cross(v3(V[f[i]],p),v3(V[f[1]],p));if(norm(c)>1e-8){n=unit(c);break}}
  if(!n)throw Error('Face '+fi+' is degenerate.');
  let w=cross(n,u);
  let pts=f.map(id=>{let d=v3(V[id],p);return [dot(d,u),dot(d,w)]});
  let scale=Math.max(1,...pts.map(norm));
  if(pts.some((pt,i)=>Math.abs(dot(v3(V[f[i]],p),n))>scale*1e-6))throw Error('Face '+fi+' is not planar.');
  // Check that the face polygon is convex.
  let turns=pts.map((p,i)=>{let a=pts[(i+1)%pts.length],b=pts[(i+2)%pts.length];return (a[0]-p[0])*(b[1]-a[1])-(a[1]-p[1])*(b[0]-a[0])});
  if(turns.some(t=>Math.abs(t)<1e-9)||!(turns.every(t=>t>0)||turns.every(t=>t<0)))throw Error('Face '+fi+' must be a non-degenerate convex polygon.');
  return pts;
 });
 // Convexity: every vertex must lie on one side of each face plane.
 for(let fi=0;fi<F.length;fi++){
  let f=F[fi],p=V[f[0]],n=unit(cross(v3(V[f[2]],p),v3(V[f[1]],p)));
  let ds=V.map(x=>dot(v3(x,p),n)),pos=ds.some(x=>x>1e-6),neg=ds.some(x=>x< -1e-6);
  if(pos&&neg)throw Error('The solid is not convex: vertices lie on both sides of face '+fi+'.');
 }
 valid=true;layout=null;overlaps=[];hinges.clear();
 $('stats').innerHTML='<span><b>'+V.length+'</b> vertices</span><span><b>'+edges.length+'</b> edges</span><span><b>'+F.length+'</b> faces</span>';
 $('result-stats').textContent='Build a solid, then run the search.';
 draw3d();drawNet();
 say('Valid convex polyhedron! The mesh is closed, connected, and convex.');
}
function center(poly){return [poly.reduce((s,p)=>s+p[0],0)/poly.length,poly.reduce((s,p)=>s+p[1],0)/poly.length]}
function reflect(p,a,b){let d=[b[0]-a[0],b[1]-a[1]],t=((p[0]-a[0])*d[0]+(p[1]-a[1])*d[1])/(d[0]*d[0]+d[1]*d[1]);let foot=[a[0]+t*d[0],a[1]+t*d[1]];return [2*foot[0]-p[0],2*foot[1]-p[1]]}
function mapChild(parentPoly,childFace,edge){
 let pf=F[edge.parent],cf=F[childFace];
 let pa=pf.indexOf(edge.a),pb=pf.indexOf(edge.b),ca=cf.indexOf(edge.a),cb=cf.indexOf(edge.b);
 let A=parentPoly[pa],B=parentPoly[pb],C=local[childFace][ca],D=local[childFace][cb];
 let ux=unit([D[0]-C[0],D[1]-C[1]]),vx=unit([B[0]-A[0],B[1]-A[1]]);
 let angle=Math.atan2(vx[1],vx[0])-Math.atan2(ux[1],ux[0]),cs=Math.cos(angle),sn=Math.sin(angle);
 let transform=p=>{let x=p[0]-C[0],y=p[1]-C[1];return [A[0]+x*cs-y*sn,A[1]+x*sn+y*cs]};
 let out=local[childFace].map(transform);
 // Put the child on the opposite side of the shared edge.
 let pc=center(parentPoly),cc=center(out);
 const side=p=>(B[0]-A[0])*(p[1]-A[1])-(B[1]-A[1])*(p[0]-A[0]);
 if(side(pc)*side(cc)>0)out=out.map(p=>reflect(p,A,B));
 return out;
}
function unfold(tree){
 let placed=new Map(),used=new Set(),rootFace=0;
 placed.set(rootFace,local[rootFace].map(p=>p.slice()));
 let q=[rootFace];
 while(q.length){
  let p=q.shift();
  let links=adj[p].filter(a=>tree.has(a.key)).sort(()=>Math.random()-.5);
  for(const a of links)if(!placed.has(a.face)){
   placed.set(a.face,mapChild(placed.get(p),a.face,{...a,parent:p}));
   used.add(a.key);q.push(a.face);
  }
 }
 if(placed.size!==F.length)return null;
 return F.map((_,i)=>placed.get(i));
}
function sat(polyA,polyB){
 for(const poly of [polyA,polyB])for(let i=0;i<poly.length;i++){
  let a=poly[i],b=poly[(i+1)%poly.length],axis=unit([-(b[1]-a[1]),b[0]-a[0]]);
  let pa=polyA.map(p=>dot(p,axis)),pb=polyB.map(p=>dot(p,axis));
  let overlap=Math.min(Math.max(...pa),Math.max(...pb))-Math.max(Math.min(...pa),Math.min(...pb));
  if(overlap<=1e-5)return false;
 }
 return true;
}
function findOverlaps(polys){
 let hits=[];
 for(let i=0;i<polys.length;i++)for(let j=i+1;j<polys.length;j++)if(sat(polys[i],polys[j]))hits.push([i,j]);
 return hits;
}
function randomTree(){
 let order=Array.from({length:F.length},(_,i)=>i).sort(()=>Math.random()-.5);
 let seen=new Set([order[0]]),tree=new Set(),q=[order[0]];
 while(q.length){
  let f=q.shift(),links=adj[f].slice().sort(()=>Math.random()-.5);
  for(const a of links)if(!seen.has(a.face)){seen.add(a.face);tree.add(a.key);q.push(a.face)}
 }
 return tree;
}
function search(){
 if(!valid)return;
 let best=null,bestHits=Infinity,bestTree=null,attempts=700;
 for(let i=0;i<attempts;i++){
  let tree=randomTree(),polys=unfold(tree);
  if(!polys)continue;
  let hits=findOverlaps(polys);
  if(hits.length<bestHits){best={polys,hits};bestHits=hits.length;bestTree=tree}
  if(!hits.length){best={polys,hits};bestTree=tree;break}
 }
 layout=best?.polys||null;overlaps=best?.hits||[];hinges=bestTree||new Set();
 lastCandidates=attempts;
 drawNet();draw3d();
 $('result-stats').innerHTML='<span><b>'+hinges.size+'</b> hinges</span><span><b>'+overlaps.length+'</b> overlapping face pairs</span><span><b>'+attempts+'</b> candidate limit</span>';
 if(layout&&overlaps.length===0)say('Found a non-overlapping unfolding! Try another arrangement to see whether a different net works.');
 else if(layout)say('No net found in this search. The best candidate has '+overlaps.length+' overlapping face pairs. That does not prove no net exists.');
 else say('Could not construct an unfolding for this mesh.');
}
function project(p){
 let x=p[0],y=p[1],z=p[2];
 let cy=Math.cos(rotY),sy=Math.sin(rotY),cx=Math.cos(rotX),sx=Math.sin(rotX);
 let X=x*cy-z*sy,Z=x*sy+z*cy,Y=y*cx-Z*sx;
 return [X,Y];
}
function canvasSetup(c){
 let r=c.getBoundingClientRect(),d=window.devicePixelRatio||1;
 c.width=Math.max(1,Math.round(r.width*d));c.height=Math.max(1,Math.round(r.height*d));
 let ctx=c.getContext('2d');ctx.setTransform(d,0,0,d,0,0);return {ctx,w:r.width,h:r.height};
}
function draw3d(){
 let c=$('3d'),{ctx,w,h}=canvasSetup(c);ctx.clearRect(0,0,w,h);
 if(!valid){ctx.fillStyle='#777';ctx.fillText('Build a solid to begin',20,30);return}
 let P=V.map(project),max=Math.max(...P.map(p=>Math.max(Math.abs(p[0]),Math.abs(p[1]))),1),s=Math.min(w,h)*.34/max;
 let xy=P.map(p=>[w/2+p[0]*s,h/2-p[1]*s]);
 // Draw translucent faces.
 F.forEach((f,i)=>{
  ctx.beginPath();f.forEach((id,j)=>{let p=xy[id];j?ctx.lineTo(...p):ctx.moveTo(...p)});ctx.closePath();
  ctx.fillStyle='rgba(190,165,120,.13)';ctx.fill();
 });
 edges.forEach(e=>{
  let a=xy[e.a],b=xy[e.b],hinge=hinges.has(e.key);
  ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);
  ctx.strokeStyle=hinge?'#b68a32':'#a84f36';ctx.lineWidth=hinge?3:1.7;ctx.stroke();
 });
 xy.forEach((p,i)=>{ctx.beginPath();ctx.arc(p[0],p[1],3,0,Math.PI*2);ctx.fillStyle='#38362f';ctx.fill()});
}
function drawNet(){
 let c=$('net'),{ctx,w,h}=canvasSetup(c);ctx.clearRect(0,0,w,h);
 if(!layout){ctx.fillStyle='#777';ctx.fillText('Your unfolding will appear here.',16,28);return}
 let all=layout.flat(),xs=all.map(p=>p[0]),ys=all.map(p=>p[1]);
 let minX=Math.min(...xs),maxX=Math.max(...xs),minY=Math.min(...ys),maxY=Math.max(...ys);
 let s=Math.min((w-50)/Math.max(maxX-minX,.1),(h-50)/Math.max(maxY-minY,.1));
 let ox=(w-(maxX-minX)*s)/2-minX*s,oy=(h-(maxY-minY)*s)/2+maxY*s;
 let xy=p=>[ox+p[0]*s,oy-p[1]*s];
 layout.forEach((poly,i)=>{
  ctx.beginPath();poly.forEach((p,j)=>{let q=xy(p);j?ctx.lineTo(...q):ctx.moveTo(...q)});ctx.closePath();
  ctx.fillStyle=overlaps.some(x=>x.includes(i))?'rgba(190,50,40,.25)':'rgba(190,165,120,.25)';
  ctx.fill();ctx.strokeStyle='#aaa18f';ctx.lineWidth=1;ctx.stroke();
  let cc=xy(center(poly));ctx.fillStyle='#38362f';ctx.font='12px system-ui';ctx.textAlign='center';ctx.fillText('Face '+i,cc[0],cc[1]);
 });
 edges.forEach(e=>{
  let [u,v]=e.uses,fi=u.face,f=F[fi],ia=f.indexOf(e.a),ib=f.indexOf(e.b);
  let a=xy(layout[fi][ia]),b=xy(layout[fi][ib]);
  ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);
  ctx.strokeStyle=hinges.has(e.key)?'#b68a32':'#a84f36';ctx.lineWidth=hinges.has(e.key)?3:1.7;ctx.stroke();
 });
}
$('build').onclick=()=>{try{parse()}catch(e){valid=false;layout=null;say('Cannot build: '+e.message);$('stats').textContent='';draw3d();drawNet()}};
$('search').onclick=search;
$('next').onclick=search;
$('reset').onclick=()=>{rotX=-.45;rotY=.65;draw3d()};
$('cube').onclick=()=>{$('verts').value='-1,-1,-1\n1,-1,-1\n1,1,-1\n-1,1,-1\n-1,-1,1\n1,-1,1\n1,1,1\n-1,1,1';$('faces').value='0,3,2,1\n4,5,6,7\n0,1,5,4\n1,2,6,5\n2,3,7,6\n3,0,4,7';$('build').click()};
$('tetra').onclick=()=>{$('verts').value='1,1,1\n-1,-1,1\n-1,1,-1\n1,-1,-1';$('faces').value='0,1,2\n0,3,1\n0,2,3\n1,3,2';$('build').click()};
const c=$('3d');
c.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY};c.setPointerCapture(e.pointerId)});
c.addEventListener('pointermove',e=>{if(!drag)return;rotY+=(e.clientX-drag.x)*.009;rotX+=(e.clientY-drag.y)*.009;drag={x:e.clientX,y:e.clientY};draw3d()});
c.addEventListener('pointerup',()=>drag=null);
window.addEventListener('resize',()=>{draw3d();drawNet()});
$('build').click();
})();
</script>

```
