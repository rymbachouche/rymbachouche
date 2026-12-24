# Draws the four pictures. Change the words here, run: python3 build.py, then look at ../images/
# Icons: People of Growth 2024 set, from 20240422_Iconography_PoG_BlueVersion.ai. Colours: brand guide 2024.
import pathlib,subprocess,base64
from concurrent.futures import ThreadPoolExecutor
HERE=pathlib.Path(__file__).parent;OUT=HERE.parent/'images'
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HEAD='''<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=Sora:wght@600;700&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0}body{font-family:Inter;width:1200px;overflow:hidden;position:relative;color:#030712;background:#fff;-webkit-font-smoothing:antialiased}h1,h2,h3{font-family:Sora;letter-spacing:-.025em;font-weight:600}img{display:block}'''
ZOOM={"loop":1.5,"pin":1.12,"star":1.1}
def ic(n,s): return f'<img width="{s}" height="{s}" style="transform:scale({ZOOM.get(n,1)})" src="data:image/svg+xml;base64,{base64.b64encode((HERE/"pog-icons"/(n+".svg")).read_bytes()).decode()}">'
SHAPES='''<svg width="420" height="420" viewBox="0 0 420 420" style="position:absolute;right:0;top:0"><circle cx="180" cy="92" r="52" fill="#089FFF"/><path d="M250 210a170 170 0 0 1 170-170v84a86 86 0 0 0-86 86z" fill="#FFB82E"/><path d="M96 250h84a86 86 0 0 0 86 86v84A170 170 0 0 1 96 250z" fill="#E10066"/><rect x="318" y="262" width="66" height="158" rx="33" fill="#0BC886"/></svg>'''
def hero():
    S=[("profile","Learns your business","Your customers, your offer, your goals"),("people","Fits your team","Your hours, your people, your priorities"),("loop","Improves with you","Your corrections can become rules")]
    c=''.join(f'<div>{ic(i,150)}<h3>{a}</h3><p>{b}</p></div>' for i,a,b in S)
    return HEAD+f'''.t{{height:420px;background:#1552DF;color:#fff;padding:72px 0 0 72px;position:relative;overflow:hidden}}h1{{font-size:62px;line-height:1.1;width:700px}}.t p{{font-size:29px;margin-top:24px;color:#C8DDFC;width:640px;line-height:1.35}}.g{{display:grid;grid-template-columns:repeat(3,1fr);padding:50px 40px 0;text-align:center}}.g img{{margin:0 auto 18px}}.g h3{{font-size:31px}}.g p{{font-size:23px;margin:10px auto 0;color:#3B4256;line-height:1.35;width:290px}}</style><div class="t">{SHAPES}<h1>Second brains for startups and marketing teams</h1><p>AI workflows that adapt to your business</p></div><div class="g">{c}</div>''',1200,830
def gtm():
    S=[("target","Goal","How much, by when?"),("pin","Market","Where first?"),("customer","Customer","Who needs it now?"),("star","Offer","Why you?"),("message","Message","Clear in 5 seconds?"),("megaphone","Channel","Where do they look?"),("check","Sale","What gets a yes?"),("loop","Loyalty","Do they come back?")]
    c=''.join(f'<div>{ic(i,128)}<h3>{k}. {a}</h3><p>{b}</p></div>' for k,(i,a,b) in enumerate(S,1))
    return HEAD+f'''h1{{font-size:48px;text-align:center;padding-top:62px}}.g{{display:grid;grid-template-columns:repeat(4,1fr);row-gap:56px;padding:58px 24px 0;text-align:center}}.g img{{margin:0 auto 16px}}.g h3{{font-size:34px}}.g p{{font-size:27px;margin-top:8px;color:#3B4256}}</style><h1>From your goal to customers who stay</h1><div class="g">{c}</div>''',1200,790
def mkt():
    C=[("find","Found","Press, Ads, Search, Events"),("sun","Understood","Website, Video, Posts, Demo"),("star","Trusted","Reviews, Stories, Partners, Community"),("check","Chosen","Offer, Emails, Calls, Proposal"),("people","Kept","Welcome, Help, Feedback, Referrals")]
    c=''.join(f'<div>{ic(i,128)}<h3>{a}</h3>'+''.join(f'<p>{x}</p>' for x in l.split(', '))+'</div>' for i,a,l in C)
    return HEAD+f'''h1{{font-size:48px;text-align:center;padding-top:62px}}.g{{display:grid;grid-template-columns:repeat(5,1fr);padding:54px 20px 0;text-align:center}}.g img{{margin:0 auto 18px}}.g h3{{font-size:33px;margin-bottom:16px}}.g p{{font-size:27px;line-height:1.62;color:#3B4256}}</style><h1>Good marketing gets you</h1><div class="g">{c}</div>''',1200,640
def ask():
    # Share of advisory sessions where the topic came up (one session can count under several)
    S=[("Who exactly is my customer?",53),("Which channels should I use?",52),("Which market next?",52),("How do I get leads and close?",48),("What do I say?",47)]
    b=''.join(f'<div class="q"><b>{v}%</b><div><h3>{n}</h3><div class="k"><div style="width:{v}%"></div></div></div></div>' for n,v in S)
    return HEAD+f'''h1{{font-size:48px;margin-bottom:44px}}body{{padding:60px 72px 0;background:#030712;color:#fff}}.q{{display:grid;grid-template-columns:190px 1fr;align-items:center;margin-bottom:30px}}.q b{{font:600 60px Sora;letter-spacing:-.03em}}.q h3{{font-size:32px;margin-bottom:12px}}.k{{height:8px;border-radius:4px;background:#1F2A44}}.k div{{height:8px;border-radius:4px;background:#1552DF}}</style><h1>What I get asked most</h1>{b}''',1200,720
def draw(a):
    name,(page,w,h)=a;f=HERE/f'{name}.html';f.write_text(page,encoding='utf-8')
    subprocess.run([CH,'--headless','--disable-gpu','--hide-scrollbars',f'--user-data-dir=/tmp/maps-{name}','--force-device-scale-factor=2','--virtual-time-budget=6000',f'--window-size={w},{h}',f'--screenshot={OUT/(name+".png")}',f.as_uri()],capture_output=True,timeout=50)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as p: list(p.map(draw,{'second-brain':hero(),'go-to-market-map':gtm(),'marketing-map':mkt(),'founders-ask':ask()}.items()))
