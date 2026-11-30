"""4x6 lanyard cards: portrait, two per letter page, duplex long-edge (backs swapped left/right)."""
import base64, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SYM = os.path.join(HERE, '../../shared/symbols/')
OUT = os.path.join(HERE, 'out/')
os.makedirs(OUT, exist_ok=True)

def ic(n):
    return 'data:image/svg+xml;base64,' + base64.b64encode(open(SYM + n + '.svg', 'rb').read()).decode()

FOOT = 'Rialto USD · Jerry Butanda, District AAC Specialist · jbutanda@rialtousd.org'

CSS = """
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Carlito,'Lato',sans-serif;color:#16181d;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{width:8.5in;height:11in;position:relative;page-break-after:always;overflow:hidden}
.sheet:last-child{page-break-after:auto}
.how{position:absolute;left:.5in;right:.5in;top:.42in;font-size:10pt;line-height:1.35;color:#3d4452}
.how b{color:#0C4B9D}
.how .step{display:inline-block;background:#0C4B9D;color:#fff;border-radius:50%;width:15px;height:15px;text-align:center;font-size:8.5pt;line-height:15px;font-weight:700;margin-right:4px}
.how .row{display:flex;flex-direction:column;gap:3px;margin-top:6px}
.how.back{color:#8a919e;font-size:9pt}
.slot{position:absolute;top:1.55in;width:4in;height:6in}
.slot.l{left:.25in}.slot.r{left:4.25in}
.cut{position:absolute;top:1.55in;left:.25in;width:8in;height:6in;border:1px dashed #9aa3b2;pointer-events:none}
.cut:after{content:'';position:absolute;left:4in;top:-.3in;bottom:-.3in;border-left:1px dashed #9aa3b2}
.marks{position:absolute;left:.25in;width:8in;font-size:7.5pt;color:#9aa3b2;text-align:center}
.card{width:4in;height:6in;padding:.2in .21in .16in;display:flex;flex-direction:column;overflow:hidden}
.hd{display:flex;align-items:center;gap:9px;background:#0C4B9D;color:#fff;margin:-.2in -.21in 0;padding:.17in .21in .13in;border-bottom:4px solid #FFC72C}
.hd .ico{width:38px;height:38px;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none}
.hd .ico img{width:28px;height:28px}
.hd .kick{font-size:6.8pt;letter-spacing:.14em;text-transform:uppercase;color:#FFC72C;font-weight:700}
.hd h1{margin:1px 0 0;font:700 13.5pt/1.08 Caladea,Georgia,serif}
.hd .who{font-size:8pt;color:#dbe6f6;margin-top:2px}
.bk{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #0C4B9D;padding-bottom:4px;margin-bottom:2px}
.bk{gap:10px}.bk b{font:700 11pt/1.1 Caladea,Georgia,serif;color:#0C4B9D}
.bk span{white-space:nowrap;font-size:6.8pt;letter-spacing:.12em;text-transform:uppercase;color:#8a6d00;font-weight:700}
.body{flex:1;min-height:0;overflow:hidden;font-size:8.7pt;line-height:1.27;padding-top:7px;display:flex;flex-direction:column;gap:.7em}
.body p{margin:0}
h2{margin:2px 0 0;font-size:.92em;letter-spacing:.06em;text-transform:uppercase;color:#0C4B9D}
table{width:100%;border-collapse:collapse;font-size:.94em;line-height:1.22}
th{background:#0C4B9D;color:#fff;text-align:left;font-weight:700;padding:3px 5px}
td{padding:3px 5px;border-bottom:1px solid #d6dde8;vertical-align:top}
tr:nth-child(odd) td{background:#f4f7fb}
td b{color:#0C4B9D}
.tip{background:#FFF6D6;border-left:4px solid #FFC72C;padding:.5em .7em;font-size:.96em}
.no{background:#fbeaea;border-left:4px solid #c0392b;padding:.5em .7em;font-size:.96em}
.fill{display:grid;grid-template-columns:auto 1fr;column-gap:6px;row-gap:.6em;font-size:.94em}
.fill span{color:#3d4452;font-weight:700}
.fill i{border-bottom:1px solid #9aa3b2;display:block;height:1.3em}
ol,ul{margin:0;padding-left:15px}li{margin:1px 0}
.ft{font-size:6.4pt;color:#8a919e;border-top:1px solid #d6dde8;padding-top:3px;margin-top:5px;display:flex;justify-content:space-between}
.grow{flex:1}
"""

HOW_FRONT = """<div class="how"><b>How to make these cards.</b> Each card is 4 x 6 inches, the size of an index card.
<div class="row"><span><span class="step">1</span>Print double-sided, <b>flip on long edge</b>, at actual size (100%).</span>
<span><span class="step">2</span>Cut on the dashed lines.</span>
<span><span class="step">3</span>Slide into a 4 x 6 vertical badge holder on a lanyard, or laminate and punch a hole at the top.</span></div></div>"""
HOW_BACK = """<div class="how back">Card backs. These line up with the fronts when you print double-sided and flip on the long edge.</div>"""


def front(c):
    return f"""<div class="card"><div class="hd"><div class="ico"><img src="{ic(c['icon'])}"></div><div>
<div class="kick">{c['kick']}</div><h1>{c['title']}</h1><div class="who">{c['who']}</div></div></div>
<div class="body">{c['front']}</div><div class="ft"><span>{FOOT}</span><span>Front</span></div></div>"""


def back(c):
    return f"""<div class="card"><div class="bk"><b>{c['title']}</b><span>{c['kick']}</span></div>
<div class="body">{c['back']}</div><div class="ft"><span>{FOOT}</span><span>Back</span></div></div>"""


def build(name, cards, title):
    # one card per sheet slot; odd count = duplicate the last so every sheet is full
    cs = list(cards)
    if len(cs) % 2:
        cs.append(cs[-1])
    sheets = []
    for i in range(0, len(cs), 2):
        a, b = cs[i], cs[i + 1]
        sheets.append(f'<div class="sheet">{HOW_FRONT}<div class="cut"></div><div class="slot l">{front(a)}</div><div class="slot r">{front(b)}</div></div>')
        # long-edge flip mirrors left/right, so the back of the left card goes on the right
        sheets.append(f'<div class="sheet">{HOW_BACK}<div class="cut"></div><div class="slot l">{back(b)}</div><div class="slot r">{back(a)}</div></div>')
    html = f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{"".join(sheets)}</body></html>'
    open(OUT + name + '.html', 'w').write(html)
    return html


def render(names):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page()
        for n in names:
            pg.goto('file://' + OUT + n + '.html')
            pg.wait_for_timeout(300)
            pg.evaluate("""()=>document.querySelectorAll('.body').forEach(b=>{let s=12;b.style.fontSize=s+'pt';while(s>8&&b.scrollHeight>b.clientHeight+1){s-=.1;b.style.fontSize=s.toFixed(1)+'pt'}})""")
            sizes = pg.evaluate("()=>[...document.querySelectorAll('.body')].map(b=>b.style.fontSize)")
            print('   sizes', sizes)
            # report any card body that overflows its box
            over = pg.evaluate("""()=>[...document.querySelectorAll('.card')].map((c,i)=>{const b=c.querySelector('.body');return b.scrollHeight>b.clientHeight+1?i+':'+(b.scrollHeight-b.clientHeight):null}).filter(Boolean)""")
            print(n, 'OVERFLOW' if over else 'ok', over)
            pg.pdf(path=OUT + n + '.pdf', width='8.5in', height='11in', print_background=True, prefer_css_page_size=True)
        b.close()


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    import content
    names = []
    for name, (title, cards) in content.DECKS.items():
        build(name, cards, title)
        names.append(name)
    render(names)
