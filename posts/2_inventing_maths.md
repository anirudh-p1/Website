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

  .display-box { text-align: center; padding: 18px 16px; background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; margin-bottom: 18px; font: 20px ui-monospace, monospace; color: #1E1E1E; }
  .display-box strong { color: #B45635; font-size: 26px; }

  .sliders { display: flex; flex-direction: column; gap: 14px; margin-bottom: 20px; }
  .slider-row { display: flex; align-items: center; gap: 14px; }
  .slider-label { width: 64px; font: 14px ui-monospace, monospace; font-weight: 600; color: #4A4843; }
  .slider-label span { color: #1E1E1E; }
  input[type="range"] { flex: 1; accent-color: #B45635; cursor: pointer; }
  input[type="range"].accent-dark { accent-color: #1E1E1E; }

  .modes { display: flex; flex-wrap: wrap; gap: 8px; }
  .mode-btn { flex: 1; min-width: 120px; border: 1px solid #D9D6CE; border-radius: 5px; background: #FAF9F6; color: #1E1E1E; padding: 9px 12px; font: 13.5px ui-monospace, monospace; cursor: pointer; transition: all 0.15s ease; text-align: center; }
  .mode-btn:hover { background: #F1EFE9; }
  .mode-btn.active { background: #B45635; border-color: #B45635; color: #FFFFFF; font-weight: 600; }
</style>

<div class="card">
  <div class="display-box">
    dist(<span id="dispA">-2</span>, <span id="dispB">3</span>) = <strong id="dispOut">5</strong>
  </div>

  <div class="sliders">
    <div class="slider-row">
      <div class="slider-label">a = <span id="valA">-2</span></div>
      <input id="sliderA" class="accent-dark" type="range" min="-10" max="10" value="-2">
    </div>
    <div class="slider-row">
      <div class="slider-label">b = <span id="valB">3</span></div>
      <input id="sliderB" type="range" min="-10" max="10" value="3">
    </div>
  </div>

  <div class="modes" id="modes">
    <button class="mode-btn active" data-mode="usual">|a &minus; b|</button>
    <button class="mode-btn" data-mode="discrete">0 or 1</button>
    <button class="mode-btn" data-mode="signed">a &minus; b</button>
  </div>
</div>

<script>
  const dispA = document.querySelector("#dispA");
  const dispB = document.querySelector("#dispB");
  const dispOut = document.querySelector("#dispOut");
  const valA = document.querySelector("#valA");
  const valB = document.querySelector("#valB");
  const sliderA = document.querySelector("#sliderA");
  const sliderB = document.querySelector("#sliderB");
  const modeBtns = document.querySelectorAll(".mode-btn");

  let mode = "usual";

  function calc(a, b, m) {
    if (m === "usual") return Math.abs(a - b);
    if (m === "discrete") return a === b ? 0 : 1;
    if (m === "signed") return a - b;
    return 0;
  }

  function render() {
    const a = Number(sliderA.value);
    const b = Number(sliderB.value);

    valA.textContent = a;
    valB.textContent = b;
    dispA.textContent = a;
    dispB.textContent = b;
    dispOut.textContent = calc(a, b, mode);
  }

  sliderA.addEventListener("input", render);
  sliderB.addEventListener("input", render);

  modeBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      modeBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      mode = btn.dataset.mode;
      render();
    });
  });

  render();
</script>
```

But, you can define this as different things.

You could come up with a completely random idea of distance, but if you want to come up with a new distance function the way you use a normal distance function, it should share some of the same properties.

For example, the distance between two numbers shouldn't change if you shift them both by the same amount. So zero and four should be the same distance away as one and five, even if that same distance is something other than four as we are used to.

\[
dist(A,B) = dist(A + x, B + x) \; \text{for all} \; x
\]

Let's call this property 'Shift Invariance'

There are other properties you want your notion of distance to have as well, like the triangle inequality, but before we worry about those, let's start thinking about an idea of distance that could make powers of two approach zero, and that has shift invariance.

With enough time and a bit of luck, you might think to organise your numbers into rooms, subrooms, sub-subrooms and so on.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }

  .top-bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 16px; }
  .status { font: 14px ui-monospace, monospace; color: #4A4843; }
  .status strong { color: #B45635; font-size: 16px; }

  .buttons { display: flex; gap: 8px; }
  button { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 8px 14px; font: inherit; cursor: pointer; font-weight: 500; transition: background 0.15s ease; }
  button:hover:not(:disabled) { background: #9A4629; }
  button:disabled { opacity: 0.4; cursor: default; }
  button.secondary { background: #FAF9F6; color: #1E1E1E; border-color: #D9D6CE; }
  button.secondary:hover:not(:disabled) { background: #F1EFE9; }

  .stage { background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; padding: 16px; overflow-x: auto; }

  .nest-box { border: 1.5px solid #D9D6CE; border-radius: 7px; padding: 12px 14px; background: #FFFFFF; transition: all 0.2s ease; }
  .nest-box.depth-1 { background: #FAF9F6; border-color: #C9C4BA; }
  .nest-box.depth-2 { background: #F5F2EB; border-color: #B8B0A4; }
  .nest-box.depth-3 { background: #EFECE3; border-color: #A69D8E; }
  .nest-box.depth-4 { background: #E9E4D8; border-color: #948A7A; }
  .nest-box.active-room { border-color: #B45635; box-shadow: 0 0 0 1.5px rgba(180, 86, 53, 0.25); }

  .nest-header { display: flex; justify-content: space-between; align-items: center; font: 12px ui-monospace, monospace; color: #6B6963; margin-bottom: 10px; }
  .nest-box.active-room > .nest-header { color: #B45635; font-weight: 600; }

  .nest-row { display: flex; align-items: stretch; gap: 12px; }
  .left-behind { display: flex; flex-direction: column; align-items: center; justify-content: center; min-width: 56px; padding: 8px 10px; border-radius: 5px; background: rgba(255, 255, 255, 0.75); border: 1px dashed #C9C4BA; }
  
  .chip { display: inline-flex; align-items: center; justify-content: center; min-width: 38px; height: 36px; padding: 0 10px; border-radius: 5px; font: 14px ui-monospace, monospace; font-weight: 700; }
  .chip-zero { background: #1E1E1E; color: #FFFFFF; }
  .chip-power { background: #B45635; color: #FFFFFF; }
  .chip-outside { background: #FBF0D9; border: 1px solid #E6B566; color: #7A5410; }
  .chip-dots { background: transparent; color: #6B6963; font-weight: 600; padding: 0 4px; }

  .inner-list { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; padding: 6px 2px; }
</style>

<div class="card">
  <div class="top-bar">
    <div class="status">
      Current focus: <strong id="focusLabel">All powers of 2</strong>
    </div>
    <div class="buttons">
      <button id="outBtn" class="secondary" disabled>Step out</button>
      <button id="inBtn">Enter subroom</button>
      <button id="resetBtn" class="secondary" disabled>Reset</button>
    </div>
  </div>

  <div class="stage" id="stage"></div>
</div>

<script>
  const stage = document.querySelector("#stage");
  const focusLabel = document.querySelector("#focusLabel");
  const inBtn = document.querySelector("#inBtn");
  const outBtn = document.querySelector("#outBtn");
  const resetBtn = document.querySelector("#resetBtn");

  // Level 0 = outer universe (contains 1 and the first room)
  // Level 1 = Room (contains 0 and powers > 1: 2, 4, 8, 16, 32...)
  // Level 2 = Subroom (contains 0 and powers > 2: 4, 8, 16, 32...)
  // Level 3 = Sub-subroom (contains 0 and powers > 4: 8, 16, 32...)
  // Level 4 = Sub-sub-subroom (contains 0 and powers > 8: 16, 32...)
  let activeLevel = 1;
  const MAX_LEVEL = 4;

  const ROOM_NAMES = [
    "All numbers",
    "Room (powers > 1)",
    "Subroom (powers > 2)",
    "Sub-subroom (powers > 4)",
    "Sub-sub-subroom (powers > 8)"
  ];

  function createChip(text, cls) {
    const el = document.createElement("span");
    el.className = `chip ${cls}`;
    el.textContent = text;
    return el;
  }

  function buildNested(level) {
    const box = document.createElement("div");
    box.className = `nest-box depth-${level}`;
    if (level === activeLevel) {
      box.classList.add("active-room");
    }

    const header = document.createElement("div");
    header.className = "nest-header";
    const cutoff = level === 0 ? 0 : Math.pow(2, level - 1);
    header.innerHTML = level === 0
      ? "<span>All numbers</span><span></span>"
      : `<span>${ROOM_NAMES[level]}</span><span>divisible by ${Math.pow(2, level)}</span>`;
    box.appendChild(header);

    const row = document.createElement("div");
    row.className = "nest-row";

    // Left side: the power of 2 that is in this room, but NOT in the next subroom
    const left = document.createElement("div");
    left.className = "left-behind";
    const leftVal = Math.pow(2, level);
    left.appendChild(createChip(leftVal, level < activeLevel ? "chip-outside" : "chip-power"));
    row.appendChild(left);

    // Right side: either recurse into the next subroom, or show 0 + remaining powers
    if (level < activeLevel) {
      row.appendChild(buildNested(level + 1));
    } else {
      const inner = document.createElement("div");
      inner.className = "inner-list";
      inner.appendChild(createChip("0", "chip-zero"));

      // Show next 4 powers of 2 sharing this room with 0
      for (let k = level + 1; k <= level + 4; k++) {
        inner.appendChild(createChip(Math.pow(2, k), "chip-power"));
      }
      inner.appendChild(createChip("...", "chip-dots"));
      row.appendChild(inner);
    }

    box.appendChild(row);
    return box;
  }

  function render() {
    focusLabel.textContent = ROOM_NAMES[activeLevel];
    stage.innerHTML = "";
    stage.appendChild(buildNested(0));

    outBtn.disabled = activeLevel === 0;
    resetBtn.disabled = activeLevel === 1;
    inBtn.disabled = activeLevel >= MAX_LEVEL;
  }

  inBtn.addEventListener("click", () => {
    if (activeLevel < MAX_LEVEL) {
      activeLevel++;
      render();
    }
  });

  outBtn.addEventListener("click", () => {
    if (activeLevel > 0) {
      activeLevel--;
      render();
    }
  });

  resetBtn.addEventListener("click", () => {
    activeLevel = 1;
    render();
  });

  render();
</script>
```

You can think of zero as being in the same 'room' as all the powers of two greater than one. Then as being in the same subroom as all powers of two greater than two, and being in the same sub-subroom as powers of two greater than four, and so on, with infinitely many smaller and smaller rooms.

If you think of every number lying in a hierarchy of rooms, not just zero, shift invariance will tell us where all the numbers must fall. 

For example, one should be as far away from three as two is from zero. Likewise, the distance between zero and four, should be the same as that between one and five, two and six, and three and seven.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }

  .top-bar { display: flex; justify-content: flex-end; margin-bottom: 14px; }
  button.play-btn { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: #FFFFFF; padding: 7px 16px; font: 14px system-ui, sans-serif; font-weight: 600; cursor: pointer; transition: background 0.15s ease; min-width: 82px; }
  button.play-btn:hover { background: #9A4629; }

  .stage { background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; padding: 14px; }
  .grid-rooms { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  @media (max-width: 520px) { .grid-rooms { grid-template-columns: 1fr; } }

  .room { border: 1.5px solid #C9C4BA; border-radius: 6px; padding: 12px; background: #FAF9F6; }
  .subroom-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .subroom { border: 1.5px solid #B8B0A4; border-radius: 5px; padding: 10px 8px; background: #F2EFE8; transition: all 0.25s ease; }
  .subroom.shared-sub { border-color: #B45635; background: #FBF0D9; box-shadow: 0 0 0 1px #B45635; }

  .chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; }
  .chip { display: inline-flex; align-items: center; justify-content: center; width: 34px; height: 34px; border-radius: 5px; border: 1px solid #D9D6CE; background: #FFFFFF; font: 13.5px ui-monospace, monospace; font-weight: 600; color: #4A4843; transition: all 0.25s ease; }
  .chip.active-a { background: #1E1E1E; border-color: #1E1E1E; color: #FFFFFF; transform: scale(1.08); }
  .chip.active-b { background: #B45635; border-color: #B45635; color: #FFFFFF; transform: scale(1.08); }
</style>

<div class="card">
  <div class="top-bar">
    <button class="play-btn" id="playBtn">Play</button>
  </div>
  <div class="stage" id="stage"></div>
</div>

<script>
  const stage = document.querySelector("#stage");
  const playBtn = document.querySelector("#playBtn");

  const NUMBERS = Array.from({ length: 12 }, (_, i) => i);
  const GAP = 4;
  let shift = 0;
  let timer = null;

  function render() {
    const a = shift;
    const b = shift + GAP;

    stage.innerHTML = "";
    const grid = document.createElement("div");
    grid.className = "grid-rooms";

    [0, 1].forEach(rem2 => {
      const room = document.createElement("div");
      room.className = "room";

      const subPair = document.createElement("div");
      subPair.className = "subroom-pair";

      [rem2, rem2 + 2].forEach(rem4 => {
        const sub = document.createElement("div");
        sub.className = "subroom";

        if ((a % 4) === rem4 && (b % 4) === rem4) {
          sub.classList.add("shared-sub");
        }

        const chips = document.createElement("div");
        chips.className = "chips";

        NUMBERS.filter(n => n % 4 === rem4).forEach(n => {
          const chip = document.createElement("div");
          chip.className = "chip";
          if (n === a) chip.classList.add("active-a");
          if (n === b) chip.classList.add("active-b");
          chip.textContent = n;
          chips.appendChild(chip);
        });

        sub.appendChild(chips);
        subPair.appendChild(sub);
      });

      room.appendChild(subPair);
      grid.appendChild(room);
    });

    stage.appendChild(grid);
  }

  playBtn.addEventListener("click", () => {
    if (timer) {
      clearInterval(timer);
      timer = null;
      playBtn.textContent = "Play";
    } else {
      playBtn.textContent = "Pause";
      timer = setInterval(() => {
        shift = (shift + 1) % 8;
        render();
      }, 1100);
    }
  });

  render();
</script>
```

If you continue like this, you'll see which rooms, subrooms, sub-subrooms, and so on, successive numbers must fall in to.

You can also deduce where negative numbers must fall.

For example, negative one has to be in the same room as one, in the same subroom as three, in the same sub-subroom as seven, and so on, always with smaller and smaller rooms with numbers one less than a power of two, because zero is in smaller and smaller rooms with the powers of two.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }

  .top-bar { display: flex; justify-content: flex-end; gap: 8px; margin-bottom: 14px; }
  button { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: #FFFFFF; padding: 7px 14px; font: 14px system-ui, sans-serif; font-weight: 500; cursor: pointer; transition: background 0.15s ease; }
  button:hover:not(:disabled) { background: #9A4629; }
  button:disabled { opacity: 0.4; cursor: default; }
  button.secondary { background: #FAF9F6; color: #1E1E1E; border-color: #D9D6CE; }
  button.secondary:hover:not(:disabled) { background: #F1EFE9; }

  .stage { background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; padding: 16px; overflow-x: auto; }

  .nest-box { border: 1.5px solid #D9D6CE; border-radius: 7px; padding: 12px 14px; background: #FFFFFF; transition: all 0.2s ease; }
  .nest-box.depth-1 { background: #FAF9F6; border-color: #C9C4BA; }
  .nest-box.depth-2 { background: #F5F2EB; border-color: #B8B0A4; }
  .nest-box.depth-3 { background: #EFECE3; border-color: #A69D8E; }
  .nest-box.depth-4 { background: #E9E4D8; border-color: #948A7A; }
  .nest-box.active-room { border-color: #B45635; box-shadow: 0 0 0 1.5px rgba(180, 86, 53, 0.25); }

  .nest-row { display: flex; align-items: stretch; gap: 12px; }
  .left-behind { display: flex; align-items: center; justify-content: center; min-width: 54px; padding: 8px 10px; border-radius: 5px; background: rgba(255, 255, 255, 0.75); border: 1px dashed #C9C4BA; }

  .chip { display: inline-flex; align-items: center; justify-content: center; min-width: 38px; height: 36px; padding: 0 10px; border-radius: 5px; font: 14px ui-monospace, monospace; font-weight: 700; }
  .chip-neg { background: #1E1E1E; color: #FFFFFF; }
  .chip-inside { background: #B45635; color: #FFFFFF; }
  .chip-outside { background: #FBF0D9; border: 1px solid #E6B566; color: #7A5410; }
  .chip-dots { background: transparent; color: #6B6963; font-weight: 600; padding: 0 4px; }

  .inner-list { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; padding: 6px 2px; }
</style>

<div class="card">
  <div class="top-bar">
    <button id="outBtn" class="secondary" disabled>Step out</button>
    <button id="inBtn">Enter subroom</button>
  </div>

  <div class="stage" id="stage"></div>
</div>

<script>
  const stage = document.querySelector("#stage");
  const inBtn = document.querySelector("#inBtn");
  const outBtn = document.querySelector("#outBtn");

  // Level 1 = Room (contains -1 and 1, 3, 7, 15, 31...)
  // Level 2 = Subroom (contains -1 and 3, 7, 15, 31...; leaves 1 outside)
  // Level 3 = Sub-subroom (contains -1 and 7, 15, 31...; leaves 3 outside)
  // Level 4 = Sub-sub-subroom (contains -1 and 15, 31...; leaves 7 outside)
  let activeLevel = 1;
  const MAX_LEVEL = 4;

  function createChip(text, cls) {
    const el = document.createElement("span");
    el.className = `chip ${cls}`;
    el.textContent = text;
    return el;
  }

  function buildNested(level) {
    const box = document.createElement("div");
    box.className = `nest-box depth-${level}`;
    if (level === activeLevel) {
      box.classList.add("active-room");
    }

    const row = document.createElement("div");
    row.className = "nest-row";

    // Left side: 2^level - 1 (0 at level 0, 1 at level 1, 3 at level 2, 7 at level 3...)
    const left = document.createElement("div");
    left.className = "left-behind";
    const leftVal = Math.pow(2, level) - 1;
    left.appendChild(createChip(leftVal, level < activeLevel ? "chip-outside" : "chip-inside"));
    row.appendChild(left);

    // Right side: either recurse deeper, or show -1 + remaining (2^k - 1) terms
    if (level < activeLevel) {
      row.appendChild(buildNested(level + 1));
    } else {
      const inner = document.createElement("div");
      inner.className = "inner-list";
      inner.appendChild(createChip("-1", "chip-neg"));

      for (let k = level + 1; k <= level + 4; k++) {
        inner.appendChild(createChip(Math.pow(2, k) - 1, "chip-inside"));
      }
      inner.appendChild(createChip("...", "chip-dots"));
      row.appendChild(inner);
    }

    box.appendChild(row);
    return box;
  }

  function render() {
    stage.innerHTML = "";
    stage.appendChild(buildNested(0));

    outBtn.disabled = activeLevel === 0;
    inBtn.disabled = activeLevel >= MAX_LEVEL;
  }

  inBtn.addEventListener("click", () => {
    if (activeLevel < MAX_LEVEL) {
      activeLevel++;
      render();
    }
  });

  outBtn.addEventListener("click", () => {
    if (activeLevel > 0) {
      activeLevel--;
      render();
    }
  });

  render();
</script>
```

So, how do you turn this general idea of closeness based on relative rooms and subrooms into an actual distance function?

If you have the idea that the only thing which should matter in determining the distance between two objects is the size of the smallest room they share, you might come up with the following:

1) Any numbers lying in different large rooms are a distance one away from each other.
2) Those in the same large room, but not in the same subroom are a distance one half away from each other.
3) Those that are in the same subroom, but not in the same sub-subroom, are a distance one quarter away from each other.
4) And you continue like this, using the reciprocals of larger and larger powers of two to indicate closeness.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }

  .display-box { text-align: center; padding: 14px 16px; background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; margin-bottom: 16px; font: 19px ui-monospace, monospace; color: #1E1E1E; }
  .display-box strong { color: #B45635; font-size: 24px; }

  .sliders { display: flex; flex-direction: column; gap: 12px; margin-bottom: 16px; }
  .slider-row { display: flex; align-items: center; gap: 14px; }
  .slider-label { width: 72px; font: 14px ui-monospace, monospace; font-weight: 600; color: #4A4843; }
  .slider-label span { color: #1E1E1E; }
  input[type="range"] { flex: 1; accent-color: #B45635; cursor: pointer; }
  input[type="range"].dark { accent-color: #1E1E1E; }

  .rooms-stack { display: flex; flex-direction: column; gap: 8px; background: #FDFCFB; border: 1px solid #D9D6CE; border-radius: 6px; padding: 14px; }
  .room-tier { display: flex; align-items: center; justify-content: space-between; padding: 10px 14px; border-radius: 5px; border: 1.5px solid #D9D6CE; background: #FFFFFF; font: 13.5px ui-monospace, monospace; color: #6B6963; transition: all 0.2s ease; }
  .room-tier.shared { background: #FAF9F6; border-color: #B8B0A4; color: #1E1E1E; }
  .room-tier.smallest-shared { background: #FBF0D9; border-color: #B45635; color: #1E1E1E; font-weight: 600; box-shadow: 0 0 0 1px #B45635; }

  .tier-left { display: flex; align-items: center; gap: 10px; }
  .dot-ind { width: 10px; height: 10px; border-radius: 50%; background: #D9D6CE; }
  .room-tier.shared .dot-ind { background: #8E8A80; }
  .room-tier.smallest-shared .dot-ind { background: #B45635; }

  .tier-dist { font-weight: 700; padding: 2px 8px; border-radius: 4px; background: #F1EFE9; color: #6B6963; }
  .room-tier.smallest-shared .tier-dist { background: #B45635; color: #FFFFFF; }
</style>

<div class="card">
  <div class="display-box">
    dist(<span id="dispA">-1</span>, <span id="dispB">7</span>) = <strong id="dispOut">1/8</strong>
  </div>

  <div class="sliders">
    <div class="slider-row">
      <div class="slider-label">a = <span id="valA">-1</span></div>
      <input id="sliderA" class="dark" type="range" min="-8" max="31" value="-1">
    </div>
    <div class="slider-row">
      <div class="slider-label">b = <span id="valB">7</span></div>
      <input id="sliderB" type="range" min="-8" max="31" value="7">
    </div>
  </div>

  <div class="rooms-stack" id="roomsStack"></div>
</div>

<script>
  const dispA = document.querySelector("#dispA");
  const dispB = document.querySelector("#dispB");
  const dispOut = document.querySelector("#dispOut");
  const valA = document.querySelector("#valA");
  const valB = document.querySelector("#valB");
  const sliderA = document.querySelector("#sliderA");
  const sliderB = document.querySelector("#sliderB");
  const roomsStack = document.querySelector("#roomsStack");

  const TIERS = [
    { level: 0, mod: 1,  name: "All numbers",    distIfBroken: "1" },
    { level: 1, mod: 2,  name: "Room",           distIfBroken: "1/2" },
    { level: 2, mod: 4,  name: "Subroom",        distIfBroken: "1/4" },
    { level: 3, mod: 8,  name: "Sub-subroom",    distIfBroken: "1/8" },
    { level: 4, mod: 16, name: "Sub-sub-subroom",distIfBroken: "1/16" }
  ];

  function render() {
    const a = Number(sliderA.value);
    const b = Number(sliderB.value);
    const diff = Math.abs(a - b);

    valA.textContent = a;
    valB.textContent = b;
    dispA.textContent = a;
    dispB.textContent = b;

    // Find highest power of 2 dividing |a - b|
    let k = 0;
    if (diff === 0) {
      k = 99;
    } else {
      let temp = diff;
      while (temp % 2 === 0) {
        k++;
        temp /= 2;
      }
    }

    dispOut.textContent = diff === 0 ? "0" : (k === 0 ? "1" : `1/${Math.pow(2, k)}`);

    roomsStack.innerHTML = "";

    TIERS.forEach((tier, idx) => {
      const inSame = diff % tier.mod === 0;
      const inNext = idx < TIERS.length - 1 ? (diff % TIERS[idx + 1].mod === 0) : false;
      const isSmallest = inSame && !inNext && diff !== 0;

      const row = document.createElement("div");
      row.className = "room-tier";
      if (inSame) row.classList.add("shared");
      if (isSmallest || (diff === 0 && idx === TIERS.length - 1)) {
        row.classList.add("smallest-shared");
      }

      // Indentation to visually show nested rooms
      row.style.marginLeft = `${idx * 14}px`;

      const left = document.createElement("div");
      left.className = "tier-left";

      const dot = document.createElement("span");
      dot.className = "dot-ind";

      const label = document.createElement("span");
      label.textContent = tier.name;

      left.appendChild(dot);
      left.appendChild(label);

      const right = document.createElement("span");
      right.className = "tier-dist";
      right.textContent = diff === 0 && idx === TIERS.length - 1 ? "0" : tier.distIfBroken;

      row.appendChild(left);
      row.appendChild(right);
      roomsStack.appendChild(row);
    });
  }

  sliderA.addEventListener("input", render);
  sliderB.addEventListener("input", render);

  render();
</script>
```

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }

  .progress-bar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; font: 13px ui-monospace, monospace; color: #6B6963; }
  .dots { display: flex; gap: 6px; }
  .dot { width: 10px; height: 10px; border-radius: 50%; background: #E5E2DC; transition: background 0.2s ease; }
  .dot.active { background: #B45635; }
  .dot.done { background: #1E1E1E; }

  .question-text { font-size: 16.5px; font-weight: 600; color: #1E1E1E; margin-bottom: 16px; line-height: 1.45; }
  .math-inline { font-family: ui-monospace, monospace; background: #FAF9F6; border: 1px solid #EAE7E0; padding: 1px 6px; border-radius: 4px; font-size: 0.92em; }

  .options { display: flex; flex-direction: column; gap: 9px; margin-bottom: 16px; }
  .option-btn { text-align: left; width: 100%; border: 1.5px solid #D9D6CE; border-radius: 6px; background: #FDFCFB; color: #1E1E1E; padding: 11px 14px; font: 14.5px system-ui, sans-serif; cursor: pointer; transition: all 0.15s ease; display: flex; align-items: center; gap: 10px; }
  .option-btn:hover:not(:disabled) { border-color: #B45635; background: #FAF9F6; }
  .option-btn:disabled { cursor: default; }

  .opt-key { display: inline-flex; align-items: center; justify-content: center; width: 24px; height: 24px; border-radius: 4px; background: #EFECE3; font: 12.5px ui-monospace, monospace; font-weight: 700; color: #4A4843; flex-shrink: 0; }

  .option-btn.correct { border-color: #2E6F40; background: #EFF7F1; color: #1E1E1E; }
  .option-btn.correct .opt-key { background: #2E6F40; color: #FFFFFF; }

  .option-btn.wrong { border-color: #B45635; background: #FDF0EC; color: #1E1E1E; }
  .option-btn.wrong .opt-key { background: #B45635; color: #FFFFFF; }

  .feedback { display: none; padding: 12px 14px; border-radius: 6px; background: #FAF9F6; border: 1px solid #E5E2DC; font-size: 14px; color: #3A3834; margin-bottom: 16px; line-height: 1.5; }
  .feedback.visible { display: block; }
  .feedback strong.status-ok { color: #2E6F40; }
  .feedback strong.status-no { color: #B45635; }

  .footer-bar { display: flex; justify-content: flex-end; gap: 8px; }
  button.nav-btn { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: #FFFFFF; padding: 8px 16px; font: 14px system-ui, sans-serif; font-weight: 600; cursor: pointer; transition: background 0.15s ease; }
  button.nav-btn:hover:not(:disabled) { background: #9A4629; }
  button.nav-btn:disabled { opacity: 0.4; cursor: default; }
  button.secondary { background: #FAF9F6; color: #1E1E1E; border-color: #D9D6CE; }
  button.secondary:hover { background: #F1EFE9; }
</style>

<div class="card">
  <div class="progress-bar">
    <span id="stepText">Question 1 of 3</span>
    <div class="dots" id="dots"></div>
  </div>

  <div class="question-text" id="questionText"></div>
  <div class="options" id="optionsBox"></div>
  <div class="feedback" id="feedbackBox"></div>

  <div class="footer-bar">
    <button class="nav-btn secondary" id="restartBtn" style="display:none;">Try again</button>
    <button class="nav-btn" id="nextBtn" disabled>Next question</button>
  </div>
</div>

<script>
  const QUESTIONS = [
    {
      q: "Using arithmetic, which room must <span class='math-inline'>1/3</span> fall into?",
      options: [
        "The same large room as odd numbers (1, 3, &minus;1...)",
        "The same large room as even numbers (0, 2, 4...)",
        "Outside all integer rooms, since it is a fraction"
      ],
      correct: 0,
      explanation: "Because <span class='math-inline'>1/3 + 1/3 + 1/3 = 1</span>, and adding three even numbers could only ever give an even number, <span class='math-inline'>1/3</span> must live in the odd room! Even better: <span class='math-inline'>1/3 &minus; (&minus;1) = 4/3</span> (divisible by 4), so <span class='math-inline'>1/3</span> sits in the exact same subroom as <span class='math-inline'>&minus;1</span> and <span class='math-inline'>3</span>."
    },
    {
      q: "What about <span class='math-inline'>1/2</span>? If multiplying by 2 moves numbers into a <em>smaller</em> room, where does <span class='math-inline'>1/2</span> live?",
      options: [
        "In the smallest subroom right next to 0",
        "In a larger outer room surrounding all the integers",
        "In the exact same subroom as 1 and 3"
      ],
      correct: 1,
      explanation: "Multiplying any number by <span class='math-inline'>2</span> steps it one level <em>deeper</em> into a smaller room. Since <span class='math-inline'>2 &times; (1/2) = 1</span> (which is in the outermost integer room), <span class='math-inline'>1/2</span> must sit one tier <em>outside</em> all integers, at a distance of <span class='math-inline'>2</span> from <span class='math-inline'>0</span>!"
    },
    {
      q: "Suppose <span class='math-inline'>a</span> and <span class='math-inline'>b</span> share a Subroom (<span class='math-inline'>dist = 1/4</span>), and <span class='math-inline'>b</span> and <span class='math-inline'>c</span> share a Sub-subroom (<span class='math-inline'>dist = 1/8</span>). What is <span class='math-inline'>dist(a, c)</span>?",
      options: [
        "At most 1/4 + 1/8 = 3/8",
        "Exactly 1/4 (the larger of the two distances)",
        "Exactly 1/8 (the smaller of the two distances)"
      ],
      correct: 1,
      explanation: "Rooms are strictly nested, which means that every Sub-subroom sits completely inside a Subroom. Because <span class='math-inline'>b</span> and <span class='math-inline'>c</span> share a Sub-subroom, they automatically share the Subroom containing <span class='math-inline'>a</span> meaning <span class='math-inline'>dist(a, c) &le; max(dist(a, b), dist(b, c))</span>, an even stronger version of the triangle inequality!"
    }
  ];

  const stepText = document.querySelector("#stepText");
  const dotsBox = document.querySelector("#dots");
  const questionText = document.querySelector("#questionText");
  const optionsBox = document.querySelector("#optionsBox");
  const feedbackBox = document.querySelector("#feedbackBox");
  const nextBtn = document.querySelector("#nextBtn");
  const restartBtn = document.querySelector("#restartBtn");

  let currentIdx = 0;
  let answered = false;

  function renderDots() {
    dotsBox.innerHTML = "";
    QUESTIONS.forEach((_, idx) => {
      const dot = document.createElement("span");
      dot.className = "dot";
      if (idx < currentIdx) dot.classList.add("done");
      if (idx === currentIdx) dot.classList.add("active");
      dotsBox.appendChild(dot);
    });
  }

  function renderQuestion() {
    answered = false;
    const item = QUESTIONS[currentIdx];

    stepText.textContent = `Question ${currentIdx + 1} of ${QUESTIONS.length}`;
    renderDots();

    questionText.innerHTML = item.q;
    feedbackBox.classList.remove("visible");
    feedbackBox.innerHTML = "";
    nextBtn.disabled = true;
    nextBtn.style.display = "inline-block";
    nextBtn.textContent = currentIdx === QUESTIONS.length - 1 ? "Finish" : "Next question";
    restartBtn.style.display = "none";

    optionsBox.innerHTML = "";
    const letters = ["A", "B", "C"];

    item.options.forEach((optText, idx) => {
      const btn = document.createElement("button");
      btn.className = "option-btn";
      btn.innerHTML = `<span class="opt-key">${letters[idx]}</span><span>${optText}</span>`;

      btn.addEventListener("click", () => {
        if (answered) return;
        answered = true;

        const allBtns = optionsBox.querySelectorAll(".option-btn");
        allBtns.forEach(b => b.disabled = true);

        const isRight = idx === item.correct;
        if (isRight) {
          btn.classList.add("correct");
        } else {
          btn.classList.add("wrong");
          allBtns[item.correct].classList.add("correct");
        }

        const prefix = isRight
          ? "<strong class='status-ok'>Correct!</strong> "
          : "<strong class='status-no'>Not quite &mdash;</strong> ";

        feedbackBox.innerHTML = prefix + item.explanation;
        feedbackBox.classList.add("visible");
        nextBtn.disabled = false;
      });

      optionsBox.appendChild(btn);
    });
  }

  nextBtn.addEventListener("click", () => {
    if (currentIdx < QUESTIONS.length - 1) {
      currentIdx++;
      renderQuestion();
    } else {
      stepText.textContent = "Completed";
      dotsBox.querySelectorAll(".dot").forEach(d => {
        d.classList.remove("active");
        d.classList.add("done");
      });
      questionText.textContent = "You've uncovered the core structure of the 2-adic numbers!";
      optionsBox.innerHTML = "";
      feedbackBox.innerHTML = "Because rooms are strictly nested, any two rooms either don't overlap at all or one sits completely inside the other, which guarantees the triangle inequality always holds, and lets fractions like <span class='math-inline'>1/3</span> live right alongside the integers.";
      feedbackBox.classList.add("visible");
      nextBtn.style.display = "none";
      restartBtn.style.display = "inline-block";
    }
  });

  restartBtn.addEventListener("click", () => {
    currentIdx = 0;
    renderQuestion();
  });

  renderQuestion();
</script>
```


This notion of distance is a perfectly legitimate one, called the 2-adic metric, and it falls into a general family of distance functions, called the p-adic metrics, where p stands for any prime number.

These metrics give rise to a new type of number, neither real nor complex, and have become a central idea in modern number theory.

Using the 2-adic metric, the fact that the sum of all powers of two equals negative one actually makes sense, because the numbers one, three, seven, etc genuinely approach negative one.

\[
1 + 2 + 4 + 8 + \cdots + 2^{n} + \cdots = -1
\]

This story doesn't accurately portray the historical trajectory of discoveries, but hopefully you can appreciate it is a good illustration of a recurring pattern in the discovery of math.

First, nature hands you something ill defined or even nonsensical, then you define new concepts that make this discovery make sense. 

And these new concepts tend to yield incredibly useful maths, which in turn broadens your mind about traditional useful notions.

## Is maths invention or discovery?

To answer the age-old question, is maths invention or discovery, hopefully you now see that the discovery of non-rigorous truths is what leads us to the construction of rigorous terms that are useful, opening the door for more fuzzy discoveries, continuing the cycle.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }

  .cycle-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 16px; }
  @media (max-width: 540px) { .cycle-grid { grid-template-columns: 1fr; } }

  .node { border: 1.5px solid #D9D6CE; border-radius: 6px; padding: 12px 14px; background: #FDFCFB; cursor: pointer; transition: all 0.2s ease; text-align: left; }
  .node:hover { border-color: #B45635; background: #FAF9F6; }
  .node.active { border-color: #B45635; background: #FBF0D9; box-shadow: 0 0 0 1px #B45635; }

  .node-tag { display: inline-block; font: 11px ui-monospace, monospace; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; padding: 2px 7px; border-radius: 4px; margin-bottom: 6px; }
  .tag-disc { background: #1E1E1E; color: #FFFFFF; }
  .tag-inv { background: #B45635; color: #FFFFFF; }

  .node-title { font-size: 14.5px; font-weight: 700; color: #1E1E1E; margin-bottom: 2px; }
  .node-sub { font: 12.5px ui-monospace, monospace; color: #6B6963; }

  .detail-box { padding: 14px 16px; border-radius: 6px; background: #FAF9F6; border: 1px solid #EAE7E0; font-size: 14px; color: #3A3834; margin-bottom: 16px; line-height: 1.55; min-height: 82px; }
  .detail-box strong { color: #1E1E1E; }

  .bottom-row { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; }
  .vote-group { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
  .vote-label { font: 13px ui-monospace, monospace; color: #6B6963; margin-right: 4px; }
  .vote-btn { border: 1px solid #D9D6CE; border-radius: 5px; background: #FAF9F6; color: #1E1E1E; padding: 6px 12px; font: 13px system-ui, sans-serif; font-weight: 600; cursor: pointer; transition: all 0.15s ease; }
  .vote-btn:hover { border-color: #B45635; }
  .vote-btn.voted { background: #1E1E1E; border-color: #1E1E1E; color: #FFFFFF; }

  button.step-btn { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: #FFFFFF; padding: 7px 15px; font: 13.5px system-ui, sans-serif; font-weight: 600; cursor: pointer; transition: background 0.15s ease; }
  button.step-btn:hover { background: #9A4629; }
</style>

<div class="card">
  <div class="cycle-grid" id="cycleGrid"></div>
  <div class="detail-box" id="detailBox"></div>

  <div class="bottom-row">
    <div class="vote-group" id="voteGroup">
      <span class="vote-label">Your verdict:</span>
      <button class="vote-btn" data-v="discovery">Discovery</button>
      <button class="vote-btn" data-v="invention">Invention</button>
      <button class="vote-btn" data-v="both">Both</button>
    </div>
    <button class="step-btn" id="nextStepBtn">Next in cycle &rarr;</button>
  </div>
</div>

<script>
  const STAGES = [
    {
      type: "Discovery",
      tagClass: "tag-disc",
      title: "1. A Fuzzy Pattern",
      sub: "1 + 2 + 4 + 8 + ... = -1",
      desc: "<strong>Nature hands you a clue.</strong> Algebraic tricks and partial sums hint that adding powers of two somehow points toward &minus;1, even though it makes no sense on the usual number line."
    },
    {
      type: "Invention",
      tagClass: "tag-inv",
      title: "2. A Rigorous Definition",
      sub: "Rooms, subrooms & the 2-adic metric",
      desc: "<strong>Humans build the framework.</strong> To make that pattern solid, mathematicians invent a new rule for distance based on shared divisibility by powers of 2."
    },
    {
      type: "Discovery",
      tagClass: "tag-disc",
      title: "3. Unexpected Worlds",
      sub: "p-adic numbers & modern number theory",
      desc: "<strong>The invention reveals hidden truths.</strong> Once the p-adic metrics exist, whole new number systems emerge, solving deep equations that real numbers alone could never crack."
    },
    {
      type: "Invention",
      tagClass: "tag-inv",
      title: "4. Broadening the Rules",
      sub: "Metric spaces & abstract algebra",
      desc: "<strong>The cycle continues.</strong> Seeing that distance does not have to mean a ruler inspires general metric spaces, opening the door to even wilder discoveries."
    }
  ];

  const VERDICT_NOTES = {
    discovery: "<strong>Team Discovery:</strong> Like explorers mapping a coastline, mathematicians uncover relationships that were already waiting to be found.",
    invention: "<strong>Team Invention:</strong> Like architects designing a bridge, mathematicians craft definitions and axioms to give ideas structure.",
    both: "<strong>Both:</strong> Fuzzy patterns are discovered first, and rigorous definitions are invented to capture them, fueling the next discovery."
  };

  const cycleGrid = document.querySelector("#cycleGrid");
  const detailBox = document.querySelector("#detailBox");
  const nextStepBtn = document.querySelector("#nextStepBtn");
  const voteBtns = document.querySelectorAll(".vote-btn");

  let activeIdx = 0;
  let votedKey = null;

  function render() {
    cycleGrid.innerHTML = "";
    STAGES.forEach((st, idx) => {
      const card = document.createElement("button");
      card.className = "node" + (idx === activeIdx ? " active" : "");
      card.innerHTML = `
        <span class="node-tag ${st.tagClass}">${st.type}</span>
        <div class="node-title">${st.title}</div>
        <div class="node-sub">${st.sub}</div>
      `;
      card.addEventListener("click", () => {
        activeIdx = idx;
        votedKey = null;
        voteBtns.forEach(b => b.classList.remove("voted"));
        render();
      });
      cycleGrid.appendChild(card);
    });

    if (votedKey) {
      detailBox.innerHTML = VERDICT_NOTES[votedKey];
    } else {
      detailBox.innerHTML = STAGES[activeIdx].desc;
    }
  }

  nextStepBtn.addEventListener("click", () => {
    activeIdx = (activeIdx + 1) % STAGES.length;
    votedKey = null;
    voteBtns.forEach(b => b.classList.remove("voted"));
    render();
  });

  voteBtns.forEach(btn => {
    btn.addEventListener("click", () => {
      voteBtns.forEach(b => b.classList.remove("voted"));
      btn.classList.add("voted");
      votedKey = btn.dataset.v;
      render();
    });
  });

  render();
</script>
```


