"""One geometry for the labeled multigraphs in Markdown and TeX."""
from pathlib import Path
out=Path('figures')
out.mkdir(exist_ok=True)
search=Path('../05_formalization/figures')
search.mkdir(exist_ok=True)
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="218" viewBox="0 0 720 218">']
tex=[r'\begin{tikzpicture}[x=1pt,y=-1pt,line cap=round,line join=round]']
def pt(p):
    return '(%g,%g)' % p
def line(a,b,style=''):
    dashed=style=='bridge'
    for sign in ([-1,1] if style=='double' else [0]):
        x,y=a
        u,v=b
        k=sign*6/((x-u)**2+(y-v)**2)**.5
        c=((x+u)/2+k*(v-y),(y+v)/2+k*(x-u))
        col='#a0371b' if dashed else '#1a3348'
        dash='stroke-dasharray="4 2"' if dashed else ''
        svg.append(f'<path d="M{x} {y} Q{c[0]} {c[1]} {u} {v}" fill="none" stroke="{col}" stroke-width="1.1" {dash}/>')
        opt='dashed,red!55!black' if dashed else 'blue!25!black'
        tex.append(r'\draw[line width=.65pt,'+opt+'] '+pt(a)+' .. controls '+pt(c)+' and '+pt(c)+' .. '+pt(b)+';')
def label(x,y,s):
    svg.append(f'<text x="{x}" y="{y+3.3}" text-anchor="middle" font-family="serif" font-size="10">{s}</text>')
    sub=s.replace('ℓ',r'\ell ')
    if len(s)==2: sub='$'+sub[:-1]+'_{'+sub[-1]+'}$'
    tex.append(r'\node[font=\small] at '+pt((x,y))+' {'+sub+'};')
def vertex(x,y,left):
    fill='#224e6e' if left else '#ffffff'
    svg.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{fill}" stroke="#172f44"/>')
    tex.append(r'\filldraw[draw=blue!30!black,fill='+('blue!50!black' if left else 'white')+'] '+pt((x,y))+' circle (2.6pt);')
def port(a,b,i,left):
    line(a,b)
    label(b[0]+(b[0]-a[0])*.37,b[1]+(b[1]-a[1])*.37,('ℓ' if left else 'r')+str(i))
svg.append('<g transform="scale(2)">')
nodes=[(37,34),(77,34),(113,73),(153,73)]
for i,kind in enumerate(['double','bridge','double']):line(nodes[i],nodes[i+1],kind)
for n,q,i in [(0,(17,22),0),(0,(17,46),1),(1,(77,12),0),(2,(113,94),2),(3,(173,61),1),(3,(173,85),2)]:
    port(nodes[n],q,i,n%2==0)
for i,p in enumerate(nodes):vertex(*p,i%2==0)
ring=[(234,54),(252,26),(289,26),(307,54),(289,82),(252,82)]
for i,a in enumerate(ring):line(a,ring[(i+1)%6],'double' if i%2==0 else '')
for i,(x,y) in enumerate(ring):
    port((x,y),[(213,54),(240,11),(301,11),(328,54),(301,97),(240,97)][i],((i+1)//2)%3,i%2==0)
    vertex(x,y,i%2==0)
label(46,84,'Four orders')
label(270,54,'Five orders')
svg.append('</g></svg>')
tex.append(r'\end{tikzpicture}')
for ext,lines in [('svg',svg),('tex',tex)]:
    (out/('interiors.'+ext)).write_text('\n'.join(lines)+'\n',encoding='utf8')

# A schematic fragment of the alternating search. Arrows give traversal
# directions, not an orientation of the underlying multigraph.
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 334 116" width="668" height="232">',
     '<defs><marker id="tip" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L8 4 L0 8 Z" fill="#183650"/></marker></defs>']
tex=[r'\begin{tikzpicture}[x=1pt,y=-1pt,line cap=round,>=stealth]']
for y,w in [(8,230),(72,174)]:
    svg.append(f'<rect x="32" y="{y}" width="{w}" height="32" rx="7" fill="#edf4f9" stroke="#9aafc2"/>')
    tex.append(r'\filldraw[rounded corners=6pt,fill=blue!4,draw=blue!30!gray] '+pt((32,y))+' rectangle '+pt((32+w,y+32))+';')
label(16,24,'A')
label(16,88,'B')
for x,y in [(58,24),(96,88),(135,24),(174,88),(227,24),(302,88)]:
    vertex(x,y,y==24)
for a,b,match in [((61,29),(93,83),False),((99,83),(132,29),True),
                  ((138,29),(171,83),False),((177,83),(223,29),True)]:
    lw=2.2 if match else 1
    svg.append(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" fill="none" stroke="#183650" stroke-width="{lw}" marker-end="url(#tip)"/>')
    tex.append(r'\draw[->,blue!30!black,line width='+str(lw)+'pt] '+pt(a)+' -- '+pt(b)+';')
label(47,22,'x')
label(315,88,'b')
label(108,48,'M')
label(185,48,'M')
line((231,27),(298,85),'bridge')
for ext,lines,end in [('svg',svg,'</svg>'),('tex',tex,r'\end{tikzpicture}')]:
    (search/('search.'+ext)).write_text('\n'.join(lines+[end])+'\n',encoding='utf8')

# Match two labels and then close the ports.
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="248" viewBox="0 0 360 124">']
tex=[r'\begin{tikzpicture}[x=1pt,y=-1pt,line cap=round,line join=round]']
for x,title,ends,ys,names in [(27,'Two slots',[0,0,1,1],[37,77],['P','Q']),
                              (210,'Closure',[0,1,1,1,1],[27,78],['b','z'])]:
    label(x+53,8,title)
    for i,j in enumerate(ends):
        line((x,27+20*i),(x+105,ys[j]),'bridge' if i in (0,2) else '')
    for i,name in enumerate(['1','2','3','4','d']):
        vertex(x,27+20*i,True)
        label(x-12,27+20*i,name)
    for y,name in zip(ys,names):
        vertex(x+105,y,False)
        label(x+118,y,name)
for ext,lines,end in [('svg',svg,'</svg>'),('tex',tex,r'\end{tikzpicture}')]:
    (out/('slots.'+ext)).write_text('\n'.join(lines+[end])+'\n',encoding='utf8')
for dirname in [out,search]:
    for p in list(dirname.iterdir()):
        if '-' in p.name:continue
        t=p.read_text(encoding='utf8')
        for a,b in [('Two slots','Dos plazas'),('Closure','Cierre'),('Four orders','Cuatro órdenes'),('Five orders','Cinco órdenes')]:t=t.replace(a,b)
        p.with_name(p.stem+'-es'+p.suffix).write_text(t,encoding='utf8',newline='\n')
