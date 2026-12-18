import datetime as dt, subprocess, re, html
from pathlib import Path
src='1bc7fcfedaf5302453d1d60d5d780142a57ff8eb'
def read(path):
    return subprocess.check_output(['git','show',src+':'+path]).decode()
now=dt.datetime.now(dt.timezone(dt.timedelta(hours=1)))
day=(now.date()-dt.date(2026,12,18)).days
index=read('aussaat/index.html')
items=re.findall('<li>.*?</li>',index)
def title(item):
    return html.unescape(item.split('>')[2].split('<')[0])
def slug(item):
    return item.split('"')[1]
ordered=sorted(items,key=lambda item:(0 if title(item).startswith('Sonnenblume ') else 1 if 'Kentucky Beefsteak' in title(item) else 2,title(item)))
assert len(ordered)==128
folder=Path('aussaat')
if 0<=day<16 and 9<=now.hour<21:
    new=0
    for i,item in enumerate(ordered[day*8:day*8+8]):
        dst=folder/slug(item)
        if now.hour*60+now.minute>=555+i*90 and not dst.exists():
            folder.mkdir(exist_ok=True)
            dst.write_text(read(str(dst)),encoding='utf8')
            new+=1
    if new:
        current=[it for it in items if (folder/slug(it)).exists()]
        (folder/'blog.css').write_text(read('aussaat/blog.css'),encoding='utf8')
        (folder/'index.html').write_text(index.replace(''.join(items),''.join(current)).replace('128 kurze Videos','Kurze Videos'),encoding='utf8')
        home=Path('index.html')
        content=home.read_text('utf8')
        anchor='<a href="#beitraege">Beiträge'
        if 'href="/aussaat/"' not in content:
            assert anchor in content
            home.write_text(content.replace(anchor,'<a href="/aussaat/">Aussaat</a>'+anchor,1),encoding='utf8')
    print(new,'new posts')
