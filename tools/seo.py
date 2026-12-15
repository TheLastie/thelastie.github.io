"""Client-independent metadata for the gallery, work index and case studies."""
from project_content import FEATURED

SITE = 'https://lastie-folio.ru'
GITHUB = 'https://github.com/TheLastie'
PERSON = SITE + '/#mikhail-bedrin'
WEBSITE = SITE + '/#website'

# The case pages explain the implementation. The app URLs open the tools.
CASE_COPY = {
    'photo-terrain': (
        ('Как из фотографии получается 3D-рельеф', 'From a photograph to a 3D relief'),
        ('Как Photo Terrain строит карту высот по яркости пикселей и замыкает сетку для печати в STL. Интерактивный пример, ограничения метода и код на JavaScript.',
         'How Photo Terrain turns pixel brightness into a height map and a closed mesh for STL printing. Explore the demo, JavaScript code and limits of the method.')),
    'voxel-physics': (
        ('Модель прочности древесины на Rust', 'Simulating wood strength in Rust'),
        ('Воксельная модель древесины на Rust и wgpu. Михаил Бедрин сравнивает растяжение и сжатие вдоль и поперёк волокон на сетке из тысячи вокселей.',
         'A Rust and wgpu experiment on a thousand-voxel wood sample. Compare tension and compression along and across the grain, with results and source code.')),
    'levelseed': (
        ('Три алгоритма генерации подземелий', 'Three dungeon generation algorithms'),
        ('Как разбиение пространства, клеточный автомат и случайное блуждание строят уровни в LevelSeed. Проверка маршрута в игре и экспорт карты в JSON.',
         'How LevelSeed builds rooms, caves and corridors with BSP, cellular automata and random walks. Test a route in the game and export the map as JSON.')),
    'offlineref': (
        ('Офлайн-поиск по документам на Android', 'Offline document search on Android'),
        ('Поиск по PDF, сканам и заметкам на Android. Как OfflineRef распознаёт текст, индексирует документы в SQLite и показывает источник ответа без сети.',
         'Search PDFs, scans and notes offline on Android. Learn how OfflineRef recognises text, indexes it with SQLite and links each result to its source.')),
    'pixel-animation-studio': (
        ('Как собрать GIF из спрайтов', 'Building GIFs from sprites'),
        ('Как устроен пиксельный редактор на JavaScript. Калька предыдущего кадра, шкала времени, кодирование GIF и экспорт спрайтов с координатами для игры.',
         'Inside a JavaScript sprite editor. Explore onion skinning, timeline controls, GIF encoding and PNG sprite sheets with JSON coordinates for game engines.'))
}

def case_copy(layout, project):
    headings, summaries = CASE_COPY[project['id']]
    return project['name']+' — '+layout.t(*headings)+' | Lastie', layout.t(*summaries)

def cover(p):
    directory='img' if p['group']=='web' else 'art'
    return f"projects/{directory}/{p['id']}.webp"

def preview(layout, image):
    photo=next((x for x in layout.photos if x['src']==image),None)
    if photo:
        return photo['width'],photo['height'],photo['alt'][layout.lang]
    p=next(x for x in layout.projects if cover(x)==image)
    if p['group']=='web':
        return 1380,900,layout.t('Интерфейс приложения ','App interface for ')+p['name']
    return 1304,726,layout.t('Иллюстрация к проекту ','Project illustration for ')+p['name']

def ref(key):
    return {'@id':key}

def trail(entries):
    return {'@type':'BreadcrumbList','itemListElement':[
        {'@type':'ListItem','position':i,'name':label,'item':url}
        for i,(label,url) in enumerate(entries,1)]}

def structured(layout, path, title, description, image, project):
    t,lang=layout.t,layout.lang
    base=SITE+layout.root
    url=base+path
    owner={'@type':'Person','@id':PERSON,'name':layout.author,'alternateName':['Satelite','Lastie'],
        'jobTitle':[t('Фотограф','Photographer'),t('Разработчик','Software developer')],
        'address':{'@type':'PostalAddress','addressLocality':t('Уфа','Ufa'),'addressRegion':t('Республика Башкортостан','Bashkortostan'),'addressCountry':'RU'},
        'url':base+'/','sameAs':[GITHUB,'https://vk.ru/satelitus','https://t.me/satelitus','https://t.me/MainBurns','https://x.com/Satelituss']}
    site={'@type':'WebSite','@id':WEBSITE,'url':SITE+'/','name':layout.author,
          'alternateName':'Satelite & Lastie','inLanguage':['ru','en'],'publisher':ref(PERSON)}
    page={'@type':'WebPage','@id':url+'#page','url':url,'name':title,'description':description,
          'inLanguage':lang,'author':ref(PERSON),'isPartOf':ref(WEBSITE),'image':SITE+'/'+image}
    graph=[owner,site,page]
    crumbs=[(t('Главная','Home'),base+'/')]
    if path=='/':
        page['mainEntity']=ref(PERSON)
        page['relatedLink']=[base+'/photo/',base+'/programming/']
    elif path=='/photo/':
        crumbs.append((t('Фотографии','Photography'),url))
        page['@type']='ImageGallery'
        page['image']=[{'@type':'ImageObject','@id':SITE+'/'+p['src']+'#image',
            'name':p['title'][lang],'caption':p['alt'][lang],'creator':ref(PERSON),
            'creditText':layout.author+' / Satelite','contentUrl':SITE+'/'+p['src'],
            'width':p['width'],'height':p['height']} for p in layout.photos]
    elif path=='/programming/':
        crumbs.append((t('Разработка','Development'),url))
        page['@type']='CollectionPage'
        page['mainEntity']={'@type':'ItemList','numberOfItems':len(layout.projects),'itemListElement':[
            {'@type':'ListItem','position':i,'name':p['name'],'url':base+'/projects/'+p['id']+'/'}
            for i,p in enumerate(layout.projects,1)]}
    elif project:
        crumbs.extend([(t('Разработка','Development'),base+'/programming/'),(project['name'],url)])
        source={'@type':'SoftwareSourceCode','@id':SITE+path+'#code','name':project['name'],
                'codeRepository':GITHUB+'/'+project['repo'],'programmingLanguage':project['stack'][0],
                'image':SITE+'/'+image,'author':ref(PERSON),'description':project['summary'][lang]}
        if project['group']=='web':
            source['targetProduct']={'@type':'WebApplication','@id':SITE+'/'+project['repo']+'/#app',
                                     'url':SITE+'/'+project['repo']+'/','name':project['name']}
        page['mainEntity']=source
    if len(crumbs)>1:
        page['breadcrumb']=trail(crumbs)
    return {'@context':'https://schema.org','@graph':graph}

def sitemap_images(path,photos,projects):
    if path=='/photo/':
        return [p['src'] for p in photos]
    if path=='/':
        return [p['src'] for p in photos if p['id'] in FEATURED]
    if path=='/programming/':
        return []
    return [cover(p) for p in projects if p['group']=='web' and path=='/projects/'+p['id']+'/']
