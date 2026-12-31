import re,sys,html
G='scratch/gen/'; OUT='scratch/site/index.html'
def k(*a): return ' '.join(f'<kbd>{x}</kbd>' for x in a)
def K(s): return re.sub(r'\[\[(.+?)\]\]',lambda m:k(*m[1].split('|')),s)
def pic(f,alt,cap='',cls='',w=1280,h=720,pins=()):
    im=f'<img src="img/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
    if pins: im='<div class="pins">'+im+''.join(f'<i style="left:{x}%;top:{y}%" aria-hidden="true">{i+1}</i>' for i,(x,y) in enumerate(pins))+'</div>'
    return f'<figure{" class="+cls if cls else ""}>{im}'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
def table(head,rows,stack=True,num=(),cap=''):
    t=f'<table{" class=stack" if stack else ""}>'+(f'<caption>{cap}</caption>' if cap else '')+'<thead><tr>'+''.join(f'<th{" class=n" if i in num else ""}>{h}</th>' for i,h in enumerate(head))+'</tr></thead><tbody>'
    for r in rows:
        t+='<tr>'+''.join(f'<th scope="row"{" class=nw" if len(c)<17 else ""}>{c}</th>' if i==0 else f'<td{" class=n" if i in num else " class=nw" if c.endswith(" MB") else ""} {f'data-l="{head[i]}"' if len(head)>2 else ""}>{c}</td>' for i,c in enumerate(r))+'</tr>'
    return t+'</tbody></table>'
WHO={'gal':('Galliard',1),'ott':('Ottoline',1),'sev':('Severine',0),'caz':('Caz',0),'gran':('Gran',0)}
def talk(*L,src=''):
    return '<div class="talk">'+''.join(f'<blockquote class="say{" grv" if WHO[w][1] else ""}"><b class="{w}">{WHO[w][0]}</b><p>{t}</p></blockquote>' for w,t in L)+(f'<p class="src">{src}</p>' if src else '')+'</div>'
NAV=[('patch-notes','Patch notes'),('change-log','Change log'),('getting-started','Getting started'),('battle-guide','Battle guide'),('chapter-1','Chapter 1')]
def view(id,title,body):
    secs=re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',body)
    rail='<details class="rail" open><summary>On this page</summary><nav aria-label="On this page">'+''.join(f'<a href="#{i}">{t}</a>' for i,t in secs)+'</nav></details>'
    ix=[n for n,_ in NAV].index(id); nx=''
    if ix+1<len(NAV): nx+=f'<a href="#{NAV[ix+1][0]}">Next: {NAV[ix+1][1]}</a>'
    nx+='<a href="#contents">All pages</a>'
    return f'<section class="view" id="{id}" aria-labelledby="{id}-t"><div class="cols">{rail}<div><h1 class="ribbon" id="{id}-t">{title}</h1><article class="sheet">{body}<p class="next">{nx}</p></article></div></div></section>'
import importlib.util
sp=importlib.util.spec_from_file_location('content',G+'content.py'); c=importlib.util.module_from_spec(sp); c.__dict__.update(pic=pic,table=table,talk=talk,k=k); sp.loader.exec_module(c)
body=c.CONTENTS+''.join(view(i,t,b) for i,t,b in c.VIEWS)
nav=lambda:''.join(f'<a href="#{i}">{t}</a>' for i,t in NAV)
doc=f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>Blank Verse player guides</title>
<meta name="claude:search" content="Player documents for Blank Verse, a role-playing game in development. Change log for every version, patch notes for the 0.2.0-ch1 test build, and guides to installing and controls, battle, and a full chapter 1 walkthrough with chests, bosses, duties and Asides.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>{open(G+'style.css').read()}</style>
</head>
<body data-view="contents">
<a class="skip" href="#contents">Skip to the contents</a>
<div class="sky"></div>
<header class="bar"><div><a class="home" href="#contents"><img src="img/logo.webp" width="2080" height="480" alt="Blank Verse: all pages"></a><nav class="links" aria-label="Pages">{nav()}</nav><details class="pages"><summary>Pages</summary><nav aria-label="Pages"><a href="#contents">Contents</a>{nav()}</nav></details></div></header>
<main>{K(body)}</main>
<footer><p>These pages describe test build 0.2.0-ch1 of 31 December 2026. Every picture is a screenshot of a test build, in which figures, portraits, rooms and battle stages are placeholders.</p><p>Set in Alegreya and Alegreya SC, under the SIL Open Font Licence.</p></footer>
<script>
(function(){{
var V=[].slice.call(document.querySelectorAll('main>.view')),L=[].slice.call(document.querySelectorAll('.links a,.pages nav a')),P=document.querySelector('.pages');
var narrow=window.matchMedia('(max-width:1020px)');
function rails(){{document.querySelectorAll('.rail').forEach(function(d){{d.open=!narrow.matches}})}}
rails();narrow.addEventListener('change',rails);
document.querySelectorAll('.rail').forEach(function(d){{d.querySelector('summary').addEventListener('click',function(e){{if(!narrow.matches)e.preventDefault()}});d.querySelector('nav').addEventListener('click',function(){{if(narrow.matches)d.open=false}})}});
function show(){{
 var id='';try{{id=decodeURIComponent(location.hash.slice(1))}}catch(e){{}}
 var el=document.getElementById(id)||V[0],v=el.closest('.view')||V[0];if(!v.contains(el))el=v;
 V.forEach(function(x){{x.hidden=x!==v}});document.body.dataset.view=v.id;P.open=false;
 L.forEach(function(a){{if(a.getAttribute('href')==='#'+v.id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}});
 if(el===v)window.scrollTo(0,0);else el.scrollIntoView();
 mark();
}}
function mark(){{
 var v=document.querySelector('main>.view:not([hidden])');if(!v)return;var hs=v.querySelectorAll('h2[id]'),on='';
 hs.forEach(function(h){{if(h.getBoundingClientRect().top<150)on=h.id}});
 v.querySelectorAll('.rail a').forEach(function(a){{a.classList.toggle('on',a.getAttribute('href')==='#'+on)}});
}}
document.addEventListener('click',function(e){{
 if(!P.contains(e.target))P.open=false;
 var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a&&a.getAttribute('href')===location.hash){{e.preventDefault();show()}}
}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')P.open=false}});
window.addEventListener('hashchange',show);window.addEventListener('scroll',mark,{{passive:true}});show();
}})();
</script>
</body>
</html>
'''
open(OUT,'w').write(doc); print(len(doc))
