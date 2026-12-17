"""Fork-only mkdocs hook: links to the official docs sites lead to this fork's copies instead.

Runs after the build, over every page (including the theme's header links) and the search index, so the
Markdown stays exactly as the game ships it.
"""
import os
import re

FORK_SITES = {
    "api": "https://alver415.github.io/Tabletop-Simulator-API",
    "kb": "https://alver415.github.io/Tabletop-Simulator-Knowledge-Base",
}
OFFICIAL = re.compile(r"https?://(api|kb)\.tabletopsimulator\.com(?![\w.-])")


def on_post_build(config, **kwargs):
    for root, _, files in os.walk(config["site_dir"]):
        for name in files:
            if not name.endswith((".html", ".json")):
                continue
            path = os.path.join(root, name)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            fixed = OFFICIAL.sub(lambda m: FORK_SITES[m.group(1)], text)
            if fixed != text:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(fixed)
