"""Generate all static portfolio pages in both languages with Python 3."""
import json
from pathlib import Path
from html import escape as esc
from layout import Layout, SITE, GITHUB, LOGO, ARROW, icon, button, art
from seo import case_copy, cover, sitemap_images
from project_content import GROUPS, FEATURED, UNLISTED
from satelite import signature, hand, arc, icon_file

ROOT = Path(__file__).resolve().parents[1]
PHOTOS = json.loads((ROOT/'photos.json').read_text(encoding='utf-8'))
PROJECTS = json.loads((ROOT/'projects/catalog.json').read_text(encoding='utf-8'))
ITEMS = {p['id']:p for p in PHOTOS+PROJECTS}
URLS = []
def write(name,text):
    file=ROOT/name
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text.rstrip()+'\n',encoding='utf-8')
def publish(L,path,title,description,image,body,section,extra=None):
    url=L.root+path
    URLS.append((url,path))
    text=L.head(path,title,description,image,section=='programming',extra)
    text+=f'\n<body class="{section}">'+L.rail(path,section)+body+'</body></html>'
    write(url.lstrip('/')+'index.html',text)
def source(p):
    return GITHUB+'/'+p['repo']
def media(p,alt=""):
    if 'src' in p:
        return f'<img src="/{p["src"]}" width="{p["width"]}" height="{p["height"]}" alt="{esc(alt)}" style="object-position:{p["position"]}">'
    return f'<div class="art {p["id"]}" aria-hidden="true">{art(p)}</div>'
def home(L):
    t=L.t
    slides=thumbs=''
    for i,slug in enumerate(FEATURED):
        p=ITEMS[slug]
        photo='src' in p
        title=esc(p['title'][L.lang] if photo else p['name'])
        tag=L.group(p['group']) if photo else p['category'][L.lang]
        branch=t('Фотография','Photography') if photo else t('Разработка','Development')
        label=t('Открыть серию','View series') if photo else t('О проекте','View project')
        action=L.root+(f'/photo/?group={p["group"]}&shot={slug}' if photo else f'/projects/{slug}/')
        hidden=' hidden' if i else ''
        kind='picture' if photo else 'digital'
        expand=(f'<a class="enlarge round" href="/{p["original"]}" data-expand aria-label="{t("Показать целиком","Show full photo")}">{icon("expand")}</a>' if photo else '')
        go=f'<a href="{action}" class="action">{label}{icon("next")}</a>'
        visual=media(p,p["alt"][L.lang] if photo else "")
        if i==0:visual=visual.replace('<img ','<img fetchpriority="high" ')
        slides+=f"""
 <article class="slide {kind} s-{slug}" data-id="{slug}"{hidden}>
   <div class="visual">{visual}</div>{expand}
   <div class="subject"><div class="kicker">{branch}<i></i>{esc(tag)}</div>
   <h2>{title}</h2>{go}</div>
 </article>"""
        thumbs+=f"""<button class="thumb" type="button" aria-pressed="{'false' if i else 'true'}" data-slide="{i}">
  <span class="mini">{media(p)}</span><span class="thumb-title">{title}</span></button>"""
    body=f"""
<main id="main" class="showcase">
 <h1 class="visually-hidden">{L.author} · {t('Фотография и разработка','Photography and software')}</h1>
 <nav class="quick-sections" aria-label="{t("Направления","Sections")}">
   <a href="{L.root}/photo/">{icon('photo')}{t('Фотография','Photography')}</a>
   <a href="{L.root}/programming/">{icon('code')}{t('Разработка','Development')}</a>
 </nav>
 <section class="stage" aria-label="{t('Избранное','Selected work')}">
 <div class="overline"><span></span>{t("Избранное","Selected work")}</div>
 <div class="slides" aria-live="polite">{slides}</div>
 <div class="arrows">
  <span class="position"><strong id="active-slide">01</strong><span class="progress"></span>{len(FEATURED):02}</span>
  {button('back-slide',t('Назад','Previous'),'prev','class="round"')}{button('next-slide',t('Далее','Next'),'next','class="round"')}
 </div>
 </section>
 <div class="filmstrip" aria-label="{t('Выбор работы','Choose work')}" role="group">{thumbs}</div>
 <noscript><a href="{L.root}/photo/">Satelite →</a> · <a href="{L.root}/programming/">Lastie →</a></noscript>
</main>
<dialog id="full-photo"><img alt=""><button aria-label="{t('Закрыть','Close')}">{icon('close')}</button></dialog>
<script defer src="/art.js"></script><script defer src="/showcase.js?v=2"></script>"""
    publish(L,'/', L.author+t(' — фотограф и разработчик из Уфы',' — photographer and developer in Ufa'),
        t('Портфолио Михаила Бедрина из Уфы. В Satelite собраны фотографии города и природы Башкортостана. В Lastie можно запустить приложения и посмотреть код.','Explore Ufa and Bashkortostan through Mikhail Bedrin’s photographs as Satelite. Try his graphics and game tools as Lastie and browse the source code.'),PHOTOS[0]['src'],body,'home')

def gallery(L):
    t=L.t
    items=''
    for i,p in enumerate(PHOTOS):
        title=esc(p['title'][L.lang])
        items+=f"""
  <figure data-group="{p['group']}" class="frame f-{p['id']}">
   <a class="print" href="/{p['original']}" data-photo="{p['id']}" aria-label="{t('Увеличить','Enlarge')} · {title}" target="_blank" rel="noopener">
    <img src="/{p['src']}" width="{p['width']}" height="{p['height']}" style="object-position:{p['position']}" alt="{esc(p['alt'][L.lang])}" loading="{'eager' if i<3 else 'lazy'}">
    <span class="missing">{t('Открыть оригинал','View original')}</span><span class="print-open">{icon('expand')}</span>
   </a>
   <figcaption><span><b aria-hidden="true">{i+1:02}</b><span data-caption>{title}</span></span><small>{L.group(p['group'])}</small><p>{esc(p['note'][L.lang])}</p></figcaption>
  </figure>"""
    body=f"""
<main id="main" class="gallery">
 <header class="imprint">
   {arc()}
   <div class="engraving">{hand()}</div>
   <h1><span class="visually-hidden">Satelite · {t('Фотографии Михаила Бедрина','Photography by Mikhail Bedrin')}</span>{signature()}</h1>
   <div class="engraving">{hand()}</div>
 </header>
 <div class="mobile-byline"><span>{L.author}</span><i></i><span>{t("Фотограф, Уфа","Photographer, Ufa")}</span></div>
 <div class="filters">
 <div class="choices">{choices(L,'photo')}</div>
 <div class="views" hidden>
   <button id="paper" hidden type="button" aria-label="{t('Светлый фон','Light background')}" aria-pressed="false">
    <svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17Z" fill="currentColor" stroke="none"/></svg>
   </button>
   <i aria-hidden="true"></i>{button("grid",t("Сетка","Grid"),"grid",'data-mode="grid" aria-pressed="true"')}{button("feed",t("Лента","Feed"),"feed",'data-mode="feed" aria-pressed="false"')}</div>
 </div>
 <section class="prints" aria-label="{t('Фотографии','Photographs')}">{items}</section>
 {footer(L)}
</main>
<dialog id="photo-viewer" aria-labelledby="viewer-title">
 <div class="viewer-tools"><span class="viewer-brand">{signature()}</span><span id="viewer-counter"></span>{button('viewer-close',t('Закрыть','Close'),'close','autofocus')}</div>
 <div class="viewer-stage">
   {button('viewer-prev',t('Предыдущий кадр','Previous photo'),'prev')}
   <img id="viewer-image" alt=""><p hidden>{t('Кадр не загрузился','Photo unavailable')}</p>
   {button('viewer-next',t('Следующий кадр','Next photo'),'next')}
 </div>
 <div class="viewer-tools"><span id="viewer-title" aria-live="polite"></span><a id="viewer-original" target="_blank" rel="noopener">{t('Оригинал','Original')} {ARROW}</a></div>
</dialog><script defer src="/gallery.js?v=6"></script>"""
    publish(L,'/photo/',t('Фотограф в Уфе — Михаил Бедрин | Satelite','Ufa photographer — Mikhail Bedrin | Satelite'),
       t('Авторская галерея Михаила Бедрина. Белка и ёж крупным планом, зимние огни Уфы и детали леса в Башкортостане. Откройте серию или посмотрите снимки в ленте.','Wildlife close-ups, winter lights in Ufa and the forests of Bashkortostan. Browse Mikhail Bedrin’s photographs by series or view the full collection.'),PHOTOS[0]['src'],body,'photo')

def choices(L,kind):
    groups=['animals','city','woods'] if kind=='photo' else ['web','research']
    parts=[('all', L.t('Все кадры','All photos') if kind=='photo' else L.t('Все проекты','All projects'))]
    parts.extend((g, L.group(g) if g!='research' else L.t('Инженерия','Engineering')) for g in groups)
    if kind=='photo':
        short={'all':L.t('Все','All'),'woods':L.t('Лес','Forest')}
        parts=[(key, f'<span class="long-label">{title}</span><span class="short-label">{short[key]}</span>' if key in short else title) for key,title in parts]
    return ''.join(f'<a href="{L.root}/{kind}/{"" if g=="all" else "?group="+g}" data-group="{g}">{label}</a>' for g,label in parts)

def footer(L):
    return f'<footer><span>© {L.author} · 2026</span><button type="button" data-about>{L.t("Контакты","Contact")} {ARROW}</button></footer>'

def projects(L):
    t=L.t
    cards=''
    for i,p in enumerate(PROJECTS):
        web=p['group']=='web'
        url=L.root+'/projects/'+p['id']+'/'
        label=t('Запустить','Launch') if web else t('Исходники','Source')
        launch=(f'<a class="launch" data-launch href="/{p["repo"]}/">{icon("play")}{label}</a>' if web else
                f'<a class="launch" href="{source(p)}" target="_blank" rel="noopener">{icon("github")}{label}</a>')
        cards+=f"""
 <article class="project {'demo' if web else 'research'}" data-group="{p['group']}" data-id="{p['id']}">
   <a class="poster" href="{url}" aria-label="{p['name']}">{media(p)}</a>
   <div class="project-copy">
    <div class="kicker">{esc(p['category'][L.lang])}</div>
    <h2><a href="{url}">{p['name']}</a></h2>
    <p>{esc(p['summary'][L.lang])}</p>
    <div class="actions">{launch}<a class="details" href="{url}">{t('О проекте','Details')}{icon('next')}</a></div>
   </div>
 </article>"""
    body=f"""
<main id="main" class="studio">
 <div class="studio-head">
 <h1>{LOGO}Lastie<span class="visually-hidden"> · {t('Проекты Михаила Бедрина','Software by Mikhail Bedrin')}</span></h1>
 <p>{t('Пишу инструменты для графики и игр. Исследую физику материалов и поиск по документам.','I make graphics and game tools, explore material physics and build document search.')}</p>
 <a class="git" href="{GITHUB}" target="_blank" rel="noopener">{icon('github')} GitHub{ARROW}</a>
 </div>
 <section id="web-lab" aria-label="{t('Работы','Work')}">
 <div class="filters"><div class="choices">{choices(L,'programming')}</div><span id="total" aria-live="polite">{len(PROJECTS):02}</span></div>
 <div class="project-grid">{cards}</div>
 </section>{footer(L)}
</main>
<dialog id="preview" aria-labelledby="preview-title">
 <div class="preview-tools">
   {button('leave',t('Закрыть','Close'),'close','autofocus')}
   <select id="demo-list" aria-label="{t('Выбрать проект','Choose project')}"></select>
   <span id="preview-title" class="visually-hidden"></span>
   <button aria-pressed="false" id="phone">{t('Телефон','Phone')}</button>
   <button id="refresh" aria-label="{t('Перезагрузить','Reload')}">↻</button>
   {button('expand',t('Во весь экран','Full screen'),'expand')}
   <a id="open-app" target="_blank" rel="noopener">{t('Открыть','Open')} {ARROW}</a>
 </div>
 <div class="preview-body"></div>
</dialog>
<script defer src="/art.js"></script><script defer src="/web-lab.js?v=4"></script>"""
    publish(L,'/programming/',t('Михаил Бедрин — проекты разработчика из Уфы | Lastie','Mikhail Bedrin — software projects in Ufa | Lastie'),
       t('Михаил Бедрин, разработчик из Уфы. Попробуйте генератор уровней, редактор спрайтов и 3D-рельефов. Изучите код симуляции на Rust и поиска на Android.','Try a dungeon generator, sprite editor and 3D relief tool by Ufa developer Mikhail Bedrin. Explore his Rust simulation and offline Android search projects.'),'projects/img/photo-terrain.webp',body,'programming')

def case(L,p,i):
    t=L.t
    web=p['group']=='web'
    path='/projects/'+p['id']+'/'
    root=L.root+'/programming/'
    previous=PROJECTS[i-1]
    following=PROJECTS[(i+1)%len(PROJECTS)]
    tags=''.join(f'<span>{esc(s)}</span>' for s in p['stack'])
    details=''.join(f'<div><h2>{title}</h2><p>{esc(p[k][L.lang])}</p></div>' for k,title in [
      ('body',t('Как устроено','How it works')),('result',t('Результат','Result')),('limit',t('Ограничения','Limits'))])
    run=''
    if web:
        run=f'<a class="launch" href="/{p["repo"]}/">{icon("play")}{t("Запустить","Launch")}</a>'
        exhibit=f'<a href="/{p["repo"]}/"><img width="1380" height="900" loading="lazy" decoding="async" src="/projects/img/{p["id"]}.webp" alt="{t("Интерфейс","Interface")} · {p["name"]}"></a>'
    elif p['id']=='voxel-physics':
        exhibit=f'<figure><img src="/voxel-capture.gif" alt="{t("Запись эксперимента","Experiment recording")}"><figcaption>{t("Запись раннего эксперимента со столкновением двух объектов","A recording of an early contact experiment")}</figcaption></figure>'
    else:
        steps=[('01',t('Импорт','Import'),'PDF, TXT, Markdown'),('02',t('Распознавание и индекс','OCR and indexing'),'Tesseract · SQLite'),('03',t('Поиск фрагментов','Retrieval'),t('Текст и ссылки на страницы','Text and page references')),('04',t('Ответ по запросу','Optional generation'),'Qwen2.5 · llama.cpp')]
        exhibit='<ol class="pipeline">'+''.join(f'<li><span>{n}</span><strong>{a}</strong><p>{b}</p></li>' for n,a,b in steps)+'</ol>'
    back=t('Все проекты','All projects')
    body=f"""
<main class="case" id="main">
 <div class="case-top"><a href="{root}">{icon('prev')}{back}</a><span>{i+1:02} / {len(PROJECTS):02}</span></div>
 <section class="case-hero">
   <div class="case-copy">
    <div class="kicker">{p['category'][L.lang]}</div><h1>{p['name']}</h1>
    <p>{esc(p['summary'][L.lang])}</p><div class="tags">{tags}</div>
    <div class="actions">{run}<a href="{source(p)}" target="_blank" rel="noopener" class="details">GitHub {ARROW}</a></div>
   </div>
   <div class="case-art">{media(p)}</div>
 </section>
 <section class="case-content"><div class="reading">{details}</div><div class="exhibit">{exhibit}</div></section>
 <nav class="adjacent" aria-label="{t('Другие проекты','Other projects')}">
  <a href="{L.root}/projects/{previous['id']}/">{icon('prev')}{previous['name']}</a>
  <a href="{L.root}/projects/{following['id']}/">{following['name']}{icon('next')}</a>
 </nav>{footer(L)}
</main><script defer src="/art.js"></script>"""
    title,description=case_copy(L,p)
    publish(L,path,title,description,cover(p),body,'programming',p)

def main():
    URLS.clear()
    write('satelite.svg',icon_file())
    write('favicon.svg',icon_file())
    for lang in ['ru','en']:
        L=Layout(lang,PHOTOS,PROJECTS)
        home(L)
        gallery(L)
        projects(L)
        for i,p in enumerate(PROJECTS):
            case(L,p,i)
        for repo in UNLISTED:
            url=f'/{repo}/'
            if L.en and repo in ('tonal','Exposure-Lab'):url+='?lang=en'
            write(f'{L.root}/projects/{repo.lower()}/index.html'.lstrip('/'),f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>{repo}</title><link rel="canonical" href="{SITE}/{repo}/">
<meta http-equiv="refresh" content="0;url={url}"></head>
<body><a href="{url}">{repo}</a></body></html>""")
    rows=[]
    for url,base in URLS:
        links=''.join(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{SITE}{prefix}{base}"/>' for lang,prefix in [('ru',''),('en','/en'),('x-default','')])
        media=''.join(f'<image:image><image:loc>{SITE}/{src}</image:loc></image:image>' for src in sitemap_images(base,PHOTOS,PROJECTS))
        rows.append(f'<url><loc>{SITE}{url}</loc>{links}{media}</url>')
    rows.extend(f'<url><loc>{SITE}/{p["repo"]}/</loc></url>' for p in PROJECTS if p['group']=='web')
    write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+'\n'.join(rows)+'\n</urlset>')

if __name__=='__main__':
    main()
