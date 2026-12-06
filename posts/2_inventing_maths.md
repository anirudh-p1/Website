So, What would it feel like to invent maths?
From 3B1B's 'What does it feel like to invent math?'

You are experimenting with numbers. Whilst toying with them in your mind, you stop and ponder 
the following: Take all the powers of two up to infinity, and add them together. What does this give you?

\[
1 + 2 + 4 + 8 + \dots + 2^n + \dots
\]

Well, if I told you the answer was \(-1\), what would you think? 

Maybe you'd say I was utterly wrong, or maybe you'd feel intrigued as to how I got there.
Either way, both opinions reflect the spirit of mathematics as a subject torn by the conflicting yet not so
dissimilar ideas of rigour and abstraction.

After all, what better way to understand what it feels like to invent maths than to try it ourselves? 


## 1. Infinite sums that add up

Imagine yourself as a mathematician discovering the idea that the sum of a half, plus a fourth, plus an eighth on and on until infinity equals one.

\[
\frac12+\frac14+\frac18+\cdots+\frac{1}{2^n}+\cdots=1
\]

And imagine you need to define what it means to add infinitely many things for your friends to take you seriously. 

What does it mean to add infinitely many things? What are infinitely many things?

Now, think about what you might be feeling, what would that feel like for you?

Maybe you'd feel stuck or confused a lot of the time, but let's have a think about one way that the successful parts of it might go.


One day, you are pondering the nature of distances between two objects, and you see that no matter how close two objects are, they can always be brought a little bit closer without ever touching.


```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }
  .controls { display: flex; align-items: center; gap: 16px; margin-bottom: 16px; }
  input[type="range"] { flex: 1; accent-color: #B45635; cursor: pointer; }
  button { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 8px 16px; font: inherit; cursor: pointer; font-weight: 500; }
  button:hover { background: #9A4629; }
  .viewport { position: relative; height: 110px; border: 1px solid #D9D6CE; border-radius: 6px; background: #FDFCFB; overflow: hidden; }
  .grid { position: absolute; inset: 0; background-image: linear-gradient(to right, #EAE7E0 1px, transparent 1px); background-size: 40px 100%; }
  .line { position: absolute; top: 50%; left: 18%; height: 2px; background: #E6B566; transform: translateY(-50%); }
  .dot { position: absolute; top: 50%; width: 22px; height: 22px; border-radius: 50%; transform: translate(-50%, -50%); }
  .dot-fixed { left: 18%; background: #1E1E1E; }
  .dot-moving { background: #B45635; }
</style>

<div class="card">
  <div class="controls">
    <input id="slider" type="range" min="0" max="100" value="0">
    <button id="magnify">Magnify</button>
  </div>
  <div class="viewport">
    <div class="grid" id="grid"></div>
    <div class="line" id="line"></div>
    <div class="dot dot-fixed"></div>
    <div class="dot dot-moving" id="dotB"></div>
  </div>
</div>

<script>
  const slider = document.querySelector("#slider");
  const magnify = document.querySelector("#magnify");
  const dotB = document.querySelector("#dotB");
  const line = document.querySelector("#line");
  const grid = document.querySelector("#grid");

  let gridSize = 40;

  function draw() {
    // Slider 0 = 72% gap, Slider 100 = 3.5% gap (just barely not touching)
    const progress = Number(slider.value) / 100;
    const gap = 72 - progress * 68.5;

    dotB.style.left = (18 + gap) + "%";
    line.style.width = gap + "%";
  }

  magnify.addEventListener("click", () => {
    // Smoothly animate slider back to 0 to create a true zoom-in feel
    dotB.style.transition = "left 0.3s ease";
    line.style.transition = "width 0.3s ease";
    grid.style.transition = "background-size 0.3s ease";

    slider.value = 0;
    gridSize = gridSize === 40 ? 64 : 40;
    grid.style.backgroundSize = `${gridSize}px 100%`;
    draw();

    // Turn off CSS transition right after zoom so dragging stays instant
    setTimeout(() => {
      dotB.style.transition = "none";
      line.style.transition = "none";
    }, 310);
  });

  slider.addEventListener("input", draw);

  draw();
</script>
```

As fond as maths as you are, you want to capture this paradoxical feeling with numbers.

You start by placing to objects on a number line. The first at \(0\), and next at \(1\).

Now, you move the first object towards the second, such that with each step, the distance between them is cut in half.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }
  .top-bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 18px; }
  .distance-box { font: 15px ui-monospace, monospace; color: #4A4843; }
  .distance-box strong { color: #B45635; font-size: 18px; }
  .buttons { display: flex; flex-wrap: wrap; gap: 8px; }
  button { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 8px 14px; font: inherit; cursor: pointer; font-weight: 500; transition: background 0.15s ease; }
  button:hover:not(:disabled) { background: #9A4629; }
  button:disabled { opacity: 0.4; cursor: default; }
  button.secondary { background: #FAF9F6; color: #1E1E1E; border-color: #D9D6CE; }
  button.secondary:hover:not(:disabled) { background: #F1EFE9; }
  .line-wrap { position: relative; height: 90px; padding: 0 36px; display: flex; align-items: center; }
  .number-line { position: relative; width: 100%; height: 2px; background: #8E8A80; }
  .tick { position: absolute; top: -6px; width: 2px; height: 14px; background: #8E8A80; transform: translateX(-50%); }
  .tick-label { position: absolute; top: 16px; transform: translateX(-50%); font: 13px ui-monospace, monospace; color: #6B6963; }
  .gap-bar { position: absolute; top: -2px; right: 0; height: 6px; background: #E6B566; border-radius: 3px; transition: width 0.25s ease; }
  .dot { position: absolute; top: 50%; width: 20px; height: 20px; border-radius: 50%; transform: translate(-50%, -50%); z-index: 2; }
  .dot-moving { background: #B45635; transition: left 0.25s ease; }
  .dot-target { left: 100%; background: #1E1E1E; }
  .pos-readout { margin-top: 8px; text-align: center; font: 13px ui-monospace, monospace; color: #6B6963; }
</style>

<div class="card">
  <div class="top-bar">
    <div class="distance-box">
      Distance remaining: <strong id="distFraction">1</strong>
    </div>
    <div class="buttons">
      <button id="backBtn" class="secondary" disabled>Move backward</button>
      <button id="fwdBtn">Move forward</button>
      <button id="resetBtn" class="secondary" disabled>Reset</button>
    </div>
  </div>

  <div class="line-wrap">
    <div class="number-line">
      <div class="tick" style="left: 0%;"></div>
      <div class="tick-label" style="left: 0%;">0</div>

      <div class="tick" style="left: 50%;"></div>
      <div class="tick-label" style="left: 50%;">1/2</div>

      <div class="tick" style="left: 100%;"></div>
      <div class="tick-label" style="left: 100%;">1</div>

      <div class="gap-bar" id="gapBar"></div>
      <div class="dot dot-moving" id="movingDot"></div>
      <div class="dot dot-target"></div>
    </div>
  </div>

  <div class="pos-readout" id="posReadout">Position: 0 (Step 0)</div>
</div>

<script>
  const distFraction = document.querySelector("#distFraction");
  const posReadout = document.querySelector("#posReadout");
  const movingDot = document.querySelector("#movingDot");
  const gapBar = document.querySelector("#gapBar");
  const fwdBtn = document.querySelector("#fwdBtn");
  const backBtn = document.querySelector("#backBtn");
  const resetBtn = document.querySelector("#resetBtn");

  let step = 0;

  function render() {
    const denom = Math.pow(2, step);
    const posPct = (1 - 1 / denom) * 100;
    const gapPct = (1 / denom) * 100;

    movingDot.style.left = posPct + "%";
    gapBar.style.width = gapPct + "%";

    if (step === 0) {
      distFraction.textContent = "1";
      posReadout.textContent = "Position: 0 (Step 0)";
    } else {
      distFraction.textContent = `1/${denom.toLocaleString()}`;
      posReadout.textContent = `Position: ${(denom - 1).toLocaleString()}/${denom.toLocaleString()} (Step ${step})`;
    }

    backBtn.disabled = step === 0;
    resetBtn.disabled = step === 0;
    fwdBtn.disabled = step >= 30;
  }

  fwdBtn.addEventListener("click", () => {
    if (step < 30) {
      step++;
      render();
    }
  });

  backBtn.addEventListener("click", () => {
    if (step > 0) {
      step--;
      render();
    }
  });

  resetBtn.addEventListener("click", () => {
    step = 0;
    render();
  });

  render();
</script>
```

You keep track of the numbers this object touches in its march.

\[
\frac{1}{2}, \qquad \frac{1}{2} + \frac{1}{4} = \frac{3}{4}, \qquad \frac{1}{2} + \frac{1}{4} + \frac{1}{8} = \frac{7}{8}, \qquad \ldots
\]

You notice each number is written as a slightly longer sum, with one more power of two in it. As such, you are tempted to say if they approach anything, it should be the sum that contains the reciprocal of every power of two.

\[
\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \cdots + \frac{1}{2^n} + \cdots 
\]


On the other hand, you can see geometrically that these numbers approach one. 

So you want to say one, and some kind of infinite sum are the same thing.

\[
1 = \sum_{n=1}^{\infty} \frac{1}{2^n}
\]

But how do you add infinitely many things? Clearly no human, computer or physical thing could ever perform this task.

But if you approach maths with a sense of fearlessness, you stand strong against any ridicule, and try to make sense of this thing you've written down, because it is your creation.

So, how exactly do you, a mathematician, go about defining infinite sums?

You know that making useful definitions is more about analysing your old thoughts, than it is making new thoughts, so you return to where you began.

At no point did you actually do infinitely many operations. You wrote down a list of numbers, and each came from a perfectly reasonable finite sum.

\[
\begin{aligned}
0.5 &= \frac{1}{2} \\[6pt]
0.75 &= \frac{1}{2} + \frac{1}{4} \\[6pt]
0.875 &= \frac{1}{2} + \frac{1}{4} + \frac{1}{8} \\[6pt]
0.9375 &= \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} \\[6pt]
&\;\;\cdots
\end{aligned}
\]

You noticed the numbers in this list 'approach' one, but what does it mean to approach?

It's not just the distance between each number and one gets smaller, because the distance between the number and two also gets smaller. So what makes this have some special property?

After thinking for some time, you realise that what makes one special, is that your numbers can get arbitrarily close to one. What this means is no matter how small your desired distance, if you go down your list long enough, the numbers will eventually fall within that tiny distance of one.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 16px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); position: relative; }
  .reset-btn { position: absolute; top: 12px; right: 12px; z-index: 2; border: 1px solid #D9D6CE; border-radius: 5px; background: #FAF9F6; color: #1E1E1E; padding: 5px 10px; font: 12px system-ui, sans-serif; cursor: pointer; }
  .reset-btn:hover { background: #F1EFE9; }
  canvas { display: block; width: 100%; height: 110px; cursor: zoom-in; touch-action: manipulation; }
</style>

<div class="card">
  <button id="resetBtn" class="reset-btn">Reset</button>
  <canvas id="lineCanvas"></canvas>
</div>

<script>
  const canvas = document.querySelector("#lineCanvas");
  const ctx = canvas.getContext("2d");
  const resetBtn = document.querySelector("#resetBtn");

  const points = [];
  for (let n = 1; n <= 35; n++) {
    points.push(1 - Math.pow(2, -n));
  }

  let viewMin = -0.05;
  let viewMax = 1.25;
  let targetMin = viewMin;
  let targetMax = viewMax;

  function resize() {
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function valToX(v, w) {
    return ((v - viewMin) / (viewMax - viewMin)) * w;
  }

  function xToVal(x, w) {
    return viewMin + (x / w) * (viewMax - viewMin);
  }

  function formatLabel(num) {
    if (Math.abs(num - Math.round(num)) < 1e-12) return Math.round(num).toString();
    const span = viewMax - viewMin;
    const dec = Math.min(8, Math.max(1, Math.ceil(-Math.log10(span)) + 1));
    return Number(num.toFixed(dec)).toString();
  }

  function draw() {
    const rect = canvas.getBoundingClientRect();
    const w = rect.width;
    const h = rect.height;
    const y = 58;

    ctx.clearRect(0, 0, w, h);

    // Axis line
    ctx.strokeStyle = "#8E8A80";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, y);
    ctx.lineTo(w, y);
    ctx.stroke();

    // Ticks & labels
    const span = viewMax - viewMin;
    const rawStep = span / 5;
    const mag = Math.pow(10, Math.floor(Math.log10(rawStep)));
    const step = rawStep / mag < 2 ? mag : (rawStep / mag < 5 ? 2 * mag : 5 * mag);
    const first = Math.ceil(viewMin / step) * step;

    ctx.font = "12px ui-monospace, monospace";
    ctx.textAlign = "center";

    for (let t = first; t <= viewMax; t += step) {
      const x = valToX(t, w);
      const isOne = Math.abs(t - 1) < 1e-12;

      ctx.strokeStyle = isOne ? "#1E1E1E" : "#8E8A80";
      ctx.lineWidth = isOne ? 2.5 : 1.5;
      ctx.beginPath();
      ctx.moveTo(x, y - (isOne ? 10 : 6));
      ctx.lineTo(x, y + (isOne ? 10 : 6));
      ctx.stroke();

      ctx.fillStyle = isOne ? "#1E1E1E" : "#6B6963";
      ctx.fillText(formatLabel(t), x, y + 24);
    }

    // Sequence dots (0.5, 0.75, 0.875, ...)
    points.forEach(p => {
      if (p >= viewMin && p <= viewMax) {
        const x = valToX(p, w);
        ctx.fillStyle = "#B45635";
        ctx.beginPath();
        ctx.arc(x, y, 5, 0, Math.PI * 2);
        ctx.fill();
      }
    });
  }

  function animate() {
    viewMin += (targetMin - viewMin) * 0.22;
    viewMax += (targetMax - viewMax) * 0.22;
    draw();
    if (Math.abs(targetMin - viewMin) > 1e-11 || Math.abs(targetMax - viewMax) > 1e-11) {
      requestAnimationFrame(animate);
    } else {
      viewMin = targetMin;
      viewMax = targetMax;
      draw();
    }
  }

  canvas.addEventListener("click", (e) => {
    const rect = canvas.getBoundingClientRect();
    const clickVal = xToVal(e.clientX - rect.left, rect.width);
    const span = targetMax - targetMin;
    if (span <= 1e-8) return;

    const newSpan = span * 0.3;
    targetMin = clickVal - newSpan / 2;
    targetMax = clickVal + newSpan / 2;
    requestAnimationFrame(animate);
  });

  resetBtn.addEventListener("click", () => {
    targetMin = -0.05;
    targetMax = 1.25;
    requestAnimationFrame(animate);
  });

  window.addEventListener("resize", () => { resize(); draw(); });
  resize();
  draw();
</script>
```

Retrospectively, this might seem like a clear way to solidify what you mean by approach, but as a first time endeavour, this is actually very clever. 

You take out your pen, and write down what it means for an infinite sum to equal some number, \(X\).

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }
  .title { font-size: 16px; font-weight: 600; margin-bottom: 4px; color: #1E1E1E; }
  .sub { font-size: 13px; color: #6B6963; margin-bottom: 14px; }
  .slots { min-height: 150px; border: 1.5px dashed #D9D6CE; border-radius: 6px; padding: 10px; background: #FDFCFB; display: flex; flex-direction: column; gap: 8px; margin-bottom: 14px; }
  .slots.solved { border-style: solid; border-color: #2E7D32; background: #F2F8F2; }
  .pool { display: flex; flex-direction: column; gap: 8px; margin-bottom: 16px; }
  .chip { text-align: left; border: 1px solid #D9D6CE; border-radius: 5px; background: #FAF9F6; color: #1E1E1E; padding: 10px 14px; font: inherit; font-size: 14px; cursor: pointer; transition: all 0.15s ease; display: flex; align-items: center; gap: 10px; }
  .chip:hover { border-color: #B45635; background: #FDF6F3; }
  .chip.placed { background: #FFFFFF; border-color: #B45635; }
  .slots.solved .chip.placed { border-color: #2E7D32; }
  .step-num { font: bold 12px ui-monospace, monospace; color: #B45635; min-width: 22px; }
  .slots.solved .step-num { color: #2E7D32; }
  .actions { display: flex; align-items: center; gap: 10px; }
  button.primary { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 8px 16px; font: inherit; font-weight: 500; cursor: pointer; }
  button.primary:hover:not(:disabled) { background: #9A4629; }
  button.primary:disabled { opacity: 0.45; cursor: default; }
  button.secondary { border: 1px solid #D9D6CE; border-radius: 5px; background: #FAF9F6; color: #1E1E1E; padding: 8px 14px; font: inherit; cursor: pointer; }
  button.secondary:hover { background: #F1EFE9; }
  .status { font-size: 14px; color: #4A4843; margin-left: 4px; }
</style>

<div class="card">
  <div class="title">Assemble the definition: When does an infinite sum equal X?</div>
  <div class="sub">Click the statements below in the right logical order (click a placed line to remove it).</div>

  <div class="slots" id="slots"></div>
  <div class="pool" id="pool"></div>

  <div class="actions">
    <button id="checkBtn" class="primary" disabled>Check order</button>
    <button id="resetBtn" class="secondary">Reset</button>
    <span class="status" id="status"></span>
  </div>
</div>

<script>
  const statements = new Array(
    { id: 1, text: "Generate a list of numbers by cutting off your sum at finite points." },
    { id: 2, text: "Pick any desired target distance around X, no matter how small." },
    { id: 3, text: "Go far enough down your list of finite sums." },
    { id: 4, text: "From that point onward, every number falls within that tiny distance of X." }
  );

  const initialOrder = new Array(3, 1, 4, 2);

  const slotsEl = document.querySelector("#slots");
  const poolEl = document.querySelector("#pool");
  const checkBtn = document.querySelector("#checkBtn");
  const resetBtn = document.querySelector("#resetBtn");
  const statusEl = document.querySelector("#status");

  let placedIds = new Array();

  function render() {
    slotsEl.classList.remove("solved");
    slotsEl.innerHTML = "";
    poolEl.innerHTML = "";

    placedIds.forEach((id, index) => {
      const item = statements.find(s => s.id === id);
      const btn = document.createElement("button");
      btn.className = "chip placed";
      btn.innerHTML = `<span class="step-num">${index + 1}.</span><span>${item.text}</span>`;
      btn.addEventListener("click", () => {
        placedIds = placedIds.filter(x => x !== id);
        statusEl.textContent = "";
        render();
      });
      slotsEl.appendChild(btn);
    });

    initialOrder.forEach(id => {
      if (!placedIds.includes(id)) {
        const item = statements.find(s => s.id === id);
        const btn = document.createElement("button");
        btn.className = "chip";
        btn.innerHTML = `<span class="step-num">+</span><span>${item.text}</span>`;
        btn.addEventListener("click", () => {
          placedIds.push(id);
          statusEl.textContent = "";
          render();
        });
        poolEl.appendChild(btn);
      }
    });

    checkBtn.disabled = placedIds.length !== statements.length;
  }

  checkBtn.addEventListener("click", () => {
    const isCorrect = placedIds.every((id, idx) => id === idx + 1);
    if (isCorrect) {
      slotsEl.classList.add("solved");
      statusEl.textContent = "Spot on! That is the exact definition of convergence.";
    } else {
      statusEl.textContent = "Not quite in order, try rearranging the steps!";
    }
  });

  resetBtn.addEventListener("click", () => {
    placedIds = new Array();
    statusEl.textContent = "";
    render();
  });

  render();
</script>
```

In doing this, you just invented some maths, but it never felt like you were pulling things out of thin air. You were just trying to justify what it was the universe gave you in the first place. 

## 2. Seeking generality

You might wonder if you can find other, more general truths about these infinite sums you invented.

\[
\begin{aligned}
1 + x + x^2 + x^3 + \cdots &= ?  \\[8pt]
1 + \frac{1}{4} + \frac{1}{9} + \frac{1}{16} + \cdots &= ? \\[8pt]
1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \cdots &= ?
\end{aligned}
\]

To do so, you analyse your work to find arbitrary decisions. After all, you've learnt from extensive training that arbitrary decisions hinder generality. 

For instance, when you were shrinking the distance between your objects, you could have chosen a proportion other than a half, maybe nine tenths, and cut the rightmost piece into the same proportions and continue. Continuing this, you'd also find

\[
\frac{9}{10} + \frac{9}{100} + \frac{9}{1000} + \cdots = 1
\]

To your friends who say that this doesn't equal one, and just approaches it, you can just smile, because you know that with infinite sums, to approach and to equal mean the same thing. 

To be more general about it, let's say you cut your interval into sizes \(p\) and \(1-p\), where \(p\) is any number between zero and one. Cutting the size \(p\) into similar proportions would give you pieces of \(p^2\) and \(p(1-p)\). 

Continuing on, you'd see you get

\[
(1-p) + p(1-p) + p^2(1-p) + p^3(1-p) + \cdots = 1
\]

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }
  .top-row { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 16px; }
  .slider-wrap { display: flex; align-items: center; gap: 10px; font: 14px ui-monospace, monospace; color: #4A4843; }
  input[type="range"] { width: 130px; accent-color: #B45635; cursor: pointer; }
  .buttons { display: flex; gap: 8px; }
  button { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 8px 14px; font: inherit; font-size: 14px; cursor: pointer; font-weight: 500; transition: background 0.15s ease; }
  button:hover:not(:disabled) { background: #9A4629; }
  button:disabled { opacity: 0.45; cursor: default; }
  button.secondary { background: #FAF9F6; color: #1E1E1E; border-color: #D9D6CE; }
  button.secondary:hover:not(:disabled) { background: #F1EFE9; }
  .bar-wrap { border: 1px solid #D9D6CE; border-radius: 6px; padding: 6px; background: #FDFCFB; margin-bottom: 14px; }
  .bar { display: flex; height: 54px; width: 100%; border-radius: 4px; overflow: hidden; gap: 2px; }
  .piece { display: flex; align-items: center; justify-content: center; font: 12px ui-monospace, monospace; font-weight: 600; overflow: hidden; white-space: nowrap; transition: width 0.25s ease; }
  .piece-kept { background: #E6B566; color: #1E1E1E; border-radius: 3px; }
  .piece-rem { background: #B45635; color: white; border-radius: 3px; }
  .sum-readout { padding: 10px 14px; border-radius: 5px; background: #FAF9F6; border-left: 3px solid #B45635; font: 14px ui-monospace, monospace; color: #1E1E1E; overflow-x: auto; white-space: nowrap; }
  .rem-tag { color: #B45635; font-weight: 700; }
  sup { font-size: 0.72em; line-height: 0; }
</style>

<div class="card">
  <div class="top-row">
    <div class="slider-wrap">
      <span>Ratio p: <strong id="pLabel">0.50</strong></span>
      <input id="pSlider" type="range" min="15" max="75" step="5" value="50">
    </div>
    <div class="buttons">
      <button id="cutBtn">Cut</button>
      <button id="resetBtn" class="secondary">Reset</button>
    </div>
  </div>

  <div class="bar-wrap">
    <div class="bar" id="bar"></div>
  </div>

  <div class="sum-readout" id="sumReadout"></div>
</div>

<script>
  const pSlider = document.querySelector("#pSlider");
  const pLabel = document.querySelector("#pLabel");
  const cutBtn = document.querySelector("#cutBtn");
  const resetBtn = document.querySelector("#resetBtn");
  const bar = document.querySelector("#bar");
  const sumReadout = document.querySelector("#sumReadout");

  let cuts = 1;

  function termHTML(k) {
    if (k === 0) return "1-p";
    if (k === 1) return "p(1-p)";
    return `p<sup>${k}</sup>(1-p)`;
  }

  function remHTML(k) {
    return k === 1 ? "p" : `p<sup>${k}</sup>`;
  }

  function render() {
    const p = Number(pSlider.value) / 100;
    pLabel.textContent = p.toFixed(2);
    bar.innerHTML = "";

    const sumTerms = new Array();

    for (let k = 0; k < cuts; k++) {
      const widthPct = Math.pow(p, k) * (1 - p) * 100;
      const div = document.createElement("div");
      div.className = "piece piece-kept";
      div.style.width = widthPct + "%";
      if (widthPct > 6) div.innerHTML = termHTML(k);
      bar.appendChild(div);
      sumTerms.push(termHTML(k));
    }

    const remPct = Math.pow(p, cuts) * 100;
    const remDiv = document.createElement("div");
    remDiv.className = "piece piece-rem";
    remDiv.style.width = remPct + "%";
    if (remPct > 4) remDiv.innerHTML = remHTML(cuts);
    bar.appendChild(remDiv);

    sumReadout.innerHTML = `1 = ${sumTerms.join(" + ")} + <span class="rem-tag">${remHTML(cuts)}</span>`;
    cutBtn.disabled = cuts >= 7;
  }

  cutBtn.addEventListener("click", () => {
    if (cuts < 7) {
      cuts++;
      render();
    }
  });

  resetBtn.addEventListener("click", () => {
    cuts = 1;
    render();
  });

  pSlider.addEventListener("input", render);

  render();
</script>
```

Then, dividing both sides by \(1-p\), you get this nice formula.

\[
1 + p + p^2 + p^3 + \cdots = \frac{1}{1 - p}
\]

In this formula, the universe has offered a weird form of nonsense. Even thought the way you discovered it only makes sense for values of \(p\) between zero and one, the right hand side still makes sense for any other numbers, except maybe negative one. 

For instance, plugging in negative one, the equation gives 

\[
1 - 1 + 1 - 1 + 1 - \cdots = \frac{1}{2}
\]

This feels both pretty silly, and also the only thing it could be.

Plugging in two, the equation reads

\[
1 + 2 + 4 + 8 + \cdots = -1
\]

This doesn't even seem reasonable. 

On the one hand, rigour would dictate that you ignore these, as the list of sums that you generate by cutting of the numbers at finite points doesn't approach anything. 

But you are a curious mathematician, not a robot, so you don't let the fact that something is not sensible stop you. 

\[
1 + 2 + 4 + 8 + \cdots + 2^{n} + \cdots = -1
\]

First, notice what happens when you cut of the sum at finite points.

\[
\begin{aligned}
1 = 1 \\[8pt]
3 = 1 + 2 \\[8pt]
7 = 1 + 2 + 2^{2} \\[8pt]
15 = 1 + 2 + 2^{2} + 2^{3} \\[8pt]
31 = 1 + 2 + 2^{2} + 2^{3} + 2^{4} 
\end{aligned}
\]

They are all 1 less than a power of 2.

In general, when you add up the first \(n\) powers of \(2\), you get

\[
1 + 2 + 4 + \cdots + 2^{n} = 2^{n+1} - 1
\]


```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }
  
  .header-row { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 18px; }
  .sum-readout { font: 15px ui-monospace, monospace; color: #4A4843; }
  .sum-readout strong { color: #B45635; font-size: 18px; }
  
  .buttons { display: flex; gap: 8px; }
  button { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 8px 14px; font: inherit; cursor: pointer; font-weight: 500; transition: background 0.15s ease; }
  button:hover:not(:disabled) { background: #9A4629; }
  button:disabled { opacity: 0.4; cursor: default; }
  button.secondary { background: #FAF9F6; color: #1E1E1E; border-color: #D9D6CE; }
  button.secondary:hover:not(:disabled) { background: #F1EFE9; }

  .visual-stage { background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; padding: 18px 16px; margin-bottom: 16px; }
  .bar-label { display: flex; justify-content: space-between; font: 12px ui-monospace, monospace; color: #6B6963; margin-bottom: 6px; }
  
  .bar-track { display: flex; width: 100%; height: 42px; background: #F1EFE9; border-radius: 5px; overflow: hidden; border: 1px solid #E5E2DC; }
  .block { display: flex; align-items: center; justify-content: center; height: 100%; font: 13px ui-monospace, monospace; font-weight: 600; color: #FFFFFF; background: #B45635; border-right: 1px solid rgba(255,255,255,0.35); transition: width 0.3s ease; overflow: hidden; white-space: nowrap; }
  .block:nth-child(even) { background: #9E482A; }
  .block-missing { display: flex; align-items: center; justify-content: center; height: 100%; font: 12px ui-monospace, monospace; font-weight: 600; color: #8A6218; background: repeating-linear-gradient(45deg, #FBF0D9, #FBF0D9 6px, #F5E1B5 6px, #F5E1B5 12px); border-left: 2px dashed #E6B566; transition: width 0.3s ease; overflow: hidden; white-space: nowrap; }

  .equation-box { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; padding: 12px 14px; background: #FAF9F6; border: 1px solid #EAE7E0; border-radius: 6px; font: 14px ui-monospace, monospace; }
  .eq-terms { color: #1E1E1E; }
  .eq-formula { color: #6B6963; }
  .eq-formula span { color: #B45635; font-weight: 600; }
</style>

<div class="card">
  <div class="header-row">
    <div class="sum-readout">
      Partial sum (n = <span id="nVal">0</span>): <strong id="sumVal">1</strong>
    </div>
    <div class="buttons">
      <button id="removeBtn" class="secondary" disabled>Remove term</button>
      <button id="addBtn">Add next power</button>
      <button id="resetBtn" class="secondary" disabled>Reset</button>
    </div>
  </div>

  <div class="visual-stage">
    <div class="bar-label">
      <span>Sum of blocks: <strong id="sumLabel" style="color:#1E1E1E;">1</strong></span>
      <span>Next power of 2: <strong id="targetLabel" style="color:#1E1E1E;">2¹ = 2</strong></span>
    </div>
    <div class="bar-track" id="barTrack"></div>
  </div>

  <div class="equation-box">
    <div class="eq-terms" id="eqTerms">1 = 1</div>
    <div class="eq-formula" id="eqFormula">2<sup>1</sup> − 1 = <span>1</span></div>
  </div>
</div>

<script>
  const nVal = document.querySelector("#nVal");
  const sumVal = document.querySelector("#sumVal");
  const sumLabel = document.querySelector("#sumLabel");
  const targetLabel = document.querySelector("#targetLabel");
  const barTrack = document.querySelector("#barTrack");
  const eqTerms = document.querySelector("#eqTerms");
  const eqFormula = document.querySelector("#eqFormula");

  const addBtn = document.querySelector("#addBtn");
  const removeBtn = document.querySelector("#removeBtn");
  const resetBtn = document.querySelector("#resetBtn");

  let n = 0; // Highest exponent included (0 means just 2^0 = 1)
  const MAX_N = 6; // Goes up to 1 + 2 + 4 + 8 + 16 + 32 + 64 = 127

  function render() {
    const nextPower = Math.pow(2, n + 1);
    const partialSum = nextPower - 1;

    // Update top readouts
    nVal.textContent = n;
    sumVal.textContent = partialSum;
    sumLabel.textContent = partialSum;
    targetLabel.innerHTML = `2<sup>${n + 1}</sup> = ${nextPower}`;

    // Build proportional blocks inside the bar of total width 2^(n+1)
    barTrack.innerHTML = "";
    const terms = [];

    for (let i = 0; i <= n; i++) {
      const val = Math.pow(2, i);
      terms.push(val);
      const pct = (val / nextPower) * 100;

      const block = document.createElement("div");
      block.className = "block";
      block.style.width = `${pct}%`;
      // Hide label if the slice becomes too narrow to read cleanly
      block.textContent = pct >= 5 ? val : "";
      block.title = `2^${i} = ${val}`;
      barTrack.appendChild(block);
    }

    // Add the missing "1" gap at the right edge
    const missingPct = (1 / nextPower) * 100;
    const missingBlock = document.createElement("div");
    missingBlock.className = "block-missing";
    missingBlock.style.width = `${missingPct}%`;
    missingBlock.textContent = missingPct >= 4.5 ? "+1" : "";
    missingBlock.title = "Missing 1 unit to reach 2^(n+1)";
    barTrack.appendChild(missingBlock);

    // Update bottom equation breakdown
    eqTerms.textContent = `${terms.join(" + ")} = ${partialSum}`;
    eqFormula.innerHTML = `2<sup>${n + 1}</sup> − 1 = <span>${partialSum}</span>`;

    // Button states
    removeBtn.disabled = n === 0;
    resetBtn.disabled = n === 0;
    addBtn.disabled = n >= MAX_N;
  }

  addBtn.addEventListener("click", () => {
    if (n < MAX_N) {
      n++;
      render();
    }
  });

  removeBtn.addEventListener("click", () => {
    if (n > 0) {
      n--;
      render();
    }
  });

  resetBtn.addEventListener("click", () => {
    n = 0;
    render();
  });

  render();
</script>
```























In the real numbers, both series fail an important test: their terms do not get
closer to zero. The first partial sums grow without bound; the alternating
ones keep jumping between $1$ and $0$. Neither has an ordinary sum. The
algebra sandbox has not disproved arithmetic. It has shown that “add the
series” needs a meaning before we can use the rules for finite sums.

## 2. Invent a meaning for “close”

Return to the gentle series

\[
1+\frac12+\frac14+\cdots.
\]

After $N$ terms, its partial sum is
$s_N=2(1-2^{-N})$. Its distance from $2$ is $2^{1-N}$. You can make that
gap smaller than any positive tolerance $\epsilon$ by taking enough terms.
And because the gaps keep shrinking, every later partial sum stays inside
the same target zone.

Play the game: choose how tiny the target zone around $2$ should be, then
choose a number of terms. Can you trap the sum, and every sum after it?

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; }
  .controls { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; align-items: center; }
  label { display: block; font-weight: 600; }
  input { width: 100%; accent-color: #B45635; }
  output { color: #B45635; font: 14px ui-monospace, monospace; }
  button { margin: 12px 8px 0 0; border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 9px 12px; font: inherit; cursor: pointer; }
  button.secondary { background: white; color: #1E1E1E; border-color: #D9D6CE; }
  .answer { min-height: 42px; margin-top: 12px; padding: 10px; background: #F1EFE9; border-left: 3px solid #B45635; }
  .track { position: relative; height: 34px; margin: 18px 4px 5px; border-bottom: 2px solid #8E8A80; }
  .zone { position: absolute; bottom: -5px; height: 12px; background: #e6b566; opacity: .75; border-radius: 8px; }
  .point { position: absolute; bottom: -8px; width: 10px; height: 18px; background: #B45635; border-radius: 5px; transform: translateX(-50%); }
  .labels { display: flex; justify-content: space-between; color: #6B6963; font: 12px ui-monospace, monospace; }
</style>
<div class="card">
  <div class="controls">
    <label>Target tolerance ε: <output id="epsLabel"></output><input id="eps" type="range" min="0" max="40" value="20"></label>
    <label>Terms chosen, N: <output id="nLabel"></output><input id="n" type="range" min="1" max="18" value="6"></label>
  </div>
  <div class="track"><div class="zone" id="zone"></div><div class="point" id="point"></div></div>
  <div class="labels"><span>1.4</span><span>partial sum →</span><span>2.2</span></div>
  <button id="check">Check my N</button><button id="reveal" class="secondary">Show the smallest N</button>
  <div id="answer" class="answer" aria-live="polite">Can you make every partial sum from N onward stay within ε of 2?</div>
</div>
<script>
  const eps = document.querySelector("#eps");
  const n = document.querySelector("#n");
  const epsLabel = document.querySelector("#epsLabel");
  const nLabel = document.querySelector("#nLabel");
  const answer = document.querySelector("#answer");
  function tolerance() { return Math.pow(10, -4 + Number(eps.value) / 10); }
  function smallestN(e) {
    let count = 0;
    while (Math.pow(2, 1 - count) >= e) count++;
    return count;
  }
  function draw() {
    const e = tolerance();
    const count = Number(n.value);
    const sum = 2 * (1 - Math.pow(2, -count));
    epsLabel.textContent = e.toExponential(2);
    nLabel.textContent = count;
    const left = Math.max(0, Math.min(100, ((2 - e - 1.4) / .8) * 100));
    const right = Math.max(0, Math.min(100, ((2 + e - 1.4) / .8) * 100));
    const zone = document.querySelector("#zone");
    zone.style.left = left + "%";
    zone.style.width = Math.max(1, right - left) + "%";
    document.querySelector("#point").style.left = Math.max(0, Math.min(100, ((sum - 1.4) / .8) * 100)) + "%";
  }
  eps.addEventListener("input", draw);
  n.addEventListener("input", draw);
  document.querySelector("#check").addEventListener("click", () => {
    const e = tolerance();
    const count = Number(n.value);
    if (Math.pow(2, 1 - count) < e) {
      answer.textContent = "You win: from N = " + count + " onward, every partial sum is less than ε = " + e.toExponential(2) + " away from 2.";
    } else {
      answer.textContent = "Not quite. At N = " + count + ", the remaining gap is " + Math.pow(2, 1 - count).toExponential(2) + ". Try more terms.";
    }
  });
  document.querySelector("#reveal").addEventListener("click", () => {
    const count = smallestN(tolerance());
    n.value = count;
    draw();
    answer.textContent = "The smallest winning choice is N = " + count + ", because 2^(1−N) < ε. Every later partial sum is even closer.";
  });
  draw();
</script>
```

You have just invented the central idea of a limit: no matter how demanding a
target zone someone chooses, you can find a point in the sequence after which
all the terms stay inside it. In symbols, for every $\epsilon>0$, there is an
$N$ such that $n\ge N$ implies $|s_n-2|<\epsilon$. The symbols are a compact
record of the game you just played.

## 3. What if the ruler is the hidden assumption?

The game used the ordinary distance $|A-B|$. That choice feels inevitable
because it is the one our rulers use. But perhaps “close” is something we can
choose, as long as the choice behaves coherently.

A distance should be nonnegative and symmetric, be zero exactly when two
things are the same, and obey a triangle inequality. On a number line, we
usually also want moving both points by the same amount not to change their
distance. That last property is called translation-invariance. It is a useful
extra check, not a substitute for the metric rules.

Try a few candidates. The squared-difference rule
$|A^2-B^2|$ looks plausible at first, but does it even distinguish different
numbers reliably? And does adding $5$ to both inputs leave the distance alone?

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; }
  .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; align-items: end; }
  label { display: block; font-size: 13px; font-weight: 600; }
  input, select { width: 100%; margin-top: 4px; padding: 8px; border: 1px solid #D9D6CE; border-radius: 4px; background: white; font: inherit; }
  button { margin-top: 12px; border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 9px 12px; font: inherit; cursor: pointer; }
  .result { min-height: 56px; margin-top: 12px; padding: 11px; background: #F1EFE9; border-left: 3px solid #B45635; }
  .small { color: #6B6963; font-size: 12px; }
</style>
<div class="card">
  <div class="grid">
    <label>A<input id="a" type="number" value="3"></label>
    <label>B<input id="b" type="number" value="7"></label>
    <label>Candidate distance
      <select id="metric">
        <option value="usual">Usual: |A − B|</option>
        <option value="adic">2-adic: 2^(−v₂(A − B))</option>
        <option value="broken">Broken: |A² − B²|</option>
      </select>
    </label>
  </div>
  <button id="test">Compare before and after adding 5</button>
  <div id="result" class="result" aria-live="polite">Try a distance rule and see whether the same shift preserves it.</div>
  <div class="small">Translation-invariance is a helpful geometry check. Passing this test alone does not prove a rule is a metric.</div>
</div>
<script>
  const a = document.querySelector("#a");
  const b = document.querySelector("#b");
  const metric = document.querySelector("#metric");
  const result = document.querySelector("#result");
  function valuation(value) {
    if (value === 0n) return Infinity;
    let count = 0;
    while (value % 2n === 0n) { value /= 2n; count++; }
    return count;
  }
  function distance(x, y) {
    const difference = x - y;
    if (metric.value === "usual") return (difference < 0n ? -difference : difference).toString();
    if (metric.value === "broken") {
      const squaredDifference = x * x - y * y;
      return (squaredDifference < 0n ? -squaredDifference : squaredDifference).toString();
    }
    if (difference === 0n) return 0;
    return "1/2^" + valuation(difference);
  }
  document.querySelector("#test").addEventListener("click", () => {
    if (!/^-?\d+$/.test(a.value) || !/^-?\d+$/.test(b.value)) {
      result.textContent = "Enter two whole numbers first.";
      return;
    }
    const x = BigInt(a.value);
    const y = BigInt(b.value);
    const before = distance(x, y);
    const after = distance(x + 5n, y + 5n);
    const unchanged = before === after;
    result.textContent = "Before: " + before + ". After shifting both by 5: " + after + ". " +
      (unchanged ? "This rule passes this translation test." : "The distance changed: this rule fails translation-invariance.");
  });
</script>
```

Translation-invariance does not force us to use the usual ruler. It asks only
that a geometry treat every location consistently. What if closeness depends
not on how far apart two numbers look, but on how divisible their difference
is by $2$?

## 4. Walk into the 2-adic rooms

Two integers share a room at level $k$ when they have the same remainder after
division by $2^k$. For example, numbers in the room $3 \pmod 8$ are all the
integers that leave remainder $3$ on division by $8$. Each room splits into
two smaller rooms at the next level: the numbers that are $3 \pmod {16}$, and
the numbers that are $11 \pmod {16}$.

The 2-adic distance between different integers is
\[
d_2(A,B)=2^{-v_2(A-B)},
\]
where $v_2(m)$ counts how many factors of $2$ divide $m$. If the difference is
divisible by $2^8$, the numbers share a room eight levels deep and are very
close in this geometry. The integers $1$ and $9$ differ by $8$, so their
2-adic distance is $1/8$—even though they are eight units apart on the usual
line.

Enter two numbers. Follow their shared rooms until they split.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 16px; background: #FAF9F6; color: #1E1E1E; font: 14px/1.4 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; }
  .controls { display: flex; flex-wrap: wrap; gap: 10px; align-items: end; }
  label { display: grid; gap: 4px; font-weight: 600; }
  input { width: 140px; padding: 8px; border: 1px solid #D9D6CE; border-radius: 4px; font: inherit; }
  button { padding: 9px 12px; border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; font: inherit; cursor: pointer; }
  .result { margin: 12px 0; color: #B45635; font-weight: 700; }
  .tree { max-height: 225px; overflow: auto; padding: 8px; background: #F1EFE9; border-radius: 5px; }
  .room { margin: 5px 0 5px 8px; padding: 7px; border: 1px solid #9db8a8; border-radius: 5px; background: #FAF9F6; }
  .room.split { border-color: #B45635; }
  .branch { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; margin-top: 7px; }
  .leaf { padding: 7px; border: 1px solid #D9D6CE; border-radius: 4px; background: white; }
  .sum { margin-top: 12px; padding-top: 10px; border-top: 1px solid #D9D6CE; }
  .rows { display: grid; grid-template-columns: repeat(6, 1fr); gap: 4px; margin-top: 8px; }
  .level { padding: 5px 2px; text-align: center; border: 1px solid #D9D6CE; border-radius: 4px; font: 11px ui-monospace, monospace; }
  .level.same { background: #dce9df; border-color: #8ca993; }
  .level.split { background: #f3ddd4; border-color: #B45635; }
</style>
<div class="card">
  <div class="controls">
    <label>First integer A<input id="a" type="number" value="1"></label>
    <label>Second integer B<input id="b" type="number" value="9"></label>
    <button id="compare">Find our shared rooms</button>
  </div>
  <div id="result" class="result" aria-live="polite"></div>
  <div id="tree" class="tree"></div>
  <div class="sum">
    <button id="watch">Watch 1 + 2 + 4 + ... converge</button>
    <div id="sumText">Each new term puts the partial sum in a deeper room with −1.</div>
    <div id="rows" class="rows"></div>
  </div>
</div>
<script>
  const inputA = document.querySelector("#a");
  const inputB = document.querySelector("#b");
  const result = document.querySelector("#result");
  const tree = document.querySelector("#tree");
  const rows = document.querySelector("#rows");
  const sumText = document.querySelector("#sumText");
  let timer = null;
  function parseInteger(input) {
    if (!/^-?\d+$/.test(input.value)) throw new Error("Please enter whole integers.");
    return BigInt(input.value);
  }
  function positiveRemainder(value, modulus) {
    return ((value % modulus) + modulus) % modulus;
  }
  function valuation(value) {
    if (value === 0n) return Infinity;
    let count = 0;
    while (value % 2n === 0n) { value /= 2n; count++; }
    return count;
  }
  function room(label, split) {
    const element = document.createElement("div");
    element.className = "room" + (split ? " split" : "");
    element.textContent = label;
    return element;
  }
  function compare() {
    try {
      const a = parseInteger(inputA);
      const b = parseInteger(inputB);
      const depth = a === b ? 10 : valuation(a - b);
      result.textContent = a === b
        ? "Same integer: distance 0. They share every room, however deep you go."
        : "They share " + depth + " rooms; 2-adic distance = 1/2^" + depth + " = " + Math.pow(2, -depth) + ".";
      tree.replaceChildren();
      let parent = room("All integers", false);
      tree.appendChild(parent);
      let current = parent;
      const last = Math.min(12, depth === Infinity ? 10 : depth + 1);
      for (let k = 1; k <= last; k++) {
        const modulus = 1n << BigInt(k);
        const ra = positiveRemainder(a, modulus);
        const rb = positiveRemainder(b, modulus);
        if (ra === rb) {
          const child = room("Shared room: x ≡ " + ra + " (mod 2^" + k + ")", false);
          current.appendChild(child);
          current = child;
        } else {
          const split = room("At level " + k + " the shared room splits:", true);
          const branches = document.createElement("div");
          branches.className = "branch";
          const left = document.createElement("div");
          left.className = "leaf";
          left.textContent = "A is in x ≡ " + ra + " (mod 2^" + k + ")";
          const right = document.createElement("div");
          right.className = "leaf";
          right.textContent = "B is in x ≡ " + rb + " (mod 2^" + k + ")";
          branches.append(left, right);
          split.appendChild(branches);
          current.appendChild(split);
          break;
        }
      }
    } catch (error) {
      result.textContent = error.message;
      tree.replaceChildren();
    }
  }
  function showStep(n) {
    rows.replaceChildren();
    for (let k = 1; k <= 12; k++) {
      const cell = document.createElement("div");
      cell.className = "level " + (k <= n ? "same" : "split");
      cell.textContent = "2^" + k + (k <= n ? ": same" : ": split");
      rows.appendChild(cell);
    }
    const partial = (1n << BigInt(n)) - 1n;
    sumText.textContent = "After " + n + " terms: Sₙ = " + partial + ". It shares " + n +
      " rooms with −1, so d₂(Sₙ, −1) = 1/2^" + n + ".";
  }
  document.querySelector("#compare").addEventListener("click", compare);
  document.querySelector("#watch").addEventListener("click", () => {
    if (timer) { clearInterval(timer); timer = null; }
    let n = 0;
    showStep(0);
    timer = setInterval(() => {
      n++;
      showStep(n);
      if (n === 12) { clearInterval(timer); timer = null; }
    }, 500);
  });
  compare();
</script>
```

There is a useful reveal hiding in the last button. After $N$ terms,
\[
S_N=1+2+\cdots+2^{N-1}=2^N-1.
\]
So $S_N-(-1)=2^N$: the partial sum and $-1$ share the first $N$ rooms.
Their 2-adic distance is $2^{-N}$, which tends to zero. In this geometry,
the infinite series really does converge to $-1$. The algebra from the first
sandbox now has a home: the terms get 2-adically small, and the series
converges in the 2-adic number system.

This is not a loophole that makes every divergent series add up. The
alternating series still fails the basic test here: its terms are $1$ and
$-1$, whose 2-adic distances from zero are both $1$. They do not approach
zero, so its partial sums do not converge 2-adically either. The earlier
$1/2$ was a formal or regularized value, not its ordinary sum in this new
geometry.

## 5. Discovering a world, or inventing a game?

The path was circular in the best way. A suspicious pattern gave us a
question. To take that question seriously, we changed what “close” means.
That choice made a new kind of convergence possible, and the new convergence
gave the pattern a precise meaning.

The 2-adic numbers are not just a trick for rescuing one series. They form a
whole number system used in parts of modern number theory. But the first step
was modest: notice the hidden ruler, then ask what would happen if we built a
different one.
