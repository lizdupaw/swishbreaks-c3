# Builds index.html from template.html (inlines the logo SVG). Assets stay as files in ./assets.
t=open('template.html').read()
open('index.html','w').write(t.replace('LOGO_SVG',open('logo.svgfrag').read()))

# Globe Option B is now the default homepage globe (original kept as globe-a.html)
import runpy;runpy.run_path('build_globe_b.py')

# C3 12/16: inner pages (watch, about, community, learn, join-*) from the client Page Copy doc
runpy.run_path('build_pages.py')

# 12/29 Liz: link previews (text/Slack/social). Image = homepage hero slide 1 cropped to 1200x630 (assets/og.jpg).
# Descriptions are each page's own copy, word for word. Titles = the page title without the internal "Site C3".
import re as _re, html as _h
_SITE='https://swishbreaks-c3.netlify.app'
_D={'index':'We bring people together through entertainment and a shared love of collecting, on every stream and with every pull.',
 'about':'Built by Collectors. For Collectors.',
 'community':'Swish is more than the breaks. It’s a community where the on-air personality knows your favorite team, the chat that goes crazy when a hit comes, and the hobbyist who show up night after night.',
 'learn':'New to breaks or new to Swish? Start here.',
 'watch':'There’s a stream for every type of collector.',
 'join-whatnot':'How to join a Swish break on Whatnot',
 'join-fanatics':'How to join a Swish break on Fanatics Live',
 'join-tiktok':'How to join a Swish break on TikTok'}
for _f,_d in _D.items():
    _p=_f+'.html';_s=open(_p).read()
    if 'property="og:image"' in _s: continue
    _t=_re.search(r'<title>(.*?)</title>',_s).group(1).replace(' Site C3','')
    _u=_SITE+('/' if _f=='index' else '/'+_f)
    _m=('<meta name="description" content="{d}"><meta property="og:type" content="website"><meta property="og:site_name" content="Swish Breaks">'
        '<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{u}">'
        '<meta property="og:image" content="{s}/assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        '<meta property="og:image:alt" content="The Swish crew at the National in Chicago"><meta name="twitter:card" content="summary_large_image">').format(d=_h.escape(_d),t=_h.escape(_t,quote=True),u=_u,s=_SITE)
    _k='apple-touch-icon.png">'
    assert _s.count(_k)>=1,_p
    _s=_s.replace(_k,_k+_m,1);open(_p,'w').write(_s)
print('og tags:',', '.join(_D))

# 12/29 Liz: sitemap.xml for the 8 live pages (option/mock pages left out). Swap _SITE for the real domain at launch.
# Pages stay noindex while this is a prototype, so search engines won't list it yet.
import datetime as _dt
_today=_dt.date.today().isoformat()
_pages=[('',1.0),('watch',.9),('about',.8),('community',.8),('learn',.8),('join-whatnot',.6),('join-fanatics',.6),('join-tiktok',.6)]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{_SITE}/{p}</loc><lastmod>{_today}</lastmod><priority>{pr}</priority></url>\n' for p,pr in _pages)+'</urlset>\n')
print('sitemap.xml:',len(_pages),'pages')
