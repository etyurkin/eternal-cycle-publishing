#!/usr/bin/env python3
"""Build only the audited public gallery and exact approved reader files. No dependencies."""
from pathlib import Path
import argparse,json,shutil,html,hashlib,zipfile,subprocess,datetime
from urllib.parse import quote
from catalog_common import load_catalog
import recommendations
import open_state_readers
ROOT=Path(__file__).resolve().parents[1]
def esc(v):return html.escape(str(v),quote=True)
def safe(root,rel):
 p=Path(rel)
 if p.is_absolute() or '..' in p.parts:raise ValueError('Unsafe path: '+rel)
 result=root/p
 if result.is_symlink() or not result.is_file() or not result.resolve().is_relative_to(root.resolve()):raise ValueError('Missing or unsafe file: '+rel)
 return result

def verify_provenance(source,book):
 cover=book['cover_source'];description=book['description_source'];epub=book['files']['epub']
 if description['epub']!=epub:raise ValueError('Gallery provenance differs from reader EPUB')
 if not description['chapters']:raise ValueError('Missing description provenance')
 kind=cover.get('kind','epub')
 if kind=='epub':
  if cover['epub']!=epub:raise ValueError('Gallery provenance differs from reader EPUB')
 elif kind=='pdf-title-page':
  if cover['pdf']!=book['files']['pdf']:raise ValueError('Cover provenance differs from reader PDF')
  if type(cover['page']) is not int or cover['page']!=1:raise ValueError('PDF cover must use title page 1')
  if hashlib.sha256(safe(source,cover['pdf']).read_bytes()).hexdigest()!=cover['pdf_sha256']:raise ValueError('Cover PDF source hash mismatch')
  if hashlib.sha256(safe(ROOT/'gallery',book['cover']).read_bytes()).hexdigest()!=cover['sha256']:raise ValueError('Cover asset hash mismatch')
  _,rows=load_catalog(source)
  row=next((r for r in rows if (r['book']['id'],r['language'])==(book['id'],book['language'])),None)
  if row is None or row['book'].get('gallery_cover_'+book['language'])!={'path':book['cover'],**cover}:raise ValueError('PDF title-page cover lacks matching catalogue approval')
 else:raise ValueError('Unknown cover source kind')
 with zipfile.ZipFile(safe(source,epub)) as archive:
  if kind=='epub' and (cover['member'] not in archive.namelist() or hashlib.sha256(archive.read(cover['member'])).hexdigest()!=cover['sha256']):raise ValueError('Cover source hash mismatch')
  if any(chapter not in archive.namelist() for chapter in description['chapters']):raise ValueError('Missing description source chapter')

UI={
 'en':dict(hall='English hall',title='Books worth<br>coming back to.',intro='Fairy tales, prose, and notes on technology. Find a story behind a cover. Every PDF is laid out for reading on your phone.',source='Read the source (Markdown)',pdf='Read PDF',epub='EPUB for your reading app',zip=' · ZIP for the file bundle',page='Book page',updated='Last updated',read='Read: ',cover='Cover: ',skip='Skip to books',gallery='Book gallery',lang='Book language',eyebrow='An open book gallery',footer='Evgeniy Tyurkin · Eternal Cycle Publishing',sourcecat='Source catalogue on GitHub',rights='Free downloads do not grant commercial republication rights.',sort='Sort',new='Newest first',old='Oldest first',bytitle='By title',editions='editions',book='Book',reading='Kindred Spirits',bookhall='Book hall'),
 'ru':dict(hall='Русский зал',title='Книги, к которым<br>хочется вернуться.',intro='Сказки, проза и заметки о технологиях. Выберите обложку и найдите свою историю. Все PDF подготовлены для чтения с телефона.',source='Читать исходник (Markdown)',pdf='Читать PDF',epub='EPUB — для приложения-читалки',zip=' · ZIP — комплект файлов',page='Страница книги',updated='Обновлено',read='Читать: ',cover='Обложка: ',skip='К книгам',gallery='Книжная галерея',lang='Язык книг',eyebrow='Открытая книжная галерея',footer='Евгений Тюркин · Вечный цикл',sourcecat='Исходный каталог на GitHub',rights='Бесплатное скачивание не означает разрешения на коммерческое переиздание.',sort='Сортировка',new='Сначала новые',old='Сначала старые',bytitle='По названию',editions='изданий',book='Книга',reading='Единомышленники',bookhall='Книжный зал'),
 'fr':dict(hall='Salle française',title='Des livres auxquels<br>on revient.',intro='Contes, prose et notes sur la technologie. Éditions françaises gratuites, en source ouverte : lisez le Markdown, corrigez, proposez.',source='Lire la source (Markdown)',pdf='Lire le PDF',epub='EPUB pour votre liseuse',zip=' · ZIP — ensemble de fichiers',page='Page du livre',updated='Mis à jour',read='Lire : ',cover='Couverture : ',skip='Aller aux livres',gallery='Galerie de livres',lang='Langue des livres',eyebrow='Une galerie de livres ouverte',footer='Evgeniy Tyurkin · Éditions Boucle Éternelle',sourcecat='Catalogue source sur GitHub',rights='Le téléchargement gratuit ne donne pas le droit de réédition commerciale.',sort='Tri',new="Les plus récents d'abord",old="Les plus anciens d'abord",bytitle='Par titre',editions='éditions',book='Livre',reading='Kindred Spirits',bookhall='Salle des livres'),
 'es':dict(hall='Sala en español',title='Libros a los que<br>se vuelve.',intro='Cuentos, prosa y notas sobre tecnología. Ediciones en español gratuitas y de código abierto: lee el Markdown, corrige, propone.',source='Leer la fuente (Markdown)',pdf='Leer PDF',epub='EPUB para tu lector',zip=' · ZIP — conjunto de archivos',page='Página del libro',updated='Actualizado',read='Leer: ',cover='Portada: ',skip='Ir a los libros',gallery='Galería de libros',lang='Idioma de los libros',eyebrow='Una galería de libros abierta',footer='Evgeniy Tyurkin · Editorial Ciclo Eterno',sourcecat='Catálogo fuente en GitHub',rights='La descarga gratuita no concede derechos de reedición comercial.',sort='Orden',new='Primero los nuevos',old='Primero los antiguos',bytitle='Por título',editions='ediciones',book='Libro',reading='Kindred Spirits',bookhall='Sala de libros')}
def open_state_cards():
 """Open State is published from Markdown source, not a reader edition."""
 base='https://github.com/etyurkin/eternal-cycle-publishing/blob/main/books/ideas/open-state/'
 return [
  {'id':'open-state','language':'en','title':'Open State','note':'Essays & ideas',
   'description':'The state as a living organism: live as you wish within the boundaries of others, with a right to the internet and your own AI.',
   'cover':'','files':{'pdf':'downloads/open-state/Open_State_EN.pdf','epub':'downloads/open-state/Open_State_EN.epub'},'source_only':True,'source_url':base+'Open_State_EN.md',
   'source_path':'books/ideas/open-state/Open_State_EN.md'},
  {'id':'open-state','language':'ru','title':'Открытое Государство','note':'Эссе и идеи',
   'description':'Государство как живой организм: живи как хочешь в границах других, с правом на интернет и собственный ИИ.',
   'cover':'','files':{'pdf':'downloads/open-state/Open_State_RU.pdf','epub':'downloads/open-state/Open_State_RU.epub'},'source_only':True,'source_url':base+'Open_State_RU.md',
   'source_path':'books/ideas/open-state/Open_State_RU.md'},
  {'id':'open-state','language':'fr','title':'État Ouvert','note':'Essais et idées',
   'description':"L'État comme organisme vivant : vivez comme vous voulez dans les limites des autres, avec un droit à internet et à votre propre IA.",
   'cover':'','files':{'pdf':'downloads/open-state/Open_State_FR.pdf','epub':'downloads/open-state/Open_State_FR.epub'},'source_only':True,'source_url':base+'Open_State_FR.md',
   'source_path':'books/ideas/open-state/Open_State_FR.md'},
  {'id':'open-state','language':'es','title':'Estado Abierto','note':'Ensayos e ideas',
   'description':'El Estado como organismo vivo: vive como quieras dentro de los límites de los demás, con derecho a internet y a tu propia IA.',
   'cover':'','files':{'pdf':'downloads/open-state/Open_State_ES.pdf','epub':'downloads/open-state/Open_State_ES.epub'},'source_only':True,'source_url':base+'Open_State_ES.md',
   'source_path':'books/ideas/open-state/Open_State_ES.md'}]
def source_cards(catalog):
 """FR/ES parallel originals are published from Markdown source, like Open State."""
 base='https://github.com/etyurkin/eternal-cycle-publishing/blob/main/'
 cards=open_state_cards()
 for book in catalog['books']:
  for lang in ('fr','es'):
   if 'title_'+lang not in book:continue
   rel=f"sources/{book['id']}/book_{lang}.md"
   cards.append({'id':book['id'],'language':lang,'title':book['title_'+lang],
    'note':book.get('note_'+lang,''),'description':book['title_'+lang]+' — '+book.get('note_'+lang,''),
    'cover':'','files':{},'source_only':True,'source_url':base+rel,'source_path':rel})
 return cards

_history_ready=set()
def ensure_full_history(source):
 # CI checkouts are shallow (fetch-depth=1): git log then reports the HEAD
 # date for every path, so all books look updated on the same day and date
 # sorting does nothing. Fetch the rest of the history once, best effort.
 key=str(source)
 if key in _history_ready:return
 _history_ready.add(key)
 try:
  shallow=subprocess.run(['git','-C',key,'rev-parse','--is-shallow-repository'],
                         capture_output=True,text=True,timeout=30).stdout.strip()
  if shallow=='true':
   subprocess.run(['git','-C',key,'fetch','--unshallow','--quiet'],
                  capture_output=True,text=True,timeout=300)
 except Exception:pass

def last_modified(source,b):
 paths=list(b.get('files',{}).values())
 md_source=f"sources/{b['id']}/book_{b['language']}.md"
 if b.get('source_path'):paths.append(b['source_path'])
 ensure_full_history(source)
 def git_date(extra,query):
  try:
   out=subprocess.run(['git','-C',str(source),'log','-1','--format=%ct']+extra+['--']+query,
                      capture_output=True,text=True,timeout=30).stdout.strip()
   return int(out) if out else None
  except Exception:return None
 # The MD source counts only when edited after its import: the 1 Jan 2027
 # bulk import of every catalog source is not a book update and must not
 # outrank a real change (Open State chapter 23, same day, earlier hour).
 stamps=[s for s in (git_date([],paths) if paths else None,
                     git_date(['--diff-filter=M'],[md_source])) if s]
 if not stamps: # source-only book never edited: its addition is the date
  stamp=git_date([],[md_source])
  stamps=[stamp] if stamp else []
 if stamps:
  return datetime.datetime.fromtimestamp(max(stamps),datetime.timezone.utc).isoformat(timespec='seconds')
 dates=[]
 for rel in paths+[md_source]:
  f=Path(source)/rel
  if f.is_file():dates.append(datetime.datetime.fromtimestamp(f.stat().st_mtime,datetime.timezone.utc).isoformat(timespec='seconds'))
 return max(dates) if dates else ''

def book_page(b):
 import re
 if not re.fullmatch(r'[a-zA-Z0-9_-]+',b['id']) or b['language'] not in ('en','ru','fr','es'):raise ValueError('Unsafe book page')
 return 'editions/'+b['id']+'/'+b['language']+'/index.html'

def render(lang,books,source,base,detail=None,reading=None):
 ru=lang=='ru';ui=UI[lang];label=ui['hall'];title=ui['title'];intro=ui['intro']
 cards=[]
 lang_books=sorted([b for b in books if b['language']==lang],key=lambda b:b.get('updated',''),reverse=True)
 for i,b in enumerate(lang_books,1):
  links=[]
  if b.get('source_only'):
   links.append(f'<a href="{esc(b["source_url"])}">{ui['source']}</a>')
  for ext,path in b['files'].items():
   size=b.get('file_sizes',{}).get(ext)
   if not size:
    try:size=safe(source,path).stat().st_size/1024/1024
    except ValueError:size=0.0  # generated reader, size set during build()
   name=ui['pdf'] if ext=='pdf' else ext.upper()
   links.append(f'<a href="{esc(base+quote(path))}"'+(' download' if ext!='pdf' else '')+f' aria-label="{esc(name+": "+b["title"])}">{name}<small>{size:.1f} MB</small></a>')
  format_note=ui['epub']
  if 'zip' in b['files']:format_note+=ui['zip']
  page_url=base+book_page(b).removesuffix('index.html')
  cover_url=(base+quote(b['files']['pdf']) if b.get('files') else b['source_url']) if detail else page_url
  more='' if detail else f'<p><a href="{esc(page_url)}">{ui['page']}</a></p>'
  updated_line=f'<p class="book-updated">{ui['updated']}: <time datetime="{esc(b.get("updated",""))}">{esc(b.get("updated","")[:10])}</time></p>' if b.get('updated') else ''
  cards.append(f'''<article class="book" id="{esc(b['id'])}" data-updated="{esc(b.get('updated',''))}" data-title="{esc(b['title'])}"><figure class="frame"><a href="{esc(cover_url)}" aria-label="{esc(ui['read']+b['title'])}">{f'<img src="{esc(base+b["cover"])}" alt="{esc(ui['cover']+b["title"])}" width="660" height="990" loading="lazy" decoding="async">' if b.get('cover') else f'<span class="cover-text">{esc(b["title"])}</span>'}</a></figure><div><p class="index">{i:02d} / {esc(b['note'])}</p><h3>{esc(b['title'])}</h3><p class="description">{esc(b['description'])}</p><div class="downloads">{''.join(links)}</div>{updated_line}<p class="format-note">{format_note}</p>{more}</div></article>''')
 hall_paths={'en':'','ru':'ru/','fr':'fr/','es':'es/'}
 canonical=base+book_page(detail).removesuffix('index.html') if detail else base+hall_paths[lang]
 if detail:
  intro=detail['description'];title=esc(detail['title']);label=ui['book']
 language_paths=hall_paths
 reading_label=ui['reading']
 reading_path=base+recommendations.PATHS.get(lang,'recommended/')
 if reading is not None:
  language_paths=recommendations.PATHS
  canonical=reading_path;title=reading_label
  intro=('Художественная и техническая литература, которую мы рекомендуем.' if ru
         else 'Recommended reading: fiction and technical books worth exploring.')
  collection=recommendations.render(lang,reading)
 else:
  sort_label=ui['sort']
  sort_opts=(f'<label class="sort">{sort_label}: <select id="book-sort" aria-label="{sort_label}">'
   f'<option value="updated-desc">{ui['new']}</option>'
   f'<option value="updated-asc">{ui['old']}</option>'
   f'<option value="title">{ui['bytitle']}</option></select></label>'
   '<script>document.getElementById("book-sort").addEventListener("change",function(){'
   'var c=document.getElementById("collection"),cards=[].slice.call(c.querySelectorAll("article.book")),v=this.value;'
   'cards.sort(function(a,b){return v==="title"?a.dataset.title.localeCompare(b.dataset.title)'
   ':v==="updated-asc"?(a.dataset.updated||"").localeCompare(b.dataset.updated||"")'
   ':(b.dataset.updated||"").localeCompare(a.dataset.updated||"")});'
   'cards.forEach(function(x){c.appendChild(x)})});</script>')
  collection=f'<div class="hall-bar"><h2 id="hall-title">{label}</h2><span class="count">{len(cards)} {ui['editions']} · PDF / EPUB / ZIP</span>{sort_opts}</div>{"".join(cards)}'
 page_title=esc(detail['title']) if detail else title if reading is not None else label
 reading_nav=(f'<a href="{base+hall_paths[lang]}">{ui['bookhall']}</a>'
              if reading is not None else f'<a href="{reading_path}">{reading_label}</a>')
 return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{esc(intro)}"><meta name="theme-color" content="#f7f0e5"><title>{page_title} · Eternal Cycle Publishing</title><link rel="stylesheet" href="{base}assets/gallery.css"><link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="en" href="{base+language_paths["en"]}"><link rel="alternate" hreflang="ru" href="{base+language_paths["ru"]}"><link rel="alternate" hreflang="fr" href="{base+hall_paths["fr"]}"><link rel="alternate" hreflang="es" href="{base+hall_paths["es"]}"><link rel="alternate" hreflang="x-default" href="{base+language_paths["en"]}"></head><body><a class="skip" href="#collection">{ui['skip']}</a><header><div class="shell masthead"><a class="brand" href="{base}"><span>Eternal Cycle Publishing</span><small>{ui['gallery']}</small></a><nav aria-label="{ui['lang']}"><a href="{base+hall_paths["en"]}" lang="en" {'aria-current="page"' if lang=='en' else ''}>English</a><a href="{base+hall_paths["ru"]}" lang="ru" {'aria-current="page"' if lang=='ru' else ''}>Русский</a><a href="{base+hall_paths["fr"]}" lang="fr" {'aria-current="page"' if lang=='fr' else ''}>Français</a><a href="{base+hall_paths["es"]}" lang="es" {'aria-current="page"' if lang=='es' else ''}>Español</a>{reading_nav}</nav></div></header><main class="shell"><section class="intro"><div class="eyebrow">{ui['eyebrow']} · 2026</div><h1>{title}</h1><p>{intro}</p></section><div id="collection">{collection}</div></main><footer><div class="shell"><span>© 2026 {ui['footer']}</span><a href="https://github.com/etyurkin/eternal-cycle-publishing">{ui['sourcecat']}</a></div><div class="shell rights">{ui['rights']}</div></footer></body></html>'''

def build(source,output,base):
 source=source.resolve()
 if any(p.is_symlink() for p in (output,*output.parents)):raise ValueError('Symlink output directory')
 output=output.resolve()
 if not base.startswith('/') or not base.endswith('/') or '..' in base or any(x in base for x in ('"',"'",'<','>','?','#','\\')):raise ValueError('Base must be a safe absolute URL path ending in /')
 if output==source or source.is_relative_to(output) or output.is_relative_to(source/'books'):raise ValueError('Unsafe output directory')
 books=json.loads((ROOT/'gallery/books.json').read_text());catalog,selected=load_catalog(source);approved={b['id']:b for b in catalog['books']};latest={(r['book']['id'],r['language']):r for r in selected}
 if not books:raise ValueError('Empty gallery scope')
 pairs=set();copies={'assets/gallery.css':ROOT/'gallery/assets/gallery.css'}
 for b in books:
  pair=(b['id'],b['language'])
  if pair in pairs:raise ValueError('Duplicate gallery edition')
  pairs.add(pair)
  if b['id'] not in approved or b['language'] not in ('ru','en'):raise ValueError('Unapproved gallery edition')
  original=approved[b['id']]
  if pair not in latest:raise ValueError('Unapproved gallery edition')
  if b['title']!=original['title_'+b['language']]:raise ValueError('Gallery title differs from catalogue')
  if not b['description'].strip() or set(b['files'])!=({'pdf','epub','zip'} if latest[pair]['archive'] is not None else {'pdf','epub'}):raise ValueError('Incomplete gallery card')
  folder=Path('books')/original['category']
  if original['category']!='children':folder/=original['series']
  folder/=original['id']
  for ext,rel in b['files'].items():
   if Path(rel)!=folder/(original['file_stems'][b['language']]+'.'+ext):raise ValueError('Gallery reader path differs from catalogue')
   copies[rel]=safe(source,rel)
  if not b['cover'].startswith('assets/covers/') or Path(b['cover']).suffix not in ('.jpg','.png'):raise ValueError('Unexpected cover path')
  verify_provenance(source,b)
  copies[b['cover']]=safe(ROOT/'gallery',b['cover'])
 expected_pairs=set(latest)
 for b in books:b['updated']=last_modified(source,b)
 extra=source_cards(catalog)
 for b in extra:b['updated']=last_modified(source,b)
 all_books=books+extra
 if pairs!=expected_pairs:raise ValueError('Gallery must represent every approved language edition')
 reading=recommendations.load(ROOT/'gallery/recommendations.json')
 reading_pages={lang:path+'index.html' for lang,path in recommendations.PATHS.items()}
 generated={path for b in extra if b['id']=='open-state' for path in b['files'].values()}
 expected=set(copies)|generated|set(reading_pages.values())|{'index.html','en/index.html','ru/index.html','fr/index.html','es/index.html','.nojekyll'}|{book_page(b) for b in all_books}
 if output.exists():
  if any(p.is_symlink() for p in output.rglob('*')):raise ValueError('Symlink inside output')
  extras={str(p.relative_to(output)) for p in output.rglob('*') if p.is_file()}-expected
  if extras:raise ValueError('Output contains non-allowlisted files; use a fresh directory: '+str(sorted(extras)))
 for rel,src in copies.items():
  dest=output/rel;dest.parent.mkdir(parents=True,exist_ok=True)
  if dest.is_symlink():raise ValueError('Symlink output')
  shutil.copyfile(src,dest)
 for b in extra:
  if b['id']!='open-state':continue
  pdf,epub=open_state_readers.readers(b['title'],b['language'],safe(source,b['source_path']).read_text(encoding='utf-8'))
  b['file_sizes']={}
  for ext,data in (('pdf',pdf),('epub',epub)):
   dest=output/b['files'][ext];dest.parent.mkdir(parents=True,exist_ok=True)
   if dest.is_symlink():raise ValueError('Symlink output')
   dest.write_bytes(data);b['file_sizes'][ext]=len(data)/1024/1024
 # Retain /en/ as an English alias for previously shared links.
 for lang,rel in [('en','index.html'),('en','en/index.html'),('ru','ru/index.html'),('fr','fr/index.html'),('es','es/index.html')]:
  target=output/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(render(lang,all_books,source,base),encoding='utf-8')
 for b in all_books:
  target=output/book_page(b);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(render(b['language'],[b],source,base,detail=b),encoding='utf-8')
 for lang,rel in reading_pages.items():
  target=output/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(render(lang,[],source,base,reading=reading),encoding='utf-8')
 (output/'.nojekyll').touch()
 print(f'Built {len(books)} editions / {len({b["id"] for b in books})} volumes; {len(expected)} allowlisted files → {output}')
 return expected
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--source',type=Path,default=ROOT);parser.add_argument('--output',type=Path,default=ROOT/'_site');parser.add_argument('--base',default='/eternal-cycle-publishing/');a=parser.parse_args();build(a.source,a.output,a.base)

