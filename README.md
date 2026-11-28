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

Each post uses this format:

```text
Title
Subtitle

Markdown body, including $inline$ or $$block$$ LaTeX and fenced code.
```

Filenames control navigation order. Keep the first two lines as the title and
subtitle; everything after them is the page body. The special token
`[INSERT_PLOT_SUPERPOSITION]` inserts the interactive Plotly visualization.

## Write and publish in the app

Choose **Write** in the sidebar to create or edit a post. The preview updates as
you type, including Markdown and LaTeX. **Commit & publish** saves the post in
`posts/` and makes it available in the reading list.

The writing workspace is password-protected. Set `BLOG_EDITOR_PASSWORD` in the
environment where Streamlit runs before starting the app:

```bash
export BLOG_EDITOR_PASSWORD='choose-a-private-password'
streamlit run main.py
```

For a hosted deployment, configure this as an environment secret in the hosting
service rather than putting the password in the repository. The editor writes
to the app's filesystem; some hosting services reset filesystem changes when
the app restarts. For durable changes on those services, also save the Markdown
file in the repository.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

Edit `SITE_CONFIG` at the top of `main.py` to update the author identity and social links globally.
