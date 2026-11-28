"""A file-driven Streamlit portfolio for essays, projects, and research notes.

Run locally with: streamlit run main.py
Add Markdown files to posts/ to create pages; interactive HTML demos are
written inline in a post.
The first line is the title, the second line is the subtitle, and the remaining
text is rendered as the article body.
"""

import base64
from dataclasses import dataclass
import html
from pathlib import Path
import re

import streamlit as st


# Edit this block to change the identity of the whole site.
SITE_CONFIG = {
    "AUTHOR_NAME": "Anirudh P",
    "SUBTITLE": "",
}

POSTS_DIR = Path(__file__).parent / "posts"
INTERACTIVE_BLOCK = re.compile(
    r"```html[ \t]+interactive[ \t]*\n(?P<code>.*?)\n```",
    re.IGNORECASE | re.DOTALL,
)


@dataclass(frozen=True)
class Post:
    """The small, predictable content contract used by the site."""

    slug: str
    title: str
    subtitle: str
    body: str
    path: Path


def load_posts() -> list[Post]:
    """Load valid .md/.txt posts, ordered by filename for stable navigation.

    Every post is intentionally plain text: title on line one, subtitle on line
    two, and Markdown content after that. This keeps adding a page as simple as
    creating a file in ``posts/``.
    """
    POSTS_DIR.mkdir(exist_ok=True)
    posts: list[Post] = []

    for path in sorted(POSTS_DIR.glob("*")):
        if not path.is_file() or path.suffix.lower() not in {".md", ".txt"}:
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) < 2 or not lines[0].strip() or not lines[1].strip():
            continue
        posts.append(
            Post(
                slug=path.stem,
                title=lines[0].strip(),
                subtitle=lines[1].strip(),
                body="\n".join(lines[2:]).strip(),
                path=path,
            )
        )
    return posts


def inject_styles() -> None:
    """Keep layout and typography in one place so the visual system is easy to tune."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;700&family=Libre+Baskerville:wght@400;700&display=swap');

        :root { --paper: #FAF9F6; --ink: #1E1E1E; --muted: #6B6963; --line: #D9D6CE; --accent: #B45635; }
        .stApp { background: var(--paper); color: var(--ink); }
        [data-testid="stHeader"] { background: rgba(250, 249, 246, .94); }
        
        /* Keep the spacing tight to fix the top-left alignment gap */
        [data-testid="stSidebar"] { background: #F1EFE9; border-right: 1px solid var(--line); }
        [data-testid="stSidebar"] > div:first-child { padding-top: 1.25rem !important; }
        
        .block-container { max-width: 1180px; padding: 4rem 4rem 6rem; }
        .site-kicker, .post-meta { color: var(--accent); font: 500 .72rem/1.4 'DM Mono', monospace; letter-spacing: .08em; text-transform: uppercase; }
        .site-subtitle { color: var(--muted); font: .88rem/1.55 'Libre Baskerville', serif; max-width: 18rem; }
        [data-testid="stMarkdownContainer"] { color: var(--ink); font-family: 'Libre Baskerville', serif; line-height: 1.85; }
        [data-testid="stMarkdownContainer"] h1, [data-testid="stMarkdownContainer"] h2, [data-testid="stMarkdownContainer"] h3 { font-family: 'DM Sans', sans-serif; line-height: 1.2; }
        [data-testid="stMarkdownContainer"] code, [data-testid="stMarkdownContainer"] pre { font-family: 'DM Mono', monospace; }
        @media (max-width: 700px) { .block-container { padding: 2.5rem 1.25rem 4rem; } .post-title { font-size: 2.5rem; } }
        .post-meta { color: var(--accent); font-size: 0.8rem; font-weight: 500; text-transform: uppercase; letter-spacing: .05em; }
        
        /* Clean default typography settings */
        .site-name { color: var(--ink); font-weight: 700; font-size: 1.25rem; margin: 0 0 1rem 0; }
        .post-title { color: var(--ink); font-weight: 700; font-size: 3rem; margin: .8rem 0 1rem; max-width: 900px; }
        .post-subtitle { color: var(--muted); font-size: 1.15rem; max-width: 720px; }
        .rule { border-top: 1px solid var(--line); margin: 1.5rem 0; }
        
        .footer { border-top: 1px solid var(--line); color: var(--muted); font-size: 0.8rem; margin-top: 5rem; padding-top: 1rem; }

        /* FORCE REMOVE STREAMLIT HOSTING UI */
        /* Hides the top-right toolbar including 'Fork this app', 'Deploy', and 'Manage app' statuses */
        [data-testid="stStatusWidget"], [data-testid="stToolbar"], .stDeployButton { 
            display: none !important; 
            visibility: hidden !important; 
        }
        
        /* Hides the default hamburger Main Menu dropdown */
        #MainMenu { 
            display: none !important; 
            visibility: hidden !important; 
        }
        
        /* Removes the bottom footer 'Made with Streamlit' tag */
        footer { 
            display: none !important; 
            visibility: hidden !important; 
        }
        
        /* Ensures layout adjustment bars don't render background block artifacts */
        header { 
            visibility: hidden !important; 
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_markdown(markdown: str) -> None:
    """Render Markdown after normalizing the common LaTeX delimiters."""
    parts = re.split(r"(```[\s\S]*?```|~~~[\s\S]*?~~~)", markdown)
    for index in range(0, len(parts), 2):
        parts[index] = re.sub(r"\\\[(.*?)\\\]", r"$$\1$$", parts[index], flags=re.DOTALL)
        parts[index] = re.sub(r"\\\((.*?)\\\)", r"$\1$", parts[index], flags=re.DOTALL)
    st.markdown("".join(parts))


def render_body(body: str) -> None:
    """Render Markdown and LaTeX around isolated, runnable HTML demos."""
    cursor = 0
    for match in INTERACTIVE_BLOCK.finditer(body):
        markdown = body[cursor:match.start()]
        if markdown.strip():
            render_markdown(markdown)
        encoded_demo = base64.b64encode(match.group("code").encode("utf-8")).decode("ascii")
        st.iframe(f"data:text/html;base64,{encoded_demo}", height=480)
        cursor = match.end()

    markdown = body[cursor:]
    if markdown.strip():
        render_markdown(markdown)


def main() -> None:
    st.set_page_config(page_title=SITE_CONFIG["AUTHOR_NAME"], page_icon="✳", layout="wide", initial_sidebar_state="expanded")
    inject_styles()
    posts = load_posts()

    with st.sidebar:
        st.markdown(f'<p class="site-name">{SITE_CONFIG["AUTHOR_NAME"]}</p><p class="site-subtitle">{SITE_CONFIG["SUBTITLE"]}</p>', unsafe_allow_html=True)
        st.markdown('<div class="rule"></div>', unsafe_allow_html=True)
        if posts:
            selected_slug = st.radio("Reading list", [post.slug for post in posts], format_func=lambda slug: next(post.title for post in posts if post.slug == slug), label_visibility="collapsed")
            selected = next(post for post in posts if post.slug == selected_slug)
        else:
            selected = None
            st.caption("Add a .md or .txt file to posts/ to begin.")

    if selected is None:
        st.markdown('<p class="site-kicker">Welcome</p><h1 class="post-title">A quiet place for unfinished ideas.</h1><p class="post-subtitle">Your first essay will appear here when you add it to the posts folder.</p>', unsafe_allow_html=True)
        return

    st.markdown(
        f'<p class="post-meta">{html.escape(selected.slug.replace("_", " "))}</p>'
        f'<h1 class="post-title">{html.escape(selected.title)}</h1>'
        f'<p class="post-subtitle">{html.escape(selected.subtitle)}</p><div class="rule"></div>',
        unsafe_allow_html=True,
    )
    render_body(selected.body)
    st.markdown(
        f'<div class="footer">{SITE_CONFIG["AUTHOR_NAME"]} · {html.escape(selected.title)}</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
