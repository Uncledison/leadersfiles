"""Insert the GA4 gtag.js snippet once into every HTML source/static page head.

Targets: the six build templates, the English doc-page generator template,
and the hand-written static pages. Idempotent: skips files that already carry
the measurement ID.
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEASUREMENT_ID = "G-3NJ9ZFVBXF"

SNIPPET = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', '%s');
</script>
""" % (MEASUREMENT_ID, MEASUREMENT_ID)

ANCHOR = '<meta charset="utf-8">'

TARGETS = [
    "tools/story_template.html",
    "tools/index_template.html",
    "tools/leaders_template.html",
    "tools/en_story_template.html",
    "tools/en_index_template.html",
    "tools/en_leaders_template.html",
    "404.html",
    "about/index.html",
    "privacy/index.html",
    "terms/index.html",
    "en/about/index.html",
    "en/privacy/index.html",
    "en/terms/index.html",
]

def main():
    for rel in TARGETS:
        path = os.path.join(ROOT, rel)
        src = io.open(path, encoding="utf-8").read()
        if MEASUREMENT_ID in src:
            print("skip (already tagged): %s" % rel)
            continue
        if ANCHOR not in src:
            raise SystemExit("anchor missing: %s" % rel)
        out = src.replace(ANCHOR, ANCHOR + "\n" + SNIPPET.rstrip("\n"), 1)
        io.open(path, "w", encoding="utf-8").write(out)
        print("tagged: %s" % rel)

    # build_en_docs.py holds its head as a f-string template.
    py = os.path.join(ROOT, "tools/build_en_docs.py")
    src = io.open(py, encoding="utf-8").read()
    if MEASUREMENT_ID in src:
        print("skip (already tagged): tools/build_en_docs.py")
    else:
        anchor = "<head>\n<meta charset=\"utf-8\">"
        if anchor not in src:
            raise SystemExit("anchor missing: tools/build_en_docs.py")
        # this file is a str.format() template, so literal braces are doubled
        snippet = SNIPPET.rstrip("\n").replace("gtag(){", "gtag(){{").replace("arguments);}", "arguments);}}")
        out = src.replace(anchor, anchor + "\n" + snippet, 1)
        io.open(py, "w", encoding="utf-8").write(out)
        print("tagged: tools/build_en_docs.py")

if __name__ == "__main__":
    main()
