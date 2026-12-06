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
  sup { font-size: 0.72em; line-height: 0; }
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
      <span>Next power of 2: <strong id="targetLabel" style="color:#1E1E1E;">2<sup>1</sup> = 2</strong></span>
    </div>
    <div class="bar-track" id="barTrack"></div>
  </div>

  <div class="equation-box">
    <div class="eq-terms" id="eqTerms">1 = 1</div>
    <div class="eq-formula" id="eqFormula">2<sup>1</sup> &minus; 1 = <span>1</span></div>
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

  let n = 0;
  const MAX_N = 6;

  function render() {
    const nextPower = Math.pow(2, n + 1);
    const partialSum = nextPower - 1;

    nVal.textContent = n;
    sumVal.textContent = partialSum;
    sumLabel.textContent = partialSum;
    targetLabel.innerHTML = `2<sup>${n + 1}</sup> = ${nextPower}`;

    barTrack.innerHTML = "";
    const terms = [];

    for (let i = 0; i <= n; i++) {
      const val = Math.pow(2, i);
      terms.push(val);
      const pct = (val / nextPower) * 100;

      const block = document.createElement("div");
      block.className = "block";
      block.style.width = `${pct}%`;
      block.textContent = pct >= 5 ? val : "";
      block.title = `2^${i} = ${val}`;
      barTrack.appendChild(block);
    }

    const missingPct = (1 / nextPower) * 100;
    const missingBlock = document.createElement("div");
    missingBlock.className = "block-missing";
    missingBlock.style.width = `${missingPct}%`;
    missingBlock.textContent = missingPct >= 4.5 ? "+1" : "";
    missingBlock.title = "Missing 1 unit to reach 2^(n+1)";
    barTrack.appendChild(missingBlock);

    eqTerms.textContent = `${terms.join(" + ")} = ${partialSum}`;
    eqFormula.innerHTML = `2<sup>${n + 1}</sup> &minus; 1 = <span>${partialSum}</span>`;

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

You decide to humour the universe, and assume that these numbers, all one less than a power of two, actually do approach negative one.

By adding one to every term in the sequence, we can state the powers of two approach zero.

You now think to yourself, is there any way in which apparently large powers of two can be considered small?

In effect, you are trying to make this formula more general:

\[
1 + p + p^2 + p^3 + \cdots = \frac{1}{1 - p}
\]

You have now learnt to look for any places where you made an arbitrary choice, to make your result more general.

Here, that place turns out to be quite sneaky, so sneaky that it took mathematicians until the \(20^{th}\) century to find it.

It is the way that we define distance between two rational numbers.

Organising numbers on a line, might not be the only reasonable way to organise them.

## 3. Invent a meaning for closeness

The idea of distance, is a function, that takes in two numbers, and outputs a number indicating how far apart they are.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }

  .rule-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 18px; }
  .rule-label { font-size: 13px; font-weight: 600; color: #4A4843; text-transform: uppercase; letter-spacing: 0.04em; }
  .rule-pills { display: flex; flex-wrap: wrap; gap: 6px; }
  .pill { border: 1px solid #D9D6CE; border-radius: 5px; background: #FAF9F6; color: #1E1E1E; padding: 6px 12px; font: 13px ui-monospace, monospace; cursor: pointer; transition: all 0.15s ease; }
  .pill:hover { background: #F1EFE9; }
  .pill.active { background: #B45635; border-color: #B45635; color: #FFFFFF; font-weight: 600; }

  .machine-stage { display: flex; flex-direction: column; gap: 16px; background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; padding: 18px 16px; margin-bottom: 16px; }
  
  .line-area { position: relative; height: 76px; margin: 0 22px; display: flex; align-items: center; user-select: none; }
  .track { position: relative; width: 100%; height: 2px; background: #8E8A80; }
  .tick { position: absolute; top: -5px; width: 1px; height: 12px; background: #B5B1A8; transform: translateX(-50%); }
  .tick.major { height: 16px; top: -7px; width: 2px; background: #6B6963; }
  .tick-num { position: absolute; top: 16px; transform: translateX(-50%); font: 12px ui-monospace, monospace; color: #6B6963; }
  
  .span-bar { position: absolute; top: -3px; height: 8px; background: #E6B566; border-radius: 4px; opacity: 0.85; pointer-events: none; }
  
  .handle { position: absolute; top: 50%; width: 26px; height: 26px; border-radius: 50%; transform: translate(-50%, -50%); display: flex; align-items: center; justify-content: center; font: 12px ui-monospace, monospace; font-weight: 700; color: #FFFFFF; cursor: grab; z-index: 3; box-shadow: 0 2px 4px rgba(0,0,0,0.18); transition: transform 0.1s ease; }
  .handle:active { cursor: grabbing; transform: translate(-50%, -50%) scale(1.12); }
  .handle-a { background: #1E1E1E; }
  .handle-b { background: #B45635; }

  .function-box { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; padding: 14px 16px; background: #FAF9F6; border: 1px solid #EAE7E0; border-radius: 6px; font: 14px ui-monospace, monospace; }
  .inputs-readout { display: flex; align-items: center; gap: 10px; color: #4A4843; }
  .badge { display: inline-block; padding: 2px 8px; border-radius: 4px; font-weight: 700; color: #FFFFFF; }
  .badge-a { background: #1E1E1E; }
  .badge-b { background: #B45635; }

  .output-readout { font-size: 16px; color: #1E1E1E; }
  .output-readout strong { color: #B45635; font-size: 20px; }

  .note-bar { font-size: 13.5px; color: #57544E; line-height: 1.45; }
  .note-bar strong { color: #1E1E1E; }
</style>

<div class="card">
  <div class="rule-bar">
    <span class="rule-label">Distance Function d(a, b)</span>
    <div class="rule-pills" id="rulePills">
      <button class="pill active" data-rule="standard">|a &minus; b| (Usual)</button>
      <button class="pill" data-rule="discrete">0 or 1 (Discrete)</button>
      <button class="pill" data-rule="signed">a &minus; b (Broken?)</button>
    </div>
  </div>

  <div class="machine-stage">
    <div class="line-area" id="lineArea">
      <div class="track" id="track">
        <div class="span-bar" id="spanBar"></div>
        <div class="handle handle-a" id="handleA" title="Drag point a">a</div>
        <div class="handle handle-b" id="handleB" title="Drag point b">b</div>
      </div>
    </div>

    <div class="function-box">
      <div class="inputs-readout">
        <span>Inputs:</span>
        <span><span class="badge badge-a">a</span> = <strong id="valA">-2</strong></span>
        <span><span class="badge badge-b">b</span> = <strong id="valB">3</strong></span>
      </div>
      <div class="output-readout">
        d(<span id="fnA">-2</span>, <span id="fnB">3</span>) = <strong id="outputVal">5</strong>
      </div>
    </div>
  </div>

  <div class="note-bar" id="noteBar">
    <strong>Usual distance:</strong> Counts the number of steps between <em>a</em> and <em>b</em>. Notice that swapping <em>a</em> and <em>b</em> gives the exact same output, and overlapping them gives 0.
  </div>
</div>

<script>
  const lineArea = document.querySelector("#lineArea");
  const track = document.querySelector("#track");
  const spanBar = document.querySelector("#spanBar");
  const handleA = document.querySelector("#handleA");
  const handleB = document.querySelector("#handleB");

  const valA = document.querySelector("#valA");
  const valB = document.querySelector("#valB");
  const fnA = document.querySelector("#fnA");
  const fnB = document.querySelector("#fnB");
  const outputVal = document.querySelector("#outputVal");
  const noteBar = document.querySelector("#noteBar");
  const pills = document.querySelectorAll(".pill");

  const MIN = -5;
  const MAX = 5;
  let posA = -2;
  let posB = 3;
  let currentRule = "standard";
  let dragging = null;

  // Build integer ticks from -5 to 5
  for (let i = MIN; i <= MAX; i++) {
    const pct = ((i - MIN) / (MAX - MIN)) * 100;
    const tick = document.createElement("div");
    tick.className = i === 0 ? "tick major" : "tick";
    tick.style.left = `${pct}%`;
    track.appendChild(tick);

    const label = document.createElement("div");
    label.className = "tick-num";
    label.style.left = `${pct}%`;
    label.textContent = i;
    track.appendChild(label);
  }

  function computeDistance(a, b, rule) {
    if (rule === "standard") return Math.abs(a - b);
    if (rule === "discrete") return a === b ? 0 : 1;
    if (rule === "signed") return a - b;
    return 0;
  }

  function render() {
    const pctA = ((posA - MIN) / (MAX - MIN)) * 100;
    const pctB = ((posB - MIN) / (MAX - MIN)) * 100;

    handleA.style.left = `${pctA}%`;
    handleB.style.left = `${pctB}%`;

    const leftPct = Math.min(pctA, pctB);
    const widthPct = Math.abs(pctA - pctB);
    spanBar.style.left = `${leftPct}%`;
    spanBar.style.width = `${widthPct}%`;

    // Offset overlapping handles slightly so both remain grabbable
    if (posA === posB) {
      handleA.style.top = "36%";
      handleB.style.top = "64%";
    } else {
      handleA.style.top = "50%";
      handleB.style.top = "50%";
    }

    valA.textContent = posA;
    valB.textContent = posB;
    fnA.textContent = posA;
    fnB.textContent = posB;

    const d = computeDistance(posA, posB, currentRule);
    outputVal.textContent = d;

    if (currentRule === "standard") {
      noteBar.innerHTML = "<strong>Usual distance:</strong> Counts the steps between <em>a</em> and <em>b</em>. Swapping <em>a</em> and <em>b</em> gives the same answer, and overlapping them gives 0.";
    } else if (currentRule === "discrete") {
      noteBar.innerHTML = "<strong>Discrete distance:</strong> Outputs 0 if <em>a</em> and <em>b</em> are the exact same point, and 1 otherwise. Weird, yet completely valid mathematically!";
    } else if (currentRule === "signed") {
      noteBar.innerHTML = "<strong>Wait a second:</strong> If <em>a</em> is to the left of <em>b</em>, <em>a &minus; b</em> is negative! Can two numbers be &minus;" + Math.abs(d) + " units apart? That breaks our intuition of distance.";
    }
  }

  function updateFromClientX(clientX) {
    const rect = track.getBoundingClientRect();
    const ratio = Math.max(0, Math.min(1, (clientX - rect.left) / rect.width));
    const snapped = Math.round(MIN + ratio * (MAX - MIN));
    if (dragging === "a") posA = snapped;
    if (dragging === "b") posB = snapped;
    render();
  }

  handleA.addEventListener("pointerdown", (e) => {
    dragging = "a";
    handleA.setPointerCapture(e.pointerId);
  });

  handleB.addEventListener("pointerdown", (e) => {
    dragging = "b";
    handleB.setPointerCapture(e.pointerId);
  });

  window.addEventListener("pointermove", (e) => {
    if (!dragging) return;
    updateFromClientX(e.clientX);
  });

  window.addEventListener("pointerup", () => {
    dragging = null;
  });

  pills.forEach((pill) => {
    pill.addEventListener("click", () => {
      pills.forEach((p) => p.classList.remove("active"));
      pill.classList.add("active");
      currentRule = pill.dataset.rule;
      render();
    });
  });

  render();
</script>
```





