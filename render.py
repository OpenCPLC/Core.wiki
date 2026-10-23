# render.py

"""
Render the wiki pages to PDF, in folders named as the framework's:
each `<folder>/<name>.md` becomes `.pdf/<folder>/<name>.pdf`;
a `<name>.pl.md` page is set in Polish.
The pages are written for GitHub's wiki, where folders do not count:
an image comes from `.img/` at the root, another page goes by its name,
and the metadata hides in an HTML comment, read here as front matter.

Usage:
  py render.py             # every page
  py render.py lib/pdb.pl  # one page
"""

import re, sys, time, warnings
from pdfmarq.paper import md_to_pdf, lang_style
from xaeian import Print, DIR, FILE, PATH, set_context

sys.stdout.reconfigure(encoding="utf-8")
p = Print()

ROOT = PATH.dirname(__file__)
FOLDERS = ("lib", "hal", "plc")
OUT = ".pdf" # a dot folder: what the pages make, not a page
FONT_DIR = PATH.join(ROOT, ".fonts") # only the faces the pages use, so the wiki renders anywhere
MARGIN = 16 # mm
LOGO = PATH.join(ROOT, "opencplc.svg") # one banner logo for the pages of every folder
# `keep_together=False`: long lists and paragraphs flow on instead of leaving half a page empty.
# `mermaid_remote=False`: diagrams render with local `mmdc` only, never on mermaid.ink.
STYLE = dict(font_head="Sora", font_body="IBMPlexSans", font_mono="IBMPlexMono",
  keep_together=False, mermaid_remote=False)
META = re.compile(r"\A<!--\n(.*?\n)-->\n", re.DOTALL) # the metadata GitHub does not show

def pages() -> list[str]:
  """Every page as `<folder>/<name>`, without `.md`."""
  found = []
  for folder in FOLDERS:
    names = DIR.file_list(folder, exts=[".md"], shape="name", deep=False)
    found += [f"{folder}/{PATH.stem(name)}" for name in sorted(names)]
  return found

def front(text:str) -> str:
  """The metadata out of the page's opening comment, as the front matter pdfmarq reads."""
  return META.sub(r"---\n\1---\n", text, count=1)

def with_logo(text:str) -> str:
  """`logo:` pointed at `LOGO`, which sits a folder above the page."""
  return re.sub(r"(?m)^logo:[^\r\n]*", f"logo: {LOGO}", text, count=1)

def main(args:list[str]) -> int:
  set_context(root_path=ROOT)
  every = pages()
  unknown = [a for a in args if a not in every]
  if unknown:
    p.err(f"Unknown page: {', '.join(unknown)}")
    return 1
  for page in [n for n in every if not args or n in args]:
    t0 = time.perf_counter()
    out = PATH.resolve(f"{OUT}/{page}.pdf")
    DIR.ensure(out, is_file=True)
    with warnings.catch_warnings(record=True) as caught:
      warnings.simplefilter("always")
      # emoji support would pin `markdown-it-py` back to 3.x, so it stays off without a word
      warnings.filterwarnings("ignore", message="emoji shortcodes")
      lang = "pl" if page.endswith(".pl") else "en"
      md_to_pdf(with_logo(front(FILE.load(f"{page}.md"))), out, style=lang_style(lang, **STYLE),
        margin=MARGIN, base_dir=ROOT, font_dir=FONT_DIR)
    p.inf(f"{page}.md → {OUT}/{page}.pdf {time.perf_counter() - t0:.1f}s")
    for w in caught: p.wrn(f"{page} | {str(w.message).splitlines()[0]}")
  return 0

if __name__ == "__main__":
  sys.exit(main(sys.argv[1:]))
