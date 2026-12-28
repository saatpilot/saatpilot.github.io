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
cotton='<li><a href="gossypium-hirsutum.html">Baumwolle Saatgut – Aussaat</a></li>'
extras=[cotton,'<li><a href="cucurbita-maxima-atlantic-giant.html">Riesenkürbis ‘Atlantic Giant’ Saatgut – Aussaat</a></li>']
extras.append('<li><a href="cucurbita-maxima-pink-banana-jumbo.html">Bananenkürbis ‘Pink Banana Jumbo’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-pepo-custard-white-ufo.html">Patisson ‘Custard White UFO’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-burgess-buttercup.html">Buttercup-Kürbis ‘Burgess Buttercup’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="mimosa-pudica.html">Mimose Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-pacific-giant.html">Riesenkürbis ‘Pacific Giant’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-golden-hubbard.html">Hubbard-Kürbis ‘Golden Hubbard’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-pepo-black-beauty.html">Zucchini ‘Black Beauty’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="arctium-lappa.html">Große Klette Saatgut – Aussaat</a></li>')
extras.append('<li><a href="daucus-carota-juwarot.html">Möhre ‘Juwarot’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="melilotus-officinalis.html">Echter Steinklee Saatgut – Aussaat</a></li>')
extras.append('<li><a href="zea-mays-golden-bantam.html">Zuckermais ‘Golden Bantam’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-hubbard-baby-blue.html">Hubbard-Kürbis ‘Hubbard Baby Blue’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="echinacea-pallida-blass-lila.html">Blasser Sonnenhut ‘Blass Lila’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="tagetes-lucida-mexican-mint.html">Mexikanischer Estragon ‘Mexican Mint’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-green-hubbard.html">Hubbard-Kürbis ‘Green Hubbard’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="artocarpus-heterophyllus.html">Jackfruchtbaum Saatgut – Aussaat</a></li>')
extras.append('<li><a href="solanum-dulcamara.html">Bittersüßer Nachtschatten Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-hubbard-large-blue.html">Hubbard-Kürbis ‘Hubbard Large Blue’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-golden-nugget.html">Kürbis ‘Golden Nugget’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-moschata-waltham-butternut.html">Butternut-Kürbis ‘Waltham Butternut’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-potimarron.html">Hokkaido-Kürbis ‘Potimarron’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="daucus-carota-pariser-markt-4.html">Möhre ‘Pariser Markt 4’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="daucus-carota-touchon.html">Möhre ‘Touchon’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="daucus-carota-nantes-2.html">Möhre ‘Nantes 2’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="daucus-carota-chantenay.html">Möhre ‘Chantenay’ Saatgut – Aussaat</a></li>')
extras.append('<li><a href="cucurbita-maxima-uchiki-kuri.html">Hokkaido-Kürbis ‘Uchiki Kuri’ Saatgut – Aussaat</a></li>')
ordered.extend(extras)
folder=Path('aussaat')
def slot(i):
    if i>=148: return 14+(i-148)//8,555+70*((i-148)%8)
    if i<10: return 0,220+10*i
    return (i-10)//10,555+70*(i%10)
minute=now.hour*60+now.minute
if (day==0 and 220<=minute<=324) or (0<=day<15 and 540<=minute<1250):
    new=0
    for i,item in enumerate(ordered):
        scheduled_day,due=slot(i)
        dst=folder/slug(item)
        if scheduled_day==day and minute>=due and not dst.exists():
            folder.mkdir(exist_ok=True)
            dst.write_text((Path('.github/aussaat')/slug(item)).read_text('utf8') if item in extras else read(str(dst)),encoding='utf8')
            new+=1
    if new:
        current=[it for it in items if (folder/slug(it)).exists()]
        current.extend(it for it in extras if (folder/slug(it)).exists())
        current.sort(key=lambda it:title(it).casefold())
        (folder/'blog.css').write_text(read('aussaat/blog.css'),encoding='utf8')
        (folder/'index.html').write_text(index.replace(''.join(items),''.join(current)).replace('128 kurze Videos','Kurze Videos'),encoding='utf8')
        home=Path('index.html')
        content=home.read_text('utf8')
        anchor='<a href="#beitraege">Beiträge'
        if 'href="/aussaat/"' not in content:
            assert anchor in content
            home.write_text(content.replace(anchor,'<a href="/aussaat/">Aussaat</a>'+anchor,1),encoding='utf8')
    print(new,'new posts')
