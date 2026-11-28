# File-Driven Website

A minimal Streamlit portfolio inspired by academic web essays. Content lives in `posts/`; the app discovers it automatically.

## Structure

```text
Website/
├── main.py
├── requirements.txt
└── posts/
    └── 1_3b1b_blog.md
```

## Write a post

In GitHub, create a new `.md` file inside `posts/`, or copy an existing post.
The first line is the title, the second is the subtitle, and the rest is the
article:

```markdown
A New Idea
A short description

Write normally in Markdown. Inline math: \(a^2 + b^2 = c^2\).

\[
\int_0^1 x^2\,dx = \frac{1}{3}
\]
```

Filenames are used for navigation order. Once the file is committed to GitHub,
the site discovers it on its next run.

## Add an interactive demo

Write a self-contained HTML/CSS/JavaScript demo inside an `html interactive`
fence. The demo runs in an isolated frame, so its styles and JavaScript stay
separate from the article and site. For example:

````markdown
```html interactive
<label>
  Speed: <input id="speed" type="range" min="1" max="10" value="4">
  <output id="value">4</output>
</label>
<script>
  const speed = document.querySelector("#speed");
  const value = document.querySelector("#value");
  speed.addEventListener("input", () => value.value = speed.value);
</script>
```
````

Only add interactive code you trust, as it runs in the reader's browser. The
site runs HTML, CSS, and JavaScript from these blocks; Python code remains
displayed as code and is not executed.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

Edit `SITE_CONFIG` at the top of `main.py` to update the author identity.
