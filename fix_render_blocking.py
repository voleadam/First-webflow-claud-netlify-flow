#!/usr/bin/env python3
"""
Fix render-blocking resources:
  1. Defer CSS via rel="preload" + onload trick
  2. Async-load WebFont.js via dynamic script injection
Run once from project root, then delete.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).parent

HTML_FILES = sorted(
    list(PROJECT_ROOT.glob("*.html")) +
    list((PROJECT_ROOT / "brand-guidelines").glob("*.html"))
)

# ── Replacement blocks ────────────────────────────────────────────────────────

# Root pages use  css/  prefix; brand-guidelines use  ../css/
def make_replacements(prefix: str) -> list[tuple[str, str]]:
    old_css = (
        f'<link href="{prefix}css/normalize.css" rel="stylesheet" type="text/css">\n'
        f'  <link href="{prefix}css/webflow.css" rel="stylesheet" type="text/css">\n'
        f'  <link href="{prefix}css/volenters-stupendous-site.webflow.css" rel="stylesheet" type="text/css">'
    )
    new_css = (
        f'<link rel="preload" href="{prefix}css/normalize.css" as="style" onload="this.onload=null;this.rel=\'stylesheet\'">\n'
        f'  <link rel="preload" href="{prefix}css/webflow.css" as="style" onload="this.onload=null;this.rel=\'stylesheet\'">\n'
        f'  <link rel="preload" href="{prefix}css/volenters-stupendous-site.webflow.css" as="style" onload="this.onload=null;this.rel=\'stylesheet\'">\n'
        f'  <noscript>\n'
        f'    <link href="{prefix}css/normalize.css" rel="stylesheet" type="text/css">\n'
        f'    <link href="{prefix}css/webflow.css" rel="stylesheet" type="text/css">\n'
        f'    <link href="{prefix}css/volenters-stupendous-site.webflow.css" rel="stylesheet" type="text/css">\n'
        f'  </noscript>'
    )

    old_webfont = (
        '<script src="https://ajax.googleapis.com/ajax/libs/webfont/1.6.26/webfont.js" type="text/javascript"></script>\n'
        '  <script type="text/javascript">WebFont.load({  google: {    families: ["Permanent Marker:300,400,500,600,700","Red Hat Display:300,400,500,600,700"]  }});</script>'
    )
    new_webfont = (
        '<script>\n'
        '    WebFontConfig={google:{families:["Permanent Marker:300,400,500,600,700","Red Hat Display:300,400,500,600,700"]}};\n'
        '    (function(d){var wf=d.createElement("script"),s=d.scripts[0];\n'
        '    wf.src="https://ajax.googleapis.com/ajax/libs/webfont/1.6.26/webfont.js";\n'
        '    wf.async=true;s.parentNode.insertBefore(wf,s);})(document);\n'
        '  </script>'
    )

    return [(old_css, new_css), (old_webfont, new_webfont)]


def process(html_file: Path) -> int:
    text = html_file.read_text(encoding="utf-8")
    original = text

    # Determine CSS path prefix based on file location
    if html_file.parent.name == "brand-guidelines":
        prefix = "../"
    else:
        prefix = ""

    for old, new in make_replacements(prefix):
        text = text.replace(old, new)

    changed = text != original
    if changed:
        html_file.write_text(text, encoding="utf-8")
    return 1 if changed else 0


# ── Main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Fixing render-blocking resources in HTML files…\n")
    updated = 0
    skipped = 0
    for f in HTML_FILES:
        n = process(f)
        if n:
            print(f"  ✓ {f.relative_to(PROJECT_ROOT)}")
            updated += 1
        else:
            print(f"  – {f.relative_to(PROJECT_ROOT)}  (no match — check manually)")
            skipped += 1

    print(f"\nDone: {updated} updated, {skipped} skipped.")
    print("\nVerify: grep -c 'rel=\"preload\"' index.html  (should be 3)")
    print("        grep -c 'wf.async' index.html          (should be 1)")
    print("\nDelete this script: rm fix_render_blocking.py")
