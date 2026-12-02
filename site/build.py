"""Assemble site/index.html from page.html, core.js and app.js (one self-contained page)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
read = lambda name: open(os.path.join(here, name), encoding="utf-8").read()
core = read("core.js").replace("if (typeof module !== 'undefined') module.exports = SENTINEL;", "")
page = read("page.html").replace("/*__CORE__*/", core).replace("/*__APP__*/", read("app.js"))
assert "</script" not in core and "</script" not in read("app.js")
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(page)
print(len(page), "bytes")
