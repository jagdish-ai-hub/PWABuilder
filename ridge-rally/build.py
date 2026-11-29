#!/usr/bin/env python3
"""Builds the self-contained index.html by inlining the font into the template."""
import base64, pathlib
root = pathlib.Path(__file__).parent
tpl = (root / "src/game.template.html").read_text()
font = base64.b64encode((root / "src/fredoka.woff2").read_bytes()).decode()
css = "@font-face{font-family:Fredoka;font-weight:300 700;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')}" % font
(root / "index.html").write_text(tpl.replace("/*FONT_PLACEHOLDER*/", css))
print("built index.html", round((root / "index.html").stat().st_size / 1024), "KB")
