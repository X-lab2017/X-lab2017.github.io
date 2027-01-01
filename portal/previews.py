"""Optional, offline social previews. Capture the actual covers of a built site."""
import argparse
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'site'
SIZE = {'width':1200, 'height':630}
STYLE = """
body > :not(.share), .cover-links, .abstract, figcaption, .map-label, .date {display:none!important}
.share {display:grid; grid-template-columns:51% 49%; align-items:center;
  width:1200px; height:630px; position:relative; padding:0 32px 0 62px;
  border:0; background:var(--paper)}
.share .logo {position:absolute; width:166px; top:45px; left:60px}
.share .logo img {width:100%; height:auto}
.share .identity {padding:18px 0 0}
.share .overline {font-size:17px; letter-spacing:.11em}
.share .overline:lang(zh-CN) {font-size:21px}
.share .identity h1:lang(en) {font-size:64px; line-height:1.1}
.share .identity h1:lang(zh-CN) {font-size:48px}
.share.opening .identity h1:lang(en) {font-size:61px}
.share.opening .identity h1:lang(zh-CN) {font-size:46px}
.share.opening .cross-label span {font-size:14px}
.share.opening .cross {margin-right:6px}
.share address {position:absolute; bottom:60px; left:64px;
  font:21px var(--sans); letter-spacing:.03em; color:var(--dim)}
.share.essay-cover {background:var(--inverse)}
.share.essay-cover .overline {color:#b1e8d4}
.share.essay-cover h1 {font-size:66px}
.share.essay-cover h1:lang(en) {font-size:66px}
.share.essay-cover {grid-template-columns:49% 49%;gap:2%;padding-right:50px}
.share.essay-cover .sky-art {width:100%}
.share.essay-cover .sky-art img {width:100%;height:auto;border:1px solid #477573}
.share.essay-cover .guiding {font-size:23px}
.share .lab-stamp {font-size:14px}
.share.impact-cover {grid-template-columns:43% 55%;gap:2%;background:linear-gradient(95deg,var(--bg),var(--wash))}
.share.impact-cover .identity h1:lang(en) {font-size:75px}
.share.impact-cover .pair {display:none}
.share.impact-cover .imprint-labels i {display:none}
"""

def local(route):
    file=SITE/urlsplit(route.request.url).path.lstrip('/')
    if file.is_dir():
        file/='index.html'
    if not file.is_file() or not file.resolve().is_relative_to(SITE):
        return route.abort()
    route.fulfill(path=file)

def capture(browser, lang, path, essay, impact=False):
    page=browser.new_page(viewport=SIZE, reduced_motion='reduce',
                          color_scheme='dark' if essay else 'light')
    page.route('**/*',local)
    page.goto('https://www.x-lab.info/'+path)
    if essay:
        page.evaluate("document.documentElement.dataset.theme='dark';document.querySelector('.logo source').media='all'")
    page.add_style_tag(content=STYLE)
    page.evaluate("""([essay, impact]) => {
        const cover=document.querySelector(impact ? '.impact-cover' : essay ? '.essay-cover' : '.opening');
        const panel=cover.querySelector('.wrap');
        if(essay){
            const label=document.createElement('p');
            label.className='overline';
            label.textContent=document.documentElement.lang==='en'?
              'Tenth anniversary declaration':'X-lab 开放实验室十周年宣言';
            panel.firstElementChild.prepend(label);
        }
        cover.replaceChildren(...panel.children);
        cover.classList.add('share');
        const domain=document.createElement('address');
        domain.textContent=essay?'2017 – 2027   /   www.x-lab.info':'www.x-lab.info';
        cover.append(document.querySelector('.logo'),domain);
        document.body.replaceChildren(cover);
    }""",[essay,impact])
    page.evaluate('document.fonts.ready')
    page.evaluate('Promise.all([...document.images].map(i=>i.decode()))')
    stem='anniversary' if essay else 'impact' if impact else 'xlab'
    page.screenshot(path=ROOT/f'web/assets/{stem}-{lang}.jpg', type='jpeg', quality=93)
    page.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chromium',help='Optional path to an installed Chromium')
    parser.add_argument('--home-only',action='store_true',help='Refresh the home covers only')
    parser.add_argument('--impact-only',action='store_true',help='Refresh the Impact covers only')
    args=parser.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium)
        for lang in ('en','zh'):
            if args.home_only:
                capture(browser,lang,'' if lang=='en' else 'zh/',False)
                continue
            capture(browser,lang,'en/impact/' if lang=='en' else 'impact/',False,impact=True)
            if not args.impact_only:
                capture(browser,lang,'' if lang=='en' else 'zh/',False)
                capture(browser,lang,'en/neo-lab/' if lang=='en' else 'neo-lab/',True)
        browser.close()
