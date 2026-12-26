"""Build the manuscript or the companion from Markdown."""
from pathlib import Path
import os, re, subprocess, sys, shutil
os.chdir(Path(__file__).resolve().parent)
tools = Path.home()/'.cache/nw-typesetting'
pandoc = shutil.which('pandoc') or tools/'pandoc/pandoc-3.12.1/pandoc.exe'
scripts=Path.cwd()
root=scripts.parent
os.chdir(root/'01_manuscript')
subprocess.run([sys.executable,scripts/'draw.py'],check=True)
for path in sorted(root.glob('0*/*-??.md')):
 if sys.argv[1:] and path.stem not in sys.argv[1:]:continue
 os.chdir(path.parent)
 stem=path.stem
 es=stem.endswith('-es')
 source=path.read_text(encoding='utf8')
 title=source.splitlines()[0][2:]
 body=source[source.index('## '):]
 body=re.sub(r'(?m)^\*(?:Table|Tabla) [123]\. [^*]+\*\n\n','',body)
 figures={}
 def figure(m):
     key='DIAGRAM'+m[2].replace('-','').upper()
     figures[key]=r'\begin{figure}[H]\centering\input{figures/'+m[2]+r'.tex}\caption{'+m[1]+r'}\end{figure}'
     return key
 body=re.sub(r'^!\[(.+)\]\(figures/([\w-]+)\.svg\)',figure,body,flags=re.M)
 body=re.sub(r'(?m)^\$\$$','\n$$\n',body)
 body=re.sub(r'\$\$\n\n([\s\S]*?)\n\n\$\$',lambda m:'$$\n'+m[1]+'\n$$',body)
 def table(m):
     rows=[[x.strip() for x in y.strip('|').split('|')] for y in m[0].strip().splitlines()]
     cols=len(rows[0])
     moves = rows[0][0]in ('Row','Fila')
     cap='Single path switches for the enlarged profile.' if moves else 'Port endpoints and attainable image lists.' if cols==4 else 'Exclusion counts for the four cut profiles.'
     if es:cap='Intercambios de un camino en el perfil ampliado.' if moves else 'Extremos de los puertos y listas de imágenes posibles.' if cols==4 else 'Exclusiones en los cuatro perfiles de corte.'
     return '\n'+r'\begin{table}[H]\centering\small'+'\n'+r'\caption{'+cap+r'}\medskip'+'\n'+r'\begin{tabular}{@{}'+('cccccl' if moves else 'lccc' if cols==4 else 'lrrrrr')+r'@{}}\toprule'+'\n'+' & '.join(rows[0])+r'\\\midrule'+'\n'+'\n'.join((r'\midrule ' if row[0]=='Total' else '')+' & '.join(row)+r'\\' for row in rows[2:])+'\n'+r'\bottomrule\end{tabular}\end{table}'+'\n'
 body=re.sub(r'(?m)(?:^\|.*\|\n)+',table,body)
 body=subprocess.check_output([pandoc,'-f','markdown-implicit_figures-citations','-t','latex','--wrap=none'],input=body.encode()).decode()
 for key,fig in figures.items(): body=body.replace(key,fig)
 body=body.replace(r'\subsection{References}',r'\Needspace{12\baselineskip}\subsection{References}').replace(r'\label{references}',r'\label{references}\small\sloppy\setlength{\parskip}{0pt}')
 body=body.replace(r'\texttt{audit/s6-certificate.json}',r'\path{audit/s6-certificate.json}')
 body=body.replace('An extension determines',r'\Needspace{5\baselineskip} An extension determines')
 body=body.replace(r'\paragraph{',r'\subsubsection{')
 body=body.replace(r'\subsection{Referencias}',r'\Needspace{12\baselineskip}\subsection{Referencias}\small\sloppy\setlength{\parskip}{0pt}')
 body=re.sub(r'\\texttt\{([^{}]*?/[^{}]+)\}',lambda m:r'\path{'+m[1].replace(r'\_','_')+'}',body)
 tex=(scripts/'layout.tex').read_text(encoding='utf8').replace('PAPERTITLE',title)+ '\n'+body+'\n'+r'\end{document}'+'\n'
 keywords='Extensión de precoloraciones de aristas, multigrafos bipartitos, caminos alternantes, paletas' if es else 'Edge precoloring extension, bipartite multigraphs, alternating paths, palettes'
 tex=tex.replace('pdfauthor={','pdfkeywords={'+keywords+'},pdfauthor={')
 if es:
     tex=tex.replace('Independent researcher, Santiago, Chile','Investigador independiente, Santiago, Chile').replace('December 26, 2026','26 de diciembre de 2026').replace('Project repository','Repositorio del proyecto').replace('en-US','es-CL').replace(r'\raggedbottom',r'\renewcommand{\figurename}{Figura}\renewcommand{\tablename}{Tabla}\raggedbottom')
 if stem.startswith('ledger-'):
    tex=tex.replace(r'\maketitle',r'\maketitle\small\setlength{\parskip}{2pt}')
    tex=tex.replace(r'\Needspace{7\baselineskip}',r'\Needspace{4\baselineskip}')
 Path(stem+'.tex').write_text(tex,encoding='utf8',newline='\n')
 
 engine=shutil.which('tectonic') or tools/'tectonic/tectonic.exe'
 opts=['--only-cached'] if os.getenv('OFFLINE') else []
 subprocess.run([engine,'--keep-logs',*opts,stem+'.tex'],check=True)
 log=root/'02_validation/v1.0'/ (stem+'.log')
 log.write_bytes(Path(stem+'.log').read_bytes())
 Path(stem+'.log').unlink()
