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

<br>

One day, you are pondering the nature of distances between two objects, and you see that no matter how close two objects are, they can always be brought a little bit closer without ever touching.


```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; border: 1px solid #E5E2DC; border-radius: 8px; padding: 20px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.03); }
  .header-row { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 14px; }
  .metrics { font: 14px ui-monospace, monospace; color: #4A4843; }
  .metrics strong { color: #B45635; font-size: 16px; }
  .btn-group { display: flex; gap: 8px; }
  button { border: 1px solid #B45635; border-radius: 5px; background: #B45635; color: white; padding: 8px 14px; font: inherit; cursor: pointer; font-weight: 500; transition: all 0.15s ease; }
  button:hover { background: #9A4629; }
  button.secondary { background: #FAF9F6; color: #1E1E1E; border-color: #D9D6CE; }
  button.secondary:hover { background: #F1EFE9; }
  .viewport { position: relative; height: 130px; border: 1px solid #D9D6CE; border-radius: 6px; background: #FDFCFB; overflow: hidden; margin-bottom: 12px; }
  .ruler-ticks { position: absolute; inset: 0; background-image: linear-gradient(to right, #EAE7E0 1px, transparent 1px); background-size: 40px 100%; }
  .gap-line { position: absolute; top: 50%; height: 2px; background: #E6B566; transform: translateY(-50%); transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1); }
  .gap-label { position: absolute; top: 24px; left: 50%; transform: translateX(-50%); font: 12px ui-monospace, monospace; color: #8E8A80; background: #FDFCFB; padding: 2px 6px; border-radius: 4px; border: 1px solid #EAE7E0; white-space: nowrap; }
  .orb { position: absolute; top: 50%; width: 28px; height: 28px; border-radius: 50%; transform: translate(-50%, -50%); transition: left 0.25s cubic-bezier(0.22, 1, 0.36, 1); display: flex; align-items: center; justify-content: center; font: 12px ui-monospace, monospace; font-weight: bold; color: white; }
  .orb-a { background: #1E1E1E; }
  .orb-b { background: #B45635; }
  .caption { font-size: 13px; color: #6B6963; min-height: 20px; }
</style>

<div class="card">
  <div class="header-row">
    <div class="metrics">
      Distance: <strong id="distVal">1</strong> &nbsp;|&nbsp; Magnifier: <strong id="zoomVal">1×</strong>
    </div>
    <div class="btn-group">
      <button id="closerBtn">Move halfway closer</button>
      <button id="zoomBtn" class="secondary">Magnify 2×</button>
      <button id="resetBtn" class="secondary">Reset</button>
    </div>
  </div>

  <div class="viewport">
    <div class="ruler-ticks" id="ticks"></div>
    <div class="gap-label" id="gapLabel">Gap = 1 unit</div>
    <div class="gap-line" id="gapLine"></div>
    <div class="orb orb-a" id="orbA">A</div>
    <div class="orb orb-b" id="orbB">B</div>
  </div>

  <div class="caption" id="caption">
    Click <strong>Move halfway closer</strong> to halve the gap. Whenever they look like they are about to touch, hit <strong>Magnify 2×</strong>.
  </div>
</div>

<script>
  const distVal = document.querySelector("#distVal");
  const zoomVal = document.querySelector("#zoomVal");
  const gapLabel = document.querySelector("#gapLabel");
  const gapLine = document.querySelector("#gapLine");
  const orbA = document.querySelector("#orbA");
  const orbB = document.querySelector("#orbB");
  const ticks = document.querySelector("#ticks");
  const caption = document.querySelector("#caption");

  let step = 0; // distance = 2^(-step)
  let zoom = 0; // magnification = 2^zoom

  function render() {
    const dist = Math.pow(2, -step);
    const mag = Math.pow(2, zoom);
    
    // Format distance cleanly as fraction or scientific notation
    distVal.textContent = step === 0 ? "1" : (step <= 12 ? `1/${Math.pow(2, step)}` : dist.toExponential(2));
    zoomVal.textContent = mag >= 1024 ? `${mag.toExponential(1)}×` : `${mag}×`;

    // Visual separation in percentage of viewport width (base separation = 60%)
    const visualGapPct = Math.min(82, 60 * Math.pow(2, zoom - step));
    const leftPct = 50 - visualGapPct / 2;
    const rightPct = 50 + visualGapPct / 2;

    orbA.style.left = leftPct + "%";
    orbB.style.left = rightPct + "%";
    gapLine.style.left = leftPct + "%";
    gapLine.style.width = visualGapPct + "%";

    // Adjust background grid density subtly with zoom
    const gridPx = 20 + ((zoom % 3) * 15);
    ticks.style.backgroundSize = `${gridPx}px 100%`;

    if (visualGapPct < 4) {
      gapLabel.textContent = "Too close to see! Click Magnify 2×";
      caption.innerHTML = "They look like they are touching—but only because our zoom is too low. Hit <strong>Magnify 2×</strong> to reveal the space still between them.";
    } else {
      gapLabel.textContent = step === 0 ? "Gap = 1" : `Gap = 1/${Math.pow(2, step)}`;
      if (step > 0) {
        caption.innerHTML = `Step ${step}: Still separated by <strong>1/${Math.pow(2, step)}</strong>. No matter how many times you halve it, the distance never hits zero.`;
      }
    }
  }

  document.querySelector("#closerBtn").addEventListener("click", () => {
    step++;
    // Auto-zoom gently if they get completely stacked so the user sees it never reaches 0
    if (zoom - step < -4) zoom++;
    render();
  });

  document.querySelector("#zoomBtn").addEventListener("click", () => {
    zoom++;
    render();
  });

  document.querySelector("#resetBtn").addEventListener("click", () => {
    step = 0;
    zoom = 0;
    caption.innerHTML = "Click <strong>Move halfway closer</strong> to halve the gap. Whenever they look like they are about to touch, hit <strong>Magnify 2×</strong>.";
    render();
  });

  render();
</script>
```

















Start somewhere comfortable:

\[
\frac12+\frac14+\frac18+\cdots+\frac12^{n}+\cdots=1
\]

The partial sums are
\(1,\frac32,\frac74,\frac{15}{8},\ldots\). They get closer to \(2\), and the
unfilled gap keeps getting smaller. This feels convincing before we have said
exactly what “closer” means.

Now double every term:

\[
S=1+2+4+8+\cdots.
\]

Try the familiar shift-and-subtract move. If $S$ were an ordinary finite
number, then $2S=2+4+8+\cdots$, so subtracting would give
$S-2S=1$ and therefore $S=-1$. A sum of positive numbers equals a negative
number? That is not a discovery yet. It is a warning that a familiar-looking
algebra move has been used outside the rules that justify it.

Try the move yourself, then switch to the alternating series. Watch how easily
the same style of reasoning seems to produce another impossible answer.

```html interactive
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 18px; background: #FAF9F6; color: #1E1E1E; font: 15px/1.5 system-ui, sans-serif; }
  .card { max-width: 720px; margin: auto; }
  .row { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
  select, button { border: 1px solid #D9D6CE; border-radius: 5px; background: white; color: #1E1E1E; padding: 9px 12px; font: inherit; }
  button { cursor: pointer; background: #B45635; border-color: #B45635; color: white; }
  button.secondary { background: white; color: #1E1E1E; border-color: #D9D6CE; }
  .equation { min-height: 48px; margin: 15px 0 8px; padding: 12px; border-left: 3px solid #B45635; background: #F1EFE9; font: 17px/1.55 ui-monospace, monospace; overflow-wrap: anywhere; }
  .terms, .note { color: #6B6963; font-size: 13px; }
  .terms { margin-top: 12px; }
</style>
<div class="card">
  <div class="row">
    <label for="series">Choose a series:</label>
    <select id="series">
      <option value="powers">1 + 2 + 4 + 8 + ...</option>
      <option value="alternating">1 - 1 + 1 - 1 + ...</option>
    </select>
    <button id="step">Reveal next step</button>
    <button id="reset" class="secondary">Start over</button>
  </div>
  <div id="equation" class="equation" aria-live="polite">What happens if you shift the series by one term and subtract?</div>
  <div id="terms" class="terms"></div>
  <p class="note">These are formal manipulations to test your instincts, not yet valid sums.</p>
</div>
<script>
  const series = document.querySelector("#series");
  const equation = document.querySelector("#equation");
  const terms = document.querySelector("#terms");
  const step = document.querySelector("#step");
  const paths = {
    powers: [
      "Let S = 1 + 2 + 4 + 8 + 16 + ...",
      "Shift: 2S = 2 + 4 + 8 + 16 + ...",
      "Subtract term-by-term: S - 2S = 1",
      "So -S = 1, and the formal answer is S = -1."
    ],
    alternating: [
      "Let A = 1 - 1 + 1 - 1 + 1 - ...",
      "Shift: 1 - A = 1 - 1 + 1 - 1 + ...",
      "The right side looks like A, so A = 1 - A",
      "The formal answer is A = 1/2."
    ]
  };
  let index = 0;
  function partials() {
    if (series.value === "powers") return "First partial sums: 1, 3, 7, 15, 31, ...";
    return "First partial sums: 1, 0, 1, 0, 1, ...";
  }
  function reset() {
    index = 0;
    step.textContent = "Reveal next step";
    equation.textContent = "What happens if you shift the series by one term and subtract?";
    terms.textContent = partials();
  }
  series.addEventListener("change", reset);
  document.querySelector("#reset").addEventListener("click", reset);
  step.addEventListener("click", () => {
    const path = paths[series.value];
    if (index < path.length) equation.textContent = path[index++];
    if (index === path.length) step.textContent = "All steps shown";
  });
  reset();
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
