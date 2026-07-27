#!/usr/bin/env python3
"""Static site generator for the portfolio.

Reads site.yaml (config) and posts/projects/*.md (project posts), renders the
Jinja templates in src/templates/, and writes the finished static site to ./dist.
"""
import shutil
from pathlib import Path

import frontmatter
import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "src" / "templates"
POSTS = ROOT / "posts"
PUBLIC = ROOT / "public"
DIST = ROOT / "dist"
SITE_CONFIG = ROOT / "site.yaml"

_md = markdown.Markdown(extensions=["extra", "sane_lists"])


def load_site():
    with open(SITE_CONFIG, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_projects():
    """Load every posts/projects/*.md file, newest/lowest `order` first."""
    projects = []
    proj_dir = POSTS / "projects"
    for path in sorted(proj_dir.glob("*.md")):
        post = frontmatter.load(path)
        _md.reset()
        meta = post.metadata
        projects.append(
            {
                "title": meta.get("title", path.stem),
                "subtitle": meta.get("subtitle", ""),
                "stack": meta.get("stack", []),
                "repo": meta.get("repo", ""),
                "order": meta.get("order", 999),
                "body_html": _md.convert(post.content),
                "slug": path.stem,
            }
        )
    projects.sort(key=lambda p: p["order"])
    return projects


def build():
    site = load_site()
    projects = load_projects()

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html"]),
    )
    html = env.get_template("index.html").render(site=site, projects=projects)

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    (DIST / "index.html").write_text(html, encoding="utf-8")

    if PUBLIC.exists():
        shutil.copytree(PUBLIC, DIST, dirs_exist_ok=True)

    print(f"Built {len(projects)} project(s) -> {DIST / 'index.html'}")


if __name__ == "__main__":
    build()
