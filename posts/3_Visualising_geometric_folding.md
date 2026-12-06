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
      --paper: #FAF9F6;
      --ink: #1E1E1E;
      --muted: #77736B;
      --line: #E5E2DC;
      --rust: #B45635;
      --gold: #E6B566;
      font: 14px/1.5 system-ui, sans-serif;
      color: var(--ink);
      background: var(--paper);
      padding: 18px;
      border-radius: 10px;
      box-sizing: border-box;
    }
    #durer-lab * { box-sizing: border-box; }
    #durer-lab .dl-card {
      background: white;
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 16px;
      margin-bottom: 12px;
    }
    #durer-lab .dl-heading {
      font-weight: 650;
      margin-bottom: 10px;
    }
    #durer-lab .dl-controls {
      display: flex;
      flex-wrap: wrap;
      gap: 18px;
      align-items: center;
    }
    #durer-lab .dl-control {
      flex: 1;
      min-width: 180px;
    }
    #durer-lab input[type=range] {
      width: 100%;
      accent-color: var(--rust);
      cursor: pointer;
    }
    #durer-lab .dl-value {
      font: 600 14px ui-monospace, monospace;
      color: var(--rust);
    }
    #durer-lab .dl-stage {
      position: relative;
      background: #FDFCFB;
      border: 1px solid var(--line);
      border-radius: 6px;
      overflow: hidden;
    }
    #durer-lab canvas {
      display: block;
      width: 100%;
      height: 340px;
      touch-action: none;
      cursor: grab;
    }
    #durer-lab canvas:active { cursor: grabbing; }
    #durer-lab .dl-hint {
      color: var(--muted);
      font-size: 12px;
      margin-top: 8px;
    }
    #durer-lab .dl-legend {
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
      margin-top: 10px;
      font-size: 12px;
      color: var(--muted);
    }
    #durer-lab .dl-key {
      display: inline-block;
      width: 18px;
      height: 3px;
      vertical-align: middle;
      margin-right: 5px;
      border-radius: 2px;
    }
    #durer-lab button {
      border: 1px solid var(--rust);
      border-radius: 5px;
      background: var(--rust);
      color: white;
      padding: 7px 13px;
      font: inherit;
      font-weight: 600;
      cursor: pointer;
    }
    #durer-lab button.secondary {
      background: white;
      color: var(--rust);
    }
    #durer-lab button:hover { filter: brightness(.94); }
    #durer-lab .dl-status {
      padding: 10px 12px;
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 5px;
      margin-top: 12px;
      font-size: 13px;
    }
    #durer-lab .dl-net {
      width: 100%;
      min-height: 190px;
      display: block;
      background: #FDFCFB;
      border: 1px solid var(--line);
      border-radius: 6px;
    }
    #durer-lab .dl-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 12px;
    }
    #durer-lab .dl-stats {
      display: flex;
      gap: 22px;
      flex-wrap: wrap;
      margin-top: 12px;
      color: var(--muted);
      font-size: 12px;
    }
    #durer-lab .dl-stats strong {
      color: var(--ink);
      font: 600 14px ui-monospace, monospace;
    }
    @media(max-width:520px) {
      #durer-lab { padding: 10px; }
      #durer-lab canvas { height: 280px; }
    }
  </style>

  <div class="dl-card">
    <div class="dl-heading">Build your polyhedron</div>
    <div class="dl-controls">
      <div class="dl-control">
        <label for="dl-sides">Sides around the base</label>
        <div class="dl-value" id="dl-side-value">5</div>
        <input id="dl-sides" type="range" min="3" max="9" value="5">
      </div>
    </div>
    <div class="dl-stats">
      <span>Vertices: <strong id="dl-vertices">10</strong></span>
      <span>Edges: <strong id="dl-edges">15</strong></span>
      <span>Faces: <strong id="dl-faces">7</strong></span>
    </div>
  </div>

  <div class="dl-card">
    <div class="dl-heading">Your 3D solid</div>
    <div class="dl-stage">
      <canvas id="dl-canvas" aria-label="Rotatable 3D prism. Drag to rotate and click an edge to cut or reconnect it."></canvas>
    </div>
    <div class="dl-hint">Drag to rotate. Click an edge to cut it (or click it again to reconnect it).</div>
    <div class="dl-legend">
      <span><i class="dl-key" style="background:#B45635"></i>Cut edge</span>
      <span><i class="dl-key" style="background:#D5A24E"></i>Uncut hinge</span>
      <span><i class="dl-key" style="background:#77736B"></i>Other edge</span>
    </div>
    <div class="dl-actions">
      <button id="dl-reset">Reset cuts</button>
      <button class="secondary" id="dl-home">Reset view</button>
    </div>
  </div>

  <div class="dl-card">
    <div class="dl-heading">Unfolded net</div>
    <svg id="dl-net" class="dl-net" viewBox="0 0 600 210" role="img" aria-label="A flat net of the prism, with cut edges shown in red and connected hinges in gold."></svg>
    <div class="dl-status" id="dl-status" aria-live="polite"></div>
    <div class="dl-hint">
      The net preview uses a standard prism unfolding: the side faces form a strip, with the two end faces attached to one side panel. Try changing which edges remain connected.
    </div>
  </div>

  <script>
  (() => {
    const root = document.getElementById("durer-lab");
    if (root.dataset.ready) return;
    root.dataset.ready = "1";

    const $ = id => root.querySelector("#" + id);
    const canvas = $("dl-canvas");
    const ctx = canvas.getContext("2d");
    const net = $("dl-net");

    let n = 5;
    let yaw = -0.55;
    let pitch = 0.45;
    let dragging = false;
    let lastX = 0, lastY = 0;
    let points = [];
    let edgeList = [];
    let cut = new Set();
    let projected = [];

    const key = (a,b) => [a,b].sort((x,y)=>x-y).join("-");

    function vertexIndex(r,i) {
      return r*n + ((i+n)%n);
    }

    function makeGeometry() {
      points = [];
      edgeList = [];

      // Two parallel regular polygon rings.
      for (let r=0; r<2; r++) {
        for (let i=0; i<n; i++) {
          const a = 2*Math.PI*i/n + Math.PI/2;
          points.push([
            Math.cos(a)*1.25,
            r === 0 ? -0.85 : 0.85,
            Math.sin(a)*1.25
          ]);
        }
      }

      // Ring edges and vertical edges.
      for (let i=0; i<n; i++) {
        edgeList.push({
          a:vertexIndex(0,i), b:vertexIndex(0,i+1),
          type:"bottom", i
        });
        edgeList.push({
          a:vertexIndex(1,i), b:vertexIndex(1,i+1),
          type:"top", i
        });
        edgeList.push({
          a:vertexIndex(0,i), b:vertexIndex(1,i),
          type:"vertical", i
        });
      }

      // Default valid net:
      // keep one vertical edge, one top edge and one bottom edge.
      // The two ring hinges attach the end faces to the same side panel.
      cut = new Set();
      for (const e of edgeList) {
        const isHinge =
          (e.type === "vertical" && e.i === 0) ||
          (e.type === "top" && e.i === 0) ||
          (e.type === "bottom" && e.i === 0);
        if (!isHinge) cut.add(key(e.a,e.b));
      }

      updateStats();
      render();
    }

    function updateStats() {
      $("dl-side-value").textContent = n;
      $("dl-vertices").textContent = 2*n;
      $("dl-edges").textContent = 3*n;
      $("dl-faces").textContent = n+2;
    }

    function rotate(p) {
      let [x,y,z] = p;

      const cy = Math.cos(yaw), sy = Math.sin(yaw);
      [x,z] = [x*cy-z*sy, x*sy+z*cy];

      const cp = Math.cos(pitch), sp = Math.sin(pitch);
      [y,z] = [y*cp-z*sp, y*sp+z*cp];

      return [x,y,z];
    }

    function project(p) {
      const [x,y,z] = rotate(p);
      const depth = z + 5;
      const scale = 260 / depth;
      return {
        x:canvas.width/2 + x*scale,
        y:canvas.height/2 - y*scale,
        z
      };
    }

    function resize() {
      const rect = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = rect.width*dpr;
      canvas.height = rect.height*dpr;
      ctx.setTransform(dpr,0,0,dpr,0,0);
      render();
    }

    function render() {
      if (!canvas.width) return;
      const rect = canvas.getBoundingClientRect();
      const w = rect.width, h = rect.height;
      ctx.clearRect(0,0,w,h);

      projected = points.map(project);

      // Faces, sorted by depth for simple painter's rendering.
      const faces = [];
      faces.push({
        ids:Array.from({length:n},(_,i)=>vertexIndex(0,i)),
        type:"bottom"
      });
      faces.push({
        ids:Array.from({length:n},(_,i)=>vertexIndex(1,i)),
        type:"top"
      });
      for (let i=0;i<n;i++) {
        faces.push({
          ids:[
            vertexIndex(0,i),vertexIndex(0,i+1),
            vertexIndex(1,i+1),vertexIndex(1,i)
          ],
          type:"side"
        });
      }

      const faceData = faces.map(f => {
        const ps = f.ids.map(i=>projected[i]);
        return {
          ...f, ps,
          depth:ps.reduce((s,p)=>s+p.z,0)/ps.length
        };
      }).sort((a,b)=>a.depth-b.depth);

      for (const f of faceData) {
        ctx.beginPath();
        f.ps.forEach((p,i)=>{
          if(i===0) ctx.moveTo(p.x,p.y);
          else ctx.lineTo(p.x,p.y);
        });
        ctx.closePath();
        ctx.fillStyle =
          f.type==="top" ? "#F2E6D4" :
          f.type==="bottom" ? "#E9E3D9" : "#F7F3EC";
        ctx.fill();
        ctx.strokeStyle="#D9D3C9";
        ctx.lineWidth=1;
        ctx.stroke();
      }

      // Edges are drawn on top and remain clickable.
      for (const e of edgeList) {
        const a=projected[e.a], b=projected[e.b];
        const isCut=cut.has(key(e.a,e.b));
        ctx.beginPath();
        ctx.moveTo(a.x,a.y);
        ctx.lineTo(b.x,b.y);
        ctx.lineWidth= isCut ? 3.5 : 2.5;
        ctx.strokeStyle = isCut ? "#B45635" :
          (e.i===0 ? "#D5A24E" : "#77736B");
        ctx.stroke();
      }

      // Vertices.
      for (const p of projected) {
        ctx.beginPath();
        ctx.arc(p.x,p.y,3.5,0,Math.PI*2);
        ctx.fillStyle="#1E1E1E";
        ctx.fill();
      }

      drawNet();
      updateStatus();
    }

    function drawNet() {
      const W=600, H=210;
      const unit=Math.min(40, 470/n);
      const stripW=n*unit;
      const x0=(W-stripW)/2;
      const y0=74;
      const sideH=64;

      net.innerHTML = `
        <rect width="600" height="210" fill="#FDFCFB"/>
      `;

      // Side faces, laid out as a strip.
      for(let i=0;i<n;i++) {
        const x=x0+i*unit;
        const isCut=cut.has(key(vertexIndex(0,i),vertexIndex(0,i+1)));
        const rect=document.createElementNS("http://www.w3.org/2000/svg","rect");
        rect.setAttribute("x",x);
        rect.setAttribute("y",y0);
        rect.setAttribute("width",unit);
        rect.setAttribute("height",sideH);
        rect.setAttribute("fill",i%2===0?"#F4EBDD":"#F9F5EF");
        rect.setAttribute("stroke","#B9B2A7");
        rect.setAttribute("stroke-width","1.5");
        net.appendChild(rect);

        const t=document.createElementNS("http://www.w3.org/2000/svg","text");
        t.setAttribute("x",x+unit/2);
        t.setAttribute("y",y0+sideH/2+4);
        t.setAttribute("text-anchor","middle");
        t.setAttribute("font-size","11");
        t.setAttribute("fill","#77736B");
        t.textContent="Side "+(i+1);
        net.appendChild(t);
      }

      // Top and bottom end faces attached to the first side panel.
      const cx=x0+unit/2;
      const topY=y0-35;
      const bottomY=y0+sideH+35;
      const radius=Math.min(27,unit*.38);

      function polygon(cx,cy,rot,ring) {
        const pts=[];
        for(let i=0;i<n;i++){
          const a=2*Math.PI*i/n+rot;
          pts.push([cx+Math.cos(a)*radius,cy+Math.sin(a)*radius]);
        }
        const poly=document.createElementNS("http://www.w3.org/2000/svg","polygon");
        poly.setAttribute("points",pts.map(p=>p.join(",")).join(" "));
        poly.setAttribute("fill","#F2E6D4");
        poly.setAttribute("stroke","#B9B2A7");
        poly.setAttribute("stroke-width","1.5");
        net.appendChild(poly);
        const label=document.createElementNS("http://www.w3.org/2000/svg","text");
        label.setAttribute("x",cx);
        label.setAttribute("y",cy+4);
        label.setAttribute("text-anchor","middle");
        label.setAttribute("font-size","10");
        label.setAttribute("fill","#77736B");
        label.textContent=ring;
        net.appendChild(label);
      }

      polygon(cx,topY,-Math.PI/2,"Top");
      polygon(cx,bottomY,Math.PI/2,"Bottom");

      // The attached hinge edges are highlighted.
      const hingeTop=document.createElementNS("http://www.w3.org/2000/svg","line");
      hingeTop.setAttribute("x1",x0);
      hingeTop.setAttribute("x2",x0+unit);
      hingeTop.setAttribute("y1",y0);
      hingeTop.setAttribute("y2",y0);
      hingeTop.setAttribute("stroke","#D5A24E");
      hingeTop.setAttribute("stroke-width","4");
      net.appendChild(hingeTop);

      const hingeBottom=hingeTop.cloneNode();
      hingeBottom.setAttribute("y1",y0+sideH);
      hingeBottom.setAttribute("y2",y0+sideH);
      net.appendChild(hingeBottom);

      // Draw the vertical seam hinge.
      const seam=document.createElementNS("http://www.w3.org/2000/svg","line");
      seam.setAttribute("x1",x0);
      seam.setAttribute("x2",x0);
      seam.setAttribute("y1",y0);
      seam.setAttribute("y2",y0+sideH);
      seam.setAttribute("stroke","#D5A24E");
      seam.setAttribute("stroke-width","4");
      net.appendChild(seam);
    }

    function updateStatus() {
      const expected = 3*(n-1);
      const correct = cut.size === expected &&
        !cut.has(key(vertexIndex(0,0),vertexIndex(0,1))) &&
        !cut.has(key(vertexIndex(1,0),vertexIndex(1,1))) &&
        !cut.has(key(vertexIndex(0,0),vertexIndex(1,0)));

      const status=$("dl-status");
      if(correct) {
        status.innerHTML="<strong>All three hinges are connected.</strong> The prism is opened into a single connected net. Notice how the side faces form a strip, and the two end faces stay attached.";
      } else {
        status.innerHTML="<strong>"+cut.size+" edges cut.</strong> For this standard unfolding, you need "+expected+" cuts, leaving one vertical hinge and one hinge on each end ring. Experiment with reconnecting edges to find the arrangement.";
      }
    }

    function nearestEdge(x,y) {
      let best=null, bestD=13;
      for(const e of edgeList) {
        const a=projected[e.a], b=projected[e.b];
        const dx=b.x-a.x, dy=b.y-a.y;
        const len=dx*dx+dy*dy;
        const t=Math.max(0,Math.min(1,((x-a.x)*dx+(y-a.y)*dy)/len));
        const px=a.x+t*dx, py=a.y+t*dy;
        const d=Math.hypot(x-px,y-py);
        if(d<bestD) { bestD=d; best=e; }
      }
      return best;
    }

    function pointerPos(ev) {
      const r=canvas.getBoundingClientRect();
      return {x:ev.clientX-r.left,y:ev.clientY-r.top};
    }

    canvas.addEventListener("pointerdown",ev=>{
      dragging=true;
      lastX=ev.clientX;
      lastY=ev.clientY;
      canvas.setPointerCapture(ev.pointerId);
    });

    canvas.addEventListener("pointermove",ev=>{
      if(!dragging) return;
      const dx=ev.clientX-lastX, dy=ev.clientY-lastY;
      yaw+=dx*.009;
      pitch=Math.max(-1.35,Math.min(1.35,pitch+dy*.009));
      lastX=ev.clientX;
      lastY=ev.clientY;
      render();
    });

    canvas.addEventListener("pointerup",ev=>{
      if(!dragging) return;
      dragging=false;
      const moved=Math.hypot(ev.clientX-lastX,ev.clientY-lastY);
      // A click is handled on pointerdown/up position if there was little movement.
      if(moved<4) {
        const p=pointerPos(ev);
        const e=nearestEdge(p.x,p.y);
        if(e) {
          const k=key(e.a,e.b);
          if(cut.has(k)) cut.delete(k);
          else cut.add(k);
          render();
        }
      }
    });

    // Use a separate click gesture for edge selection; dragging is rotation.
    let downPoint=null;
    canvas.addEventListener("pointerdown",ev=>{
      downPoint={x:ev.clientX,y:ev.clientY};
    },true);
    canvas.addEventListener("pointerup",ev=>{
      if(!downPoint) return;
      const moved=Math.hypot(ev.clientX-downPoint.x,ev.clientY-downPoint.y);
      if(moved<5) {
        const p=pointerPos(ev);
        const e=nearestEdge(p.x,p.y);
        if(e) {
          const k=key(e.a,e.b);
          if(cut.has(k)) cut.delete(k);
          else cut.add(k);
          render();
        }
      }
      downPoint=null;
    },true);

    $("dl-sides").addEventListener("input",ev=>{
      n=Number(ev.target.value);
      makeGeometry();
    });

    $("dl-reset").addEventListener("click",makeGeometry);
    $("dl-home").addEventListener("click",()=>{
      yaw=-.55;
      pitch=.45;
      render();
    });

    if(window.ResizeObserver) {
      new ResizeObserver(resize).observe(canvas);
    } else {
      window.addEventListener("resize",resize);
    }

    makeGeometry();
    resize();
  })();
  </script>
</div>

```
