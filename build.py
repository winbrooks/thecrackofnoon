import os,html
SITE='https://thecrackofnoon.com'
OG=SITE+'/assets/crack-of-noon-icon.png'
DESC='The Crack of Noon is a Los Angeles post-production house. We take your project from drafts to delivery, streamlining your post process and ensuring your budget ends up on the screen.'
def page(path,title,desc,body,canon):
    out=_page(path,title,desc,body,canon)
    pre='' if path=='' else '../'
    import re
    out=re.sub(r'(href|src)="/(?!/)',lambda m:m.group(1)+'="'+(pre or './'),out)
    return out
def _page(path,title,desc,body,canon):
    t='CRACK OF NOON' if title is None else f'{title} — CRACK OF NOON'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{html.escape(desc,quote=True)}">
<link rel="canonical" href="{SITE}{canon}">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<meta property="og:site_name" content="CRACK OF NOON">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{html.escape(desc,quote=True)}">
<meta property="og:url" content="{SITE}{canon}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="800">
<meta property="og:image:height" content="800">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{html.escape(desc,quote=True)}">
<meta name="twitter:image" content="{OG}">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="site-header">
<a class="brand" href="/"><img src="/assets/logo.jpg" alt="CRACK OF NOON" width="2500" height="370"></a>
<nav><a href="/">Select Work</a><a href="/contact/">Contact</a></nav>
</header>
<main>
{body}
</main>
</body>
</html>
'''
def vimeo(id,h,title,w=640,hh=360):
    return f'<div class="video"><iframe src="https://player.vimeo.com/video/{id}?h={h}&amp;app_id=122963" width="{w}" height="{hh}" frameborder="0" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="{html.escape(title,quote=True)}" loading="lazy"></iframe></div>'
def text(t): return f'<p class="copy">{t}</p>'
def proj(slug,title,blocks):
    d=[b for b in blocks if b.startswith('<p')][0]
    import re; d=re.sub('<[^>]+>','',d).strip()
    return (slug,title,d,'<h1 class="title">'+title+'</h1>\n'+'\n'.join(blocks),'/'+slug+'/')
projects=[
 proj('quickbooks','Quickbooks',[vimeo('727937206','eeccec9c95','Tennis 06B (Resolve)_1.mov'),text('The summer campaign for Quickbooks consisted of 3 hero spots and 3 cutdowns of each.'),vimeo('727938761','cfb2bf7ff3','Get It All Done [6] A (Resolve).mov'),vimeo('727939913','bd061b75d7','Iconic [6] B (Resolve).mov')]),
 proj('trulicity','Trulicity',[vimeo('663223817','8f484949c9','Trulicity Winter Olympics'),text('A national broadcast spot running during the 2022 Winter Olympics featuring Olympic figure skater, Madison Chock for Trulicity.')]),
 proj('upstream','Upstream',[vimeo('818943873','7fcf8d6dbe','UpstreamUSA Full Length',426,240),text('The summer campaign for Upstream consisted of a hero spot and two cutdowns.'),vimeo('818943776','a192743658','UpstreamUSA 30sec Cutdown',426,240)]),
 proj('mayven','Mayven',[vimeo('733780464','6f0d5efcd6','Forage Draft 1.1',426,240),text('An internal and emotional teaser for the launch of MAYVEN.  The product is an interactive search engine where anyone can ask questions and obtain information about the products that consumers use everyday.')]),
]
for slug,title,d,body,canon in projects:
    os.makedirs(slug,exist_ok=True)
    open(f'{slug}/index.html','w').write(page(slug,title,d,body,canon))
CP='https://www.chimerapictures.org/'
grid=[('/quickbooks/','quickbooks.gif','QuickBooks Summer Campaign'),
(CP+'street-fc-were-back','street-fc.gif',"'We're Back.' for STREET FC"),
('/trulicity/','trulicity.gif','NBC Winter Olympics X Trulicity'),
('/upstream/','upstream.gif','Contraceptive Care by Upstream'),
('/mayven/','mayven.gif',"'North Star.' for MAYVEN"),
(CP+'faraday','faraday.gif',"'HVACR Training Series' for FARADAY"),
(CP+'voces-del-golden-state','voces.gif',"'Voces Del Golden State' for GOLDEN ROAD"),
(CP+'chinola','chinola.gif',"'Distanced.' for CHINOLA"),
(CP+'hazy-pup','hazy-pup.gif',"'Hazy Pup' for GOLDEN ROAD BREWING"),
(CP+'inesitta','inesitta.gif',"'SS/21' for INESITTA"),
(CP+'vaxx-psa','vaxx-psa.gif',"'Ask Your Grandparents Why.' (2020) for THE COLLEGE OF PHYSICIANS OF PHILADELPHIA"),
(CP+'opioid-psa','opioid-psa.gif',"'The Other Epidemic' OPIATE PSA")]
items='\n'.join(f'<a class="tile" href="{h}"><img src="/assets/{i}" alt="{html.escape(c,quote=True)}" loading="lazy"><h3>{html.escape(c)}</h3></a>' for h,i,c in grid)
open('index.html','w').write(page('',None,DESC,'<h1 class="sr">CRACK OF NOON</h1>\n<div class="grid">\n'+items+'\n</div>','/'))
contact='''<h1 class="title">About / Contact</h1>
<div class="about">
<h3>The Crack of Noon is a post-production house based in Los Angeles. </h3>
<h3>We take your project from drafts to delivery, streamlining your post process and ensuring your budget ends up on the screen.</h3>
<p class="center"><strong>Contact:</strong><br><a href="mailto:edwin.d.brooks@gmail.com"><em>EMAIL </em></a><em> or 443.605.8477</em></p>
<p><strong>Clients:</strong></p>
<img class="full" src="/assets/clients.png" alt="Clients" loading="lazy">
<p><strong>Recent Press:</strong></p>
<div class="press">
<a href="https://www.shootonline.com/node/89206"><img src="/assets/press-shootonline.png" alt="" loading="lazy"></a>
<a href="https://shots.net/news/view/win-brooks-winning-soccer-spot"><img src="/assets/press-shots-soccer.png" alt="" loading="lazy"></a>
<a href="https://shots.net/news/view/rock-bottom-isnt-hard-to-find"><img src="/assets/press-shots-opioid.png" alt="Opioid ShootWire.png" loading="lazy"></a>
</div>
</div>'''
os.makedirs('contact',exist_ok=True)
open('contact/index.html','w').write(page('contact','About / Contact',DESC,contact,'/contact/'))
