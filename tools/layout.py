"""Common navigation, metadata, icons and project illustrations."""
from html import escape as esc
import json
from project_content import GROUPS
from satelite import signature, hand, clock, emblem

from seo import SITE, GITHUB, preview, structured

ICONS = {
    'next':'M4 12h16m-7-7 7 7-7 7','prev':'M20 12H4m7-7-7 7 7 7','out':'M5 19 19 5M6 5h13v13',
    'expand':'M4 10V4h6M14 4h6v6M20 14v6h-6M10 20H4v-6',
    'close':'M5 5l14 14m0-14L5 19','play':'M6 4l13 8-13 8Z',
    'menu':'M2 8h20M2 16h20', 'back':'M19 12H4m6-6-6 6 6 6',
    'grid':'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
    'feed':'M3 3h18v7H3zM3 14h18v7H3z',
    'photo':'M2 7h5l2-3h6l2 3h5v13H2zM16 13a4 4 0 1 1-8 0 4 4 0 1 1 8 0',
    'code':'M7 6l-6 6 6 6M17 6l6 6-6 6M14 3l-4 18',
    'pin':'M19 10c0 5-7 12-7 12S5 15 5 10a7 7 0 1 1 14 0M14.4 10a2.4 2.4 0 1 1-4.8 0 2.4 2.4 0 1 1 4.8 0',
    'telegram':'M2 11 22 3l-4 18-7-5-4 3v-6l11-7L9 14l2 2',
    'github':'M9 22v-3c-3.1.9-4-1.1-4-1.1-.6-1.6-1.6-2-1.6-2M15 22v-3.7c0-1-.3-1.6-.7-2 3.2-.4 6.7-1.6 6.7-7a5.6 5.6 0 0 0-1.5-3.9c.2-.5.7-1.9-.2-3.9 0 0-1.2-.4-4.1 1.5a15 15 0 0 0-6.4 0c-2.9-1.9-4.1-1.5-4.1-1.5-.9 2-.4 3.4-.2 3.9A5.6 5.6 0 0 0 3 9.3c0 5.4 3.5 6.6 6.7 7-.4.4-.7 1-.7 2v1.5',
}
def icon(key):
    return f'<svg class="icon {key}" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[key]}"/></svg>'
ARROW = icon("out")
LOGO = '<img data-lastie class="monogram" src="/lastie.svg" width="102" height="116" alt="" aria-hidden="true">'
def button(id,label,symbol,attrs=''):
    return f'<button type="button" id="{id}" aria-label="{label}" title="{label}" {attrs}>{icon(symbol)}</button>'

def art(p):
    slug=p["id"]
    if slug=='photo-terrain':
        return '<canvas data-terrain width="960" height="620"></canvas>'
    if slug=='levelseed':
        return '<div class="game-map"><img src="/projects/art/game.png" alt=""></div>'
    if slug=='pixel-animation-studio':
        return '<div class="sprites"><i></i><i></i><i></i></div>'
    if slug=='voxel-physics':
        return '<canvas data-lattice width="960" height="620"></canvas>'
    return """<div class="books"><div></div><div></div><div></div><div><span>PDF</span>
      <svg viewBox="0 0 100 80" fill="none" stroke="currentColor" stroke-width="4"><path d="M5 7h85M5 23h85M5 39h48M5 55h40M5 71h39"/></svg></div>
      <svg class="lens" viewBox="0 0 100 100" fill="#befbdf61" stroke="#e2fff9" stroke-width="10"><circle cx="40" cy="40" r="32"/><path d="m63 63 31 31" stroke-linecap="round"/></svg></div>"""

class Layout:
    def __init__(self,lang,photos,projects):
        self.photos=photos
        self.projects=projects
        self.lang=lang
        self.en=lang=='en'
        self.root='/en' if self.en else ''
        self.author=self.t('Михаил Бедрин','Mikhail Bedrin')
        self.count={g:sum(x['group']==g for x in photos+projects) for g in GROUPS}
    def t(self,ru,en):
        return en if self.en else ru
    def group(self,g):
        return self.t(*GROUPS[g])
    def head(self,path,title,description,image,dev=False,extra=None):
        t=self.t
        photo=path=='/photo/'
        theme='#101219' if dev else '#201914'
        palette = '' if dev else """<link rel="stylesheet" href="/palette.css?v=1">
<script>try{if(localStorage.getItem('satelite-paper')==='ivory')document.documentElement.dataset.paper='ivory'}catch{}</script>
<script defer src="/palette.js?v=1"></script>"""
        photo_head = '''<link rel="stylesheet" href="/satelite.css?v=2">
<script defer src="/satelite.js?v=2"></script>''' if photo else ''
        url=SITE+self.root+path
        width,height,alt=preview(self,image)
        schema=structured(self,path,title,description,image,extra)
        data=json.dumps(schema,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
        return f"""<!doctype html>
<html lang="{self.lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="google-site-verification" content="L6vS60ta-8FroO0rqeeYn3WgUXNIAtUQ_voy6eboULU">
<meta name="description" content="{esc(description)}">
<meta name="author" content="{self.author}"><meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="{theme}">
<meta name="geo.region" content="RU-BA"><meta name="geo.placename" content="Уфа, Республика Башкортостан">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ru" href="{SITE}{path}"><link rel="alternate" hreflang="en" href="{SITE}/en{path}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
<meta property="og:url" content="{url}"><meta property="og:title" content="{esc(title)}">
<meta property="og:locale" content="{t('ru_RU','en_US')}"><meta property="og:type" content="website">
<meta property="og:description" content="{esc(description)}"><meta property="og:image" content="{SITE}/{image}">
<meta property="og:site_name" content="{self.author} · Satelite &amp; Lastie">
<meta property="og:locale:alternate" content="{t('en_US','ru_RU')}">
<meta property="og:image:type" content="image/webp"><meta property="og:image:alt" content="{esc(alt)}">
<meta property="og:image:width" content="{width}"><meta property="og:image:height" content="{height}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{SITE}/{image}"><meta name="twitter:image:alt" content="{esc(alt)}">
<link rel="icon" href="/{'lastie' if dev else 'satelite'}.svg?v=2" type="image/svg+xml">
<link rel="stylesheet" href="/folio.css?v=6">
<script type="application/ld+json">{data}</script>
<script defer src="/language.js?v=4"></script>{photo_head}{palette}
</head>"""

    def rail(self,path,section):
        t=self.t
        home=self.root+'/'
        alt=('' if self.en else '/en')+path
        language=f'<a class="language-switch" href="{alt}" lang="{t("en","ru")}">{t("EN","RU")}</a>'
        # Only the active discipline supplies a symbol. Its full section page
        # already carries the same mark in the title, so the byline stays plain.
        if section=='home':
            symbol=f'<span class="active-mark">{emblem()}{LOGO}</span>'
        elif section=='programming' and path!='/programming/':
            symbol=LOGO
        else:
            symbol=''
        brand=f'<a class="brand" href="{home}">{symbol}<span>{self.author.replace(" ","<br>")}</span></a>'
        photo=section=='photo'
        mobile_brand=brand.replace("<br>", " ")
        identity=f'<p>{t("Фотограф и разработчик","Photographer and developer")}</p>'
        location=f'<div class="location">{icon("pin")} {t("Уфа","Ufa")}<span>·</span><time data-time></time></div>'
        timepiece=''
        if photo:
            mobile_brand=f'<a class="brand" href="{home}" aria-label="{t("Satelite · Главная","Satelite · Home")}">{signature()}</a>'
            identity=f'<p>{t("Фотограф","Photographer")}<i></i>{t("Башкортостан","Bashkortostan")}</p>'
            location=''
            timepiece=f'<div class="watch">{clock()}<div>{t("Уфа","Ufa")}<i></i><time data-time></time></div></div>'
        def block(name,title,groups):
            href=home+name+'/'
            items=''.join(f'<a href="{href}?group={g}" data-section="{g}"><span>{self.group(g)}</span><small>{self.count[g]:02}</small></a>' for g in groups)
            current=' aria-current="page"' if section==name else ''
            if photo and name=='programming':
                return f'<div class="chapter"><a class="chapter-head" href="{href}">{title}{icon("next")}</a></div>'
            if photo:
                return f'<div class="chapter"><a class="chapter-head" href="{href}"{current}>{title}{hand()}</a><div class="topics">{items}</div></div>'
            return f'<div class="chapter"><a class="chapter-head" href="{href}"{current}>{title}{icon("next")}</a><div class="topics">{items}</div></div>'
        contact='MainBurns' if section=='programming' else 'satelitus'
        ishome=' aria-current="page"' if section=='home' else ''
        return f"""
<a href="#main" class="skip">{t('К содержимому','Skip to content')}</a>
<header class="mobile-head">{mobile_brand}<span>{language}{button("menu-open",t("Меню","Menu"),"menu",'aria-controls="rail" aria-expanded="false"')}</span></header>
<div id="shade" hidden></div>
<aside id="rail" class="rail" aria-label="{t('Навигация','Navigation')}">
 <div class="identity">{brand}{button("menu-close",t("Закрыть","Close"),"close")}
 {identity}{location}</div>
 <nav class="sections">
  <a class="overview-link" href="{home}"{ishome}>{t('Избранное','Selected work')}</a>
  {block("photo",t("Фотография","Photography"),["animals","city","woods"])}
  {block("programming",t("Разработка","Development"),["web","research"])}
 </nav>{timepiece}
 <div class="rail-end">
  <button type="button" class="about-button" data-about>{t('Обо мне и контакты','About and contact')}{ARROW}</button>
  <div class="socials"><a href="https://t.me/{contact}" aria-label="Telegram" target="_blank" rel="noopener">{icon('telegram')}</a>
   <a href="https://vk.ru/satelitus" target="_blank" rel="noopener" aria-label="VK">VK</a>
   <a href="{GITHUB}" target="_blank" rel="noopener" aria-label="GitHub">{icon("github")}</a>
   <a href="https://x.com/Satelituss" target="_blank" rel="noopener" aria-label="X">𝕏</a>
   <div class="langs"><b>{self.lang.upper()}</b><span>/</span>{language}</div>
  </div>
 </div>
</aside>
<dialog id="about" aria-labelledby="about-title">
 {button('close-about',t('Закрыть','Close'),'close')}
 <div class="about-image"></div>
 <div class="about-copy"><h2 id="about-title">{self.author}</h2>
  <p>{t('Живу в Уфе. Под именем Satelite снимаю город, животных и леса Башкортостана. Как Lastie пишу приложения и инструменты для работы с графикой.','I live in Ufa. As Satelite I photograph the city, animals and the forests of Bashkortostan. As Lastie I build applications and graphics tools.')}</p>
  <a href="https://t.me/satelitus" target="_blank" rel="noopener">{t('Обсудить съёмку','Discuss a shoot')} <span>@satelitus {ARROW}</span></a>
  <a href="https://t.me/MainBurns" target="_blank" rel="noopener">{t('Обсудить разработку','Discuss a project')} <span>@MainBurns {ARROW}</span></a>
 </div>
</dialog>"""
