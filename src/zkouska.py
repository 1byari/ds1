from pathlib import Path
from latex2mathml.converter import convert
from html import escape as E
import re,yaml,os
os.chdir(Path(__file__).parent)
D=Path('docs');S=Path('odpovedi')
C=Path('mkdocs.yml');cfg=yaml.safe_load(C.read_text())
cfg['nav']=cfg['nav'][:10]
names={v[:-3]:k for row in cfg['nav'][1:] for l in next(iter(row.values())) for k,v in l.items()}
nav=[{'Přehled otázek':'10-00.md'}]
cfg['nav'].append({'10 Zkouškové otázky':nav})
if 'zkouska.css' not in cfg['extra_css']:cfg['extra_css'].append('zkouska.css')
def tex(s,display=False):
 s=s.replace(r'\rm ',r'\mathrm ').replace(r'_{\mathrm OPT}',r'_{\mathrm{OPT}}').replace(r'_{\mathrm LRU}',r'_{\mathrm{LRU}}')
 v=convert(s,display='block' if display else 'inline')
 if '\\' in v:print('check',s)
 return v
def line(t):
 a=t.split('$');assert len(a)%2==1,t
 return ''.join(tex(s) if i%2 else re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',E(s).replace("{dollar}", "&#36;")) for i,s in enumerate(a))
def box(ty,h,b):
 return f'<div class="box {ty}"><div class="label">{E(h)}</div><div class="copy">{b}</div></div>'
def equation(rows, result=False):
 # An aligned derivation uses one MathML table with a column for each side.
 if len(rows)==1 and ('&' not in rows[0] or 'begin{cases}' in rows[0]):
  formula=tex(rows[0],True)
 else:
  cells=[]
  for row in rows:
   lhs,rhs=row.split('&',1)
   def inner(x):
    return tex(x.strip(),True).split('>',1)[1].rsplit('</math>',1)[0] if x.strip() else ''
   cells.append('<mtr><mtd>'+inner(lhs)+'</mtd><mtd>'+inner(rhs)+'</mtd></mtr>')
  formula='<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><mtable class="postup" displaystyle="true">'+''.join(cells)+'</mtable></math>'
 cls='rovnice vysledek' if result else 'rovnice'
 return f'<div class="{cls}">{formula}</div>'

def render(txt):
 lines=txt.splitlines();out=[]
 while lines:
  l=lines.pop(0)
  if not l:continue
  if l.startswith('# '):out.append('## '+l[2:])
  elif l.startswith('!'):
   ty,h,b=l[1:].split('|',2);out.append(box(ty,h,'<p>'+line(b)+'</p>'))
  elif l.startswith('## '):out.append('### '+l[3:])
  elif l.startswith(('= ',': ','* ')):
   rows=[l[2:]]
   while lines and lines[0].startswith(': '):rows.append(lines.pop(0)[2:])
   out.append(equation(rows,l.startswith('* ')))
  elif l.startswith('@'):
   code=[]
   while lines[0]!='@':code.append(lines.pop(0))
   lines.pop(0);out.append(box('alg',l[1:],'<pre><code>'+E('\n'.join(code))+'</code></pre>'))
  elif l.startswith('|'):
   rows=[l]
   while lines and lines[0].startswith('|'):rows.append(lines.pop(0))
   table='<div class="prehled"><table><thead>'
   for i,r in enumerate(rows):
    tag='td' if i else 'th'
    if i==1:table+='</thead><tbody>'
    table+='<tr>'+''.join(f'<{tag}>'+line(c)+f'</{tag}>' for c in r.split('|')[1:])+'</tr>'
   out.append(table+'</tbody></table></div>')
  elif l.startswith('~'):
   pic,desc=l[1:].split('|');path='obr/'+pic+'.png';assert (D/path).exists()
   out.append(f'<figure class="ukazka"><a class="original colour" href="{path}"><img src="{path}" alt="{E(desc)}"></a><figcaption>{E(desc)} · L{pic[:2]}, s. {int(pic[3:5])}</figcaption></figure>')
  else:out.append('<p>'+line(l)+'</p>')
 return out
questions=(S/'otazky.txt').read_text().splitlines();assert len(questions)==12
index=['# 10 Zkouškové otázky','<span class="meta">NTIN066 · Zimní semestr 2026/27 · <a href="pdf/exam.pdf">Původní zadání všech 12 otázek (PDF)</a></span>','Otázky jsou seřazeny podle zkušebních listů Jiřího Finka. Každá odpověď obsahuje celé zadání a odkazy na podklady. Číslo stránky označuje fyzickou stránku PDF. U poslední otázky vychází výklad z poznámek Martina Mareše.']
def supplement(i):
 path=S/'doplnky'/f'{i}.txt'
 body,*items=path.read_text().strip().split('\n?')
 answers=[]
 for j,item in enumerate(items,1):
  ref,question,answer=item.split('|',2)
  n,page=ref.split(':')
  if n=='M':
   href='https://mj.ucw.cz/vyuka/dsnotes/ds.pdf'
   label='M. Mareš'
  else:
   href='pdf/'+next((D/'pdf').glob('L'+n+'-*handout.pdf')).name
   label='J. Fink · L'+n
  solution="".join(render(answer))
  answers.append(f'<details class="ustni" id="dotaz-{j}"><summary><span class="cislo">{j:02}</span><span>{line(question)}</span></summary><div class="reseni">{solution}<a class="doklad" href="{href}#page={page}">{label} · s. {page} ↗</a></div></details>')
 assert len(answers)>=10
 return body,answers

for i,q in enumerate(questions,1):
 body,answers=supplement(i)
 key=f'10-{i:02}';title,refs,back,txt=(S/f'{i}.txt').read_text().split('\n',3)
 ttl=f'10.{i} {title}';nav.append({ttl:key+'.md'})
 index.append(f'<div class="chap examrow"><b>{i:02}</b><div><a href="{key}.html">{E(title)}</a><small>{E(q)}</small><a class="naotazky" href="{key}.html#doplnujici">{len(answers)} doplňujících otázek →</a></div></div>')
 md=['# '+ttl,f'<span class="meta"><a href="10-00.html">Všechny otázky</a> &nbsp; / &nbsp; <a href="pdf/exam.pdf#page={i}">Zkušební list {i} z 12 ↗</a></span>',box('zadani','Zadání',f'<p>{E(q)}</p>')]
 md.append(f'<a class="cvicit" href="#doplnujici">Procvičit ústní zkoušku · {len(answers)} otázek ↓</a>')
 notation_pages={1:[(1,17),(1,19),(1,26)],2:[(2,6),(2,11),(2,15)],3:[(3,3),(3,6),(3,9),(3,16)],4:[(4,2),(4,12),(4,14),(4,17),(4,20)],5:[(4,24),(4,26)],6:[(5,3),(5,7),(5,17),(5,21)],7:[(6,3),(6,5),(6,9),(6,11),(6,17)],8:[(6,5),(7,2),(7,9),(7,24)],9:[(6,5),(7,12),(7,15)],10:[(6,5),(8,12),(8,16),(8,17),(8,19)],11:[(9,2),(9,13),(9,16),(9,19),(9,20)]}
 if i in notation_pages:
  anchors=[]
  for lecture,pg in notation_pages[i]:
   pdf=next((D/'pdf').glob(f'L{lecture:02}-*handout.pdf')).name
   anchors.append(f'<a href="pdf/{pdf}#page={pg}">L{lecture:02} · s. {pg}</a>')
  md.append('<div class="meta znacky">Značení v přednáškách J. Finka &nbsp; '+' &nbsp; / &nbsp; '.join(anchors)+'</div>')
 marker={5:'Důsledek a interpretace',9:'Analýza pro plně náhodnou funkci',10:'Mazání a složitost',12:'Pokrok a složitost'}.get(i,'Shrnutí')
 start='# '+marker
 assert start in txt
 txt=txt.replace(start,body+'\n'+start,1)
 md+=render(txt.replace('%hash',(S/'hash.txt').read_text()))
 md+=['## Doplňující otázky a odpovědi {#doplnujici}', '<div class="trenink"><span>Otázky k procvičení podle uvedených pramenů. Nejprve zkuste odpovědět zpaměti.</span><button hidden type="button" class="vse">Rozbalit vše</button></div>']
 md+=answers
 md+=['## Prameny a související výklad']
 links=[]
 for rf in refs.split():
  n,p=rf.split(':');page=p.split('-')[0]
  if n=='M':href='https://mj.ucw.cz/vyuka/dsnotes/ds.pdf';label='Martin Mareš · Lecture notes on data structures'
  else:href='pdf/'+next((D/'pdf').glob('L'+n+'-*handout.pdf')).name;label='Jirka Fink · L'+n+' · handout'
  links.append(f'<li><a href="{href}#page={page}">{label}, s. {p.replace("-","–")}</a></li>')
 if back!='-':
  for k in back.split():links.append(f'<li><a href="{k}.html">{E(names[k])}</a></li>')
 md.append('<ul class="prameny">'+''.join(links)+'</ul>')
 md.append('<div class="ref">Studijní zpracování podle uvedených pramenů. <a href="index.html#zdroje">Zdroje a licence</a> · <a href="10-00.html">Přehled otázek</a></div>')
 (D/(key+'.md')).write_text('\n\n'.join(md)+'\n')
(D/'10-00.md').write_text('\n\n'.join(index)+'\n')
home=D/'index.md'
s=home.read_text()
if '10-00.html' not in s:s=s.replace('## Přednášky','<a class="zklink" href="10-00.html"><strong>10 · Zkouškové otázky</strong><span>12 vypracovaných odpovědí →</span></a>\n\n## Přednášky')
home.write_text(s)
C.write_text(yaml.safe_dump(cfg,allow_unicode=True,sort_keys=False))
