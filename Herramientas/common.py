"""Utilidades compartidas para generar los PDF (HTML -> Chrome)."""
import html as _h
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SCR = Path(__file__).resolve().parent
IMG = SCR / "img"
SHOTS = SCR / "shots"
OUTHTML = SCR / "html"
OUTHTML.mkdir(exist_ok=True)

def e(s):
    return _h.escape(str(s), quote=False)

def uri(p):
    return Path(p).as_uri()

C = "CONFIRMADO"; S = "SUPUESTO"; P = "PENDIENTE"; N = "NUEVO"; M = "MODIFICADO"

def tag(t):
    cls = {"CONFIRMADO": "tc", "SUPUESTO": "ts", "PENDIENTE": "tp", "NUEVO": "tn", "MODIFICADO": "tm", "ELIMINADO": "tp"}.get(t, "tc")
    return f'<span class="tag {cls}">{t}</span>'

def table(headers, rows, widths=None, cls=""):
    cg = ""
    if widths:
        cg = "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>"
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = []
    for r in rows:
        rc = ""
        if isinstance(r, dict):
            rc = f' class="{r.get("cls","")}"'; r = r["cells"]
        trs.append(f"<tr{rc}>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>")
    return f'<table class="{cls}">{cg}<thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table>'

def kv(rows):
    return '<table class="kv"><tbody>' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</tbody></table>"

def note(t, cls=""):
    return f'<div class="note {cls}">{t}</div>'

def fig(src, cap="", w="100%"):
    return f'<figure><img src="{uri(src)}" style="width:{w}"><figcaption>{cap}</figcaption></figure>'

CSS = """
@page{size:Letter;margin:15mm 13mm 15mm 13mm}
*{box-sizing:border-box}
body{font-family:'Segoe UI',Calibri,Arial,sans-serif;font-size:9.4pt;line-height:1.38;color:#14202b;margin:0}
h1{font-size:19pt;color:#0e4c9a;margin:0 0 6px;letter-spacing:-.3px}
h2{font-size:13.5pt;color:#0e4c9a;margin:14px 0 5px;padding-bottom:3px;border-bottom:2px solid #0e4c9a;break-after:avoid}
h3{font-size:10.8pt;color:#0e4c9a;margin:10px 0 4px;break-after:avoid}
h4{font-size:9.8pt;margin:8px 0 3px;break-after:avoid}
p{margin:0 0 5px}
ul{margin:2px 0 6px 18px;padding:0} li{margin:1px 0}
table{width:100%;border-collapse:collapse;margin:4px 0 8px;font-size:8.6pt;break-inside:auto}
th{background:#0e4c9a;color:#fff;text-align:left;padding:3px 5px;font-weight:600}
td{padding:3px 5px;border:1px solid #c7d5ea;vertical-align:top}
tr{break-inside:avoid}
tbody tr:nth-child(even) td{background:#f1f5fc}
table.kv th{background:#e6eefa;color:#0e4c9a;width:28%;border:1px solid #c7d5ea}
tr.chg td{background:#fff4e0!important}
tr.new td{background:#e9f6ee!important}
.tag{display:inline-block;font-size:6.8pt;font-weight:700;padding:0 4px;border-radius:2px;color:#fff;letter-spacing:.3px;white-space:nowrap}
.tc{background:#0e4c9a}.ts{background:#111}.tp{background:#5b6270}.tn{background:#1d7a45}.tm{background:#b36a00}
.note{background:#eaf1fb;border-left:4px solid #0e4c9a;padding:5px 9px;margin:6px 0 8px;break-inside:avoid}
.note.warn{background:#fff4e0;border-color:#b36a00}.note.ok{background:#e9f6ee;border-color:#1d7a45}.note.red{background:#fbeaea;border-color:#a33636}
figure{margin:6px 0 10px;text-align:center;break-inside:avoid}figure img{border:1px solid #d5dde8;border-radius:4px;max-height:225mm;object-fit:contain}
figcaption{font-size:7.8pt;color:#5b6270;font-style:italic;margin-top:2px}
.sec{break-before:page}
.secband{background:#0b0f17;color:#fff;padding:9px 14px;border-left:6px solid #2a6dd0;margin:0 0 8px}
.secband b{font-size:16pt;color:#4d8de6;margin-right:10px}.secband span{font-size:14pt;font-weight:700}
.secband p{color:#b9c4d6;font-size:8.6pt;margin:3px 0 0}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:10px}.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.card{border-top:3px solid #0e4c9a;background:#eef3fb;padding:6px 8px;break-inside:avoid}.card b{color:#0e4c9a;display:block}
.qa{border:1px solid #c7d5ea;margin:4px 0 7px;break-inside:avoid}.qa .q{background:#e6eefa;padding:3px 7px}.qa .a{padding:3px 7px}
.qa .h{font-weight:700;color:#0e4c9a;font-size:8.8pt}
.small{font-size:8pt;color:#5b6270}
.cover{height:245mm;display:flex;flex-direction:column;justify-content:space-between;background:#0b0f17;color:#fff;padding:18mm 15mm;border-left:8mm solid #0e4c9a}
.cover h1{color:#fff;font-size:40pt;line-height:1;margin:6mm 0 0}.cover h1 em{color:#2a6dd0;font-style:normal;display:block}
.cover .sub{font-size:14pt;color:#dfe6f2;margin-top:4mm}
.cover .box{border:1px solid #23436f;border-radius:6px;padding:8px 12px;background:#0f1724}
.cover .box b{color:#4d8de6;font-size:8pt;letter-spacing:1px}
.cover .vpill{display:inline-block;background:#1d7a45;color:#fff;font-weight:700;padding:3px 10px;border-radius:3px;margin-top:4mm}
.toc td{border:0;border-bottom:1px solid #d8e2f1;padding:2px 4px}.toc tbody tr:nth-child(even) td{background:none}
.verdict{border-radius:6px;padding:6px 9px;margin:4px 0;break-inside:avoid;border:1px solid}
.v-ok{background:#e9f6ee;border-color:#9fd1b2}.v-red{background:#fbeaea;border-color:#e3b3b3}.v-blue{background:#eaf1fb;border-color:#a9c3ea}.v-warn{background:#fff4e0;border-color:#e8c98f}
.timeline{display:flex;margin:6px 0 2px;font-size:7.6pt;font-weight:600;text-align:center;color:#fff}
.timeline div{padding:5px 2px}
"""

def page_html(title, body, extra_css=""):
    return f"""<!doctype html><html lang="es-MX"><head><meta charset="utf-8"><title>{e(title)}</title>
<style>{CSS}{extra_css}</style></head><body>{body}</body></html>"""

def footer_tpl(left):
    return f"""<div style="font-size:7px;color:#6b7585;width:100%;padding:0 13mm;display:flex;justify-content:space-between;font-family:Segoe UI,Arial">
<span>{e(left)}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>"""

def header_tpl(left, right):
    return f"""<div style="font-size:7px;color:#0e4c9a;width:100%;padding:0 13mm;display:flex;justify-content:space-between;font-family:Segoe UI,Arial;font-weight:700">
<span>{e(left)}</span><span style="color:#6b7585">{e(right)}</span></div>"""

def render_pdf(jobs):
    """jobs: list of (html_str, out_pdf_path, header_left, header_right, footer_left, landscape)"""
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page()
        for html, out, hl, hr, fl, land in jobs:
            name = Path(out).stem + ".html"
            hp = OUTHTML / name
            hp.write_text(html, encoding="utf-8")
            pg.goto(hp.as_uri())
            pg.wait_for_timeout(300)
            Path(out).parent.mkdir(parents=True, exist_ok=True)
            pg.pdf(path=str(out), format="Letter", landscape=land, print_background=True,
                   display_header_footer=True, header_template=header_tpl(hl, hr),
                   footer_template=footer_tpl(fl), margin={"top": "15mm", "bottom": "14mm", "left": "13mm", "right": "13mm"},
                   prefer_css_page_size=not land)
            print("PDF:", out)
        b.close()
