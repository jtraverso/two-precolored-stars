# Extensión de dos estrellas precoloreadas en multigrafos bipartitos 4-regulares

**Juan Pablo Traverso Gianini**  
Investigador independiente, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)  
Preprint 1.0 · 26 de diciembre de 2026  
[DOI 10.5281/zenodo.25645081](https://doi.org/10.5281/zenodo.25645081) · [Repositorio del proyecto](https://github.com/jtraverso/two-precolored-stars)

## Resumen

En un multigrafo bipartito 4-regular podemos extender cualquier asignación de cuatro colores distintos en un vértice a una coloración propia de las aristas con esos cuatro colores. En un vecino unido a él por una sola arista, ¿en cuáles de los seis órdenes pueden aparecer los tres colores restantes? Comprobar por separado cada par de aristas puede ocultar un obstáculo para realizar los tres pares a la vez. Demostramos que, si al suprimir los dos vértices queda un grafo conexo, se extienden al menos dos órdenes pares y dos impares. Se extienden exactamente cuatro si y solo si un puente del grafo restante separa los seis extremos expuestos en dos ternas, cada una con extremos en ambas partes de la bipartición. En los demás casos se extienden al menos cinco. Ambas cotas se alcanzan en grafos simples arbitrariamente grandes. El último paso de la prueba se reduce a doce posiciones de frontera. A partir de una coloración objetivo de esa frontera bastan a lo sumo cinco intercambios a lo largo de caminos alternantes para reponer los dos vértices interiores suprimidos. Demostramos también que, en un multigrafo bipartito conexo con seis vértices de grado dos y los demás de grado cuatro, existe una coloración propia de las aristas con cuatro colores que asigna a esos seis vértices pares de colores distintos si y solo si el orden del multigrafo es impar.

**Palabras clave.** Extensión de precoloraciones de aristas, multigrafos bipartitos, caminos alternantes, paletas.  
**Clasificación matemática 2020.** 05C15, 05C70.

## 1. El orden en la segunda estrella

Una coloración propia de las aristas de un multigrafo bipartito 4-regular con cuatro colores divide las aristas en cuatro emparejamientos perfectos. El teorema de Hall [1] da el primero. Al retirarlo queda un multigrafo bipartito regular de grado tres y, al repetir el argumento, obtenemos los otros tres. Para prescribir los colores de las cuatro aristas incidentes en cualquier vértice basta entonces con nombrar los emparejamientos en el orden deseado.

Prescribamos ahora los colores en un segundo vértice adyacente al primero. Si comparten una sola arista, su color ya está determinado. Podemos empezar por preguntar, para cada uno de los tres colores restantes, qué aristas del segundo vértice podrían recibirlo. Incluso con la lista completa de las nueve correspondencias posibles, la respuesta puede quedar indeterminada. En el hexágono de la Figura 1 cada correspondencia aparece en alguna coloración, pero las tres correspondencias a través de las aristas simples nunca se dan juntas.

Sean $u$ y $v$ dos vértices adyacentes de un multigrafo bipartito finito 4-regular $G$. Supongamos que $uv$ tiene multiplicidad uno. Suprimamos $u,v$ y conservemos las otras seis aristas incidentes como extremos expuestos, que llamaremos *puertos*. Denotemos por $K$ el grafo que queda con sus puertos. Los tres puertos que incidían en $u$ tienen sus extremos en una misma parte $L$ de la bipartición. Los etiquetamos $\ell_0,\ell_1,\ell_2$ y designamos los tres puertos de la otra parte $R$ por $r_0,r_1,r_2$. Las etiquetas distinguen los puertos incluso cuando sus extremos coinciden.

Cada extensión determina una permutación $\pi$ de $\{0,1,2\}$ mediante la regla
$$
  \pi(i)=j \quad\Longleftrightarrow\quad
  \ell_i\text{ y }r_j\text{ tienen el mismo color}.
$$
Sea $F(K)$ el conjunto de permutaciones así obtenidas. Contamos cada orden una sola vez, independientemente de cuántas coloraciones lo realizan.

Un puente del grafo ordinario de $K$ es *mixto* si al retirarlo queda una componente con dos puertos izquierdos y uno derecho, y otra con uno izquierdo y dos derechos.

#### Teorema 1.1

Sean $u,v$ dos vértices adyacentes unidos por una sola arista en un multigrafo bipartito finito 4-regular $G$. Supongamos que el grafo ordinario $G-\{u,v\}$ es conexo. Denotemos por $K$ este grafo con los seis extremos expuestos etiquetados como antes. Entonces $F(K)$ contiene al menos dos permutaciones pares y dos impares. Se extienden exactamente cuatro órdenes si y solo si $K$ tiene un puente mixto. Si no lo tiene, se extienden al menos cinco. Cada uno de los valores $4,5,6$ se alcanza, y ambas cotas inferiores se alcanzan en grafos simples arbitrariamente grandes con seis vértices de unión distintos.

El puente del teorema pertenece al grafo que queda al suprimir $u,v$. En $G$ puede haber caminos que lo eviten pasando por las estrellas. La conexidad es esencial. Tomemos tres pares disjuntos de vértices con tres aristas paralelas en cada par y pongamos un puerto en cada vértice. En cada componente los dos puertos deben tener el mismo color. Las tres parejas determinan entonces un único orden.

![Dos interiores al retirar las estrellas. El segmento discontinuo de la izquierda es el puente mixto. En el hexágono de la derecha las aristas simples unen puertos de igual índice. Ambos dibujos conservan los puertos individuales.](figures/interiors-es.svg)

### 1.1. Preguntas afines

La pregunta surgió al estudiar cómo prescribir el número de bloques de cada tipo en sistemas de ternas de Steiner bicoloreados. Los dos primeros artículos de la serie Colbourn–Dinitz–Rosa (CDR) tratan el espectro para órdenes grandes [13] y la existencia para todo orden admisible [14]. El tercero estudia los recuentos interiores prescritos para un número fijo de colores [15]. En el trabajo en curso sobre los casos pendientes del espectro con tres colores (CDR IV), una dificultad local consiste en conciliar elecciones de colores hechas en piezas distintas de una construcción. Aquí aislamos el problema de extensión en dos estrellas. Sus hipótesis se refieren únicamente al multigrafo bipartito.

Hilton y Rodger [2, Teorema 1] caracterizaron cuándo dos aristas dadas de un multigrafo bipartito regular pueden recibir el mismo color usando tantos colores como indica el grado. Orientemos cada arista de izquierda a derecha. La obstrucción es un corte de tamaño igual al grado que contiene ambas aristas y cuyas aristas lo cruzan todas en el mismo sentido. Para dos radios, uno de cada estrella, se trata precisamente del puente mixto de la Sección 2 con la distribución prescrita de puertos. Para determinar un orden hay que realizar tres de estas correspondencias en una misma coloración. El hexágono explica por qué no basta comprobarlas por separado.

Los problemas de coloración con restricciones de Kaklamanis, Persiano, Erlebach y Jansen [3] y de Caragiannis, Kaklamanis y Persiano [4, Problema A], [5] preguntan cuántos colores bastan para extender precoloraciones en dos vértices de partes opuestas. Aquí mantenemos los cuatro colores y variamos el orden en el segundo vértice. En un grafo bipartito regular incluso dos aristas precoloreadas pueden impedir la extensión con la paleta original [9, Proposición 5.2].

Para un conjunto arbitrario de aristas precoloreadas, Marcotte y Seymour [17] comparan el número de aristas que quedan por colorear en cada subconjunto con la suma, sobre los colores, de los tamaños de los emparejamientos disponibles. Incluso en grafos bipartitos cúbicos, decidir si una coloración parcial con tres colores se extiende es un problema NP-completo [18]. Edwards et al. [19] estudian el caso en que las aristas precoloreadas forman un emparejamiento. Aquí las aristas prescritas se reúnen en dos centros y contamos los órdenes que se extienden.

Describimos cada pieza mediante las coloraciones que admite en sus extremos expuestos. Es el enfoque de los multipolos en el estudio de grafos cúbicos [6]. En la Sección 6 usamos una prueba de consistencia afín al criterio de emparejamientos con signo de Robertson, Sanders, Seymour y Thomas [10, §3]. En nuestro caso la bipartición restringe las parejas de extremos posibles sin imponer un orden cíclico en las posiciones de frontera.

### 1.2. Formulación en términos de la frontera

Un polo consta de un grafo ordinario y de puertos identificados. Cada puerto aporta una incidencia en su extremo. En las Secciones 1–6 el grafo ordinario es bipartito y el grado total de cada vértice es cuatro. Una coloración asigna un color a cada arista ordinaria y a cada puerto, con cuatro colores distintos en cada vértice. Para cualquier color $a$, al contar las incidencias en ambas partes obtenemos

$$
 p_L(a)-p_R(a)=|L|-|R|. \tag{1}
$$

Aquí $p_L(a)$ y $p_R(a)$ cuentan los puertos de color $a$ en las partes indicadas. En efecto, si hay $m_a$ aristas ordinarias de color $a$, entonces $|L|=m_a+p_L(a)$ y $|R|=m_a+p_R(a)$. Para una pieza con un total de $p_L,p_R$ puertos en las respectivas partes, al contar todas las incidencias resulta
$$
  4|L|=|E|+p_L,\qquad 4|R|=|E|+p_R,\qquad p_L-p_R=4(|L|-|R|).
$$
Esta última identidad vale antes de elegir una coloración y determinará las formas posibles de un corte.

Un polo con tres puertos a cada lado está equilibrado, es decir, $|L|=|R|$. Si sus tres colores izquierdos son distintos, por (1) aparecen esos mismos tres colores a la derecha. Al reponer las estrellas, el color sobrante se asigna a $uv$. Un cambio global de nombres da los colores deseados en $u$. Recíprocamente, al retirar las estrellas de una extensión obtenemos una coloración del polo de esta forma. En ambas descripciones la conexidad se refiere al mismo grafo ordinario $K$. Al retirar las estrellas quedan seis extremos expuestos y se conservan todas las aristas entre los vértices restantes.

#### Lema 1.2 (Evitar un emparejamiento prescrito)

Sea $K$ un polo conexo y equilibrado con tres puertos a cada lado. Para toda biyección $\sigma$ entre las dos ternas existe una coloración propia con colores izquierdos distintos en la que $\ell_i$ y $r_{\sigma(i)}$ tienen colores diferentes para todo $i$.

Para ver la consecuencia sobre la paridad, sea $\pi$ un orden que evita $\sigma$. Entonces $\sigma^{-1}\pi$ no tiene puntos fijos. En tres letras las únicas permutaciones de este tipo son $(012)$ y $(021)$ en notación de ciclos. Ambas son pares, de modo que los órdenes que evitan $\sigma$ son exactamente los otros dos de su misma paridad. Si faltaran dos órdenes de esa paridad, bastaría tomar el tercero como $\sigma$ para contradecir el Lema 1.2.

Primero caracterizamos las correspondencias ausentes de $F(K)$. Esto resuelve directamente el caso del puente mixto y explica cuándo puede alcanzarse la igualdad en la cota de paridad. Las Secciones 4–6 prueban el Lema 1.2 por inducción. El único cálculo finito necesario para esa demostración utiliza doce posiciones expuestas.

La Sección 7 plantea una pregunta afín. ¿Podemos asignar seis pares distintos de colores a seis vértices de grado dos? En ambas construcciones el teorema de Hall permite decidir qué aristas llevarán un color o un par de colores prescritos antes de colorear las restantes.

## 2. Cuándo falla una correspondencia

#### Lema 2.1

Sean $a$ y $b$ los extremos de $\ell_i$ y $r_j$. Existe $\pi\in F(K)$ tal que $\pi(i)=j$ si y solo si el grafo ordinario $K-\{a,b\}$ tiene un emparejamiento perfecto.

**Demostración.** La equivalencia vale incluso sin conexidad. Supongamos que ambos puertos tienen el mismo color. Como los colores de cada lado son distintos, ninguno de los otros cuatro puertos lleva ese color. Por tanto, cada vértice salvo $a$ y $b$ lo recibe por una arista ordinaria. Esas aristas forman el emparejamiento buscado.

Recíprocamente, demos el mismo color a un emparejamiento perfecto del grafo indicado y a los dos puertos prescritos. En cada vértice quedan tres incidencias. Unamos los dos puertos izquierdos restantes a un nuevo vértice derecho, los dos derechos restantes a un nuevo vértice izquierdo y los dos vértices nuevos entre sí. El multigrafo bipartito cúbico resultante se descompone en tres emparejamientos perfectos. La arista entre los dos vértices nuevos recibe el mismo color en ambos extremos, por lo que quedan los mismos dos colores distintos en ambos pares de puertos. Al abrir de nuevo la construcción obtenemos la coloración buscada. $\square$

#### Lema 2.2

Ningún orden de $F(K)$ lleva $i$ a $j$ si y solo si existe un puente mixto que deja una componente cuyos puertos originales son $r_j$ y los dos puertos izquierdos distintos de $\ell_i$.

**Demostración.** Por el Lema 2.1 y el teorema de Hall, si falla la correspondencia existe un conjunto deficiente $S\subseteq L\setminus\{a\}$ minimal por inclusión en el grafo obtenido al suprimir $a,b$. Su vecindad $T$ en ese grafo tiene tamaño $|S|-1$, pues al quitar cualquier elemento de $S$ queda un conjunto que satisface la desigualdad de Hall. Sea $U=S\cup T\cup\{b\}$. Este conjunto tiene el mismo número de vértices en ambas partes. Toda arista que sale de él va de $T\cup\{b\}$ a $L\setminus S$.

Sean $p_L(U)$ y $p_R(U)$ los números de puertos originales en $U$, $e(U)$ el número de aristas ordinarias internas y $\delta(U)$ el número de aristas que cruzan el corte, contadas con multiplicidad. Las sumas de grados en ambas partes son
$$
\begin{aligned}
4|S|&=e(U)+p_L(U),\\
4(|T|+1)&=e(U)+p_R(U)+\delta(U).
\end{aligned}
$$
Los miembros izquierdos son iguales. Al restar obtenemos

$$
  \delta(U)=p_L(U)-p_R(U)\le 2-1=1. \tag{2}
$$

La desigualdad se debe a las posiciones de $a$ y $b$. A lo sumo dos puertos izquierdos están en $U$, mientras que $r_j$ pertenece a $U$. Como $b$ está dentro y $a$ fuera, la conexidad implica $\delta(U)\ge1$. Se sigue que $\delta(U)=1$, $p_L(U)=2$ y $p_R(U)=1$. La única arista que cruza el corte es el puente buscado.

Recíprocamente, abramos el puente por el lado de la componente $U$ del enunciado. Entre sus tres puertos originales hay uno más a la izquierda que a la derecha. Al incorporar la posición del corte, la diferencia debe ser múltiplo de cuatro, de modo que esa posición está a la derecha y la pieza queda equilibrada. Si $r_j$ tuviera el color de $\ell_i$, ninguno de los dos puertos izquierdos de $U$ podría llevarlo. Esto contradice (1). $\square$

Para recuperar el corte de [2], pongamos $u$ en el lado $U$ del puente y $v$ en el otro. En $G$ las aristas que cruzan son el puente, $\ell_i$, $r_j$ y $uv$, todas dirigidas hacia $U\cup\{u\}$. Recíprocamente, en cualquier corte dirigido de cuatro aristas que contenga los dos radios, sus extremos finales $u,b$ están juntos y sus extremos iniciales $a,v$ están al otro lado. La arista $uv$ ya es un tercer cruce. Como $K$ conecta $a$ con $b$, la última arista que cruza es ordinaria. Al retirarla, los puertos quedan separados exactamente como en el Lema 2.2.

### 2.1. Igualdad en la cota de paridad

Supongamos que un puente mixto impide la correspondencia $i\mapsto j$. Cualquier otro puente mixto está contenido en una de las componentes que deja el primero. Al retirar el segundo puente, las tres etiquetas de la componente opuesta permanecen juntas. Como cada nuevo lado contiene exactamente tres etiquetas, ambas particiones coinciden. Por el Lema 2.2 esta es la única correspondencia prohibida.

Sea $\pi(i)\ne j$ y elijamos el índice $k$ fuera de $\{i,\pi^{-1}(j)\}$. Solo dos órdenes llevan $k$ a $\pi(k)$. El que difiere de $\pi$ intercambia las imágenes de los otros dos índices y lleva $i$ a $j$. El Lema 2.2 garantiza un orden con $k\mapsto\pi(k)$, que ha de ser $\pi$. Los dos órdenes que evitan un emparejamiento prescrito difieren en un 3-ciclo, así que a lo sumo uno utiliza $i\mapsto j$. Esto prueba el lema de evitación en el caso mixto con independencia de la reducción de las Secciones 4–6.

Para el recíproco, supongamos que se extienden exactamente cuatro órdenes. Por la cota de paridad del Lema 1.2 falta un orden de cada paridad. Llamémoslos $\pi$ y $\rho$. La permutación impar $\rho^{-1}\pi$ es una transposición y deja fijo exactamente un índice $i$. Por tanto, $\pi(i)=\rho(i)=j$ para algún $j$. Las únicas dos maneras de completar esta correspondencia son precisamente $\pi$ y $\rho$, de modo que el Lema 2.2 da un puente mixto.

## 3. Ejemplos que alcanzan las cotas y todas las familias etiquetadas

Asignemos una fila a cada vértice izquierdo y una columna a cada vértice derecho. Las siguientes matrices indican las multiplicidades de las aristas ordinarias.

$$
 A_4=\begin{pmatrix}2&0\\1&2\end{pmatrix},\qquad
 A_5=\begin{pmatrix}1&2&0\\0&1&2\\2&0&1\end{pmatrix},\qquad
 A_6=(1).
$$

El subíndice indica $|F(K)|$. La Figura 1 muestra los dos primeros interiores. En la Tabla 1, $001$ en la columna de extremos izquierdos significa que $\ell_0,\ell_1$ se unen a $L_0$ y $\ell_2$ a $L_1$. En la última columna, $102$ denota la lista de imágenes $(1,0,2)$.

*Tabla 1. Extremos de los puertos y listas de imágenes posibles.*

| Interior | Extremos izquierdos | Extremos derechos | Órdenes |
|---|---|---|---|
| $A_4$ | 001 | 011 | 012, 021, 102, 201 |
| $A_5$ | 012 | 012 | 021, 102, 120, 201, 210 |
| $A_6$ | 000 | 000 | los seis |

En $A_4$ la arista $L_1R_0$ es un puente mixto. Impide $2\mapsto0$, lo que explica las dos omisiones. En $A_6$ la única arista recibe el color sobrante.

En $A_5$ supongamos que se extiende la identidad y sea $c_i$ el color común de los puertos de $L_i,R_i$. Sea $d$ el color sobrante. Tomamos los índices módulo tres. Las dos aristas de $L_i$ a $R_{i+1}$ deben usar los dos colores fuera de $\{c_i,c_{i+1}\}$, es decir, $c_{i+2}$ y $d$. La arista simple $L_iR_i$ tendría que llevar dos colores distintos, $c_{i+1}$ en el extremo izquierdo y $c_{i-1}$ en el derecho. Como el hexágono no tiene puentes, se extienden los otros cinco órdenes. Cada correspondencia aparece en dos órdenes de $S_3$, así que todas siguen siendo posibles.

### 3.1. Interiores simples

La construcción de [9, Proposición 5.2] usa copias de un grafo bipartito completo al que se le ha quitado una arista. La misma observación permite conservar a la vez todos los órdenes de frontera. Retiremos una arista de $K_{4,4}$ y dejemos un puerto en cada extremo. Por (1), sus colores coinciden. Recíprocamente, al cerrar los puertos y elegir el nombre del factor que contiene la arista repuesta, podemos darles cualquier color común.

Sustituyamos cada arista ordinaria por una copia nueva de este grafo con dos puertos. Unamos el antiguo extremo izquierdo al extremo derecho de la copia y el antiguo extremo derecho al izquierdo. Toda coloración anterior se extiende a través de las copias. Recíprocamente, las dos aristas de unión de cada copia tienen el mismo color. Al sustituir de nuevo la copia y sus uniones por una sola arista recuperamos una coloración anterior. Así se conserva $F(K)$ en ambas direcciones.

Para separar los extremos coincidentes de los puertos, unamos también una copia nueva a cada puerto. Conectemos su extremo opuesto al antiguo extremo y dejemos expuesto el del lado original. El mismo argumento de transmisión conserva cada color. Ahora cada arista antigua pasa por su propia copia y el grafo es simple y conexo, con seis vértices de unión distintos. Al repetir la construcción crecen ambas partes sin alterar la familia de órdenes. Como ejemplo simple con seis órdenes también sirve $K_{3,3}$ con un puerto por vértice, como en la Sección 5.

#### Corolario 3.1

Hay exactamente dieciséis conjuntos etiquetados $F(K)$ posibles. Nueve omiten las dos permutaciones que contienen una correspondencia dada, seis omiten una permutación dada y uno contiene todo $S_3$.

**Demostración.** La Sección 2.1 determina la única forma posible de una familia de cuatro elementos. Para los otros dos tamaños la clasificación es inmediata. Reetiquetando las dos ternas por separado, podemos convertir la correspondencia prohibida de $A_4$ o la permutación ausente de $A_5$ en cualquiera que elijamos. $\square$

#### Corolario 3.2 (Unión de dos piezas)

Unamos los tres puertos derechos de un polo conexo y equilibrado de seis puertos a los tres izquierdos de otro mediante una biyección $h$. Si sus conjuntos de órdenes son $F,G$, cada orden exterior $\pi$ admite al menos $|F|+|G|-6\ge2$ órdenes intermedios distintos, con tres colores diferentes en la unión.

**Demostración.** Sean $f\in F$ y $g\in G$ los dos órdenes. Siguiendo un color de izquierda a derecha obtenemos $\pi=g\circ h\circ f$ o, de forma equivalente, $g=\pi\circ f^{-1}\circ h^{-1}$. Para cada $\pi$ esta correspondencia es una biyección de $S_3$. Entre las $|F|$ elecciones de $f$, a lo sumo $6-|G|$ pueden exigir un $g$ ausente. Quedan al menos
$$
  |F|-(6-|G|)=|F|+|G|-6\ge4+4-6=2
$$
elecciones. Para cada una, renombremos los tres colores de la unión y el color sobrante en la segunda pieza de manera que coincidan con los de la primera. $\square$

La cota inferior de dos se alcanza. Reetiquetemos dos copias de $A_4$ de modo que ambas prohíban $0\mapsto0$. Unamos etiquetas iguales y pidamos que el orden exterior $\pi$ intercambie $0$ y $1$. Necesitamos $f(0)\ne0$ y $(\pi\circ f^{-1})(0)\ne0$. La segunda condición equivale a $f^{-1}(0)\ne1$, por lo que ambas obligan a que $f(2)=0$. Quedan exactamente dos listas de imágenes, $120$ y $210$. Las dos sirven porque podemos colorear las piezas por separado antes de identificar los colores de la unión.

## 4. Cortes pequeños en un contraejemplo mínimo

Para probar el Lema 1.2, reindexemos los puertos derechos de modo que las parejas prohibidas sean $\ell_i,r_i$. Llamamos *admisible* a una coloración si los colores de la izquierda son distintos y cada pareja prohibida tiene colores diferentes. Su permutación es uno de los dos 3-ciclos.

Al abrir un corte, cada arista que lo cruza deja una posición en cada pieza. Para volver a unir las piezas debemos dar el mismo color a las dos posiciones de cada arista del corte. Comencemos por las piezas pequeñas que pueden aparecer a un lado de un corte de tamaño uno o dos.

### 4.1. Piezas con a lo sumo cuatro puertos

En una pieza equilibrada con dos puertos, (1) obliga a que los dos colores coincidan. Cualquier color común sirve. Basta unir los puertos, factorizar el grafo regular resultante y asignar ese color al factor que contiene la arista añadida. En una pieza con cuatro puertos del mismo lado, unirlos a un nuevo vértice del lado opuesto obliga a usar cuatro colores distintos. Renombrando los factores se obtiene cualquier orden de los cuatro colores.

Consideremos ahora una pieza conexa y equilibrada con dos puertos a cada lado. Elijamos uno de los dos emparejamientos entre lados y cerremos sus parejas con dos aristas $e,f$. Para realizarlo con dos colores distintos basta encontrar un emparejamiento perfecto que contenga $e$ y evite $f$. Coloreamos ese emparejamiento, factorizamos el resto cúbico y volvemos a abrir las dos aristas. Podemos renombrar los colores para obtener los dos colores distintos solicitados.

Este caso del lema de separación atribuido a Häggkvist en [2] admite una prueba breve por Hall. Sea $e=ab$ con $a$ a la izquierda. Suprimamos $a,b$ y retiremos $f$ si aún está presente. Si la condición de Hall falla para un conjunto izquierdo $S$, sea $T$ el conjunto de sus vecinos restantes junto con $b$. Entonces $|T|\le |S|$. En el grafo cerrado, sea $d_+$ el número de aristas de $S$ al complemento de $T$ y $d_-$ el número de aristas que entran en $T$ desde fuera de $S$. Solo $f$ puede contribuir a $d_+$, mientras que $e$ contribuye a $d_-$. Al restar las sumas de grados obtenemos
$$
  0\le 4(|S|-|T|)=d_+-d_-\le 1-1=0.
$$
La igualdad deja exactamente $e,f$ cruzando el corte de $S\cup T$. Pero $a$ y $b$ están en lados opuestos y la pieza original los conecta sin usar ninguna de las dos aristas de cierre. El teorema de Hall da así el emparejamiento al que añadimos $e$.

### 4.2. Cinco puertos frente a uno

Consideremos una pieza conexa con cinco puertos en un lado $X$ y un único puerto en el otro lado $Y$, en un vértice $b$. La diferencia de las sumas de grados da $4(|X|-|Y|)=5-1=4$. Por (1), el color de ese puerto en $b$ aparece dos veces entre las cinco posiciones y cada color restante aparece una vez. Llamamos *factible* a un par de posiciones del lado mayoritario si ambas pueden llevar el color repetido. Al tratar un corte de dos aristas necesitaremos que una de esas posiciones sea un extremo del corte y la otra un puerto original.

#### Lema 4.1

Si descartamos una cualquiera de las cinco posiciones, toda partición de las otras cuatro en dos conjuntos no vacíos admite un par factible con una posición en cada conjunto.

**Demostración.** Sean $d$ la etiqueta descartada y $P,Q$ las dos partes no vacías. El puerto $d$ sigue presente. Solo lo excluimos del par repetido. Buscamos primero las aristas del color del puerto en $b$. Ninguna arista ordinaria incidente en $b$ puede tener ese color y debe llevarlo exactamente un puerto de cada una de las partes $P,Q$.

Suprimamos $b$ y situemos dos vértices nuevos del lado $Y$, uno por cada parte. Conservemos todas las aristas ordinarias que evitan $b$. Para cada etiqueta de $P$ unamos su extremo al primer vértice nuevo y para cada etiqueta de $Q$ al segundo. Llamaremos *plazas* a los dos vértices nuevos. Como $|X|=|Y|+1$, las dos partes de este grafo auxiliar tienen el mismo tamaño.

![El emparejamiento para cinco puertos frente a uno. Las aristas discontinuas seleccionan una etiqueta de cada parte. En el cierre, la arista elegida de P va a b y la de Q al vértice nuevo. Los otros tres puertos, incluido d, también van al vértice nuevo. Se omiten las aristas ordinarias.](figures/slots-es.svg)

Sea $S\subseteq X$ y sea $T$ el conjunto de sus vecinos ordinarios distintos de $b$. Sean $r$ el número de plazas alcanzadas desde $S$ y $p$ el número de puertos originales en $S$, contando el descartado y los extremos coincidentes con su multiplicidad. La desigualdad de Hall es $|S|\le |T|+r$. En la pieza original las $4|S|-p$ aristas ordinarias de $S$ terminan en $T\cup\{b\}$. Como $b$ solo tiene tres incidencias ordinarias,
$$
  4|S|-p\le 4|T|+3,\qquad 4(|S|-|T|)\le p+3.
$$

Si $r=2$, entonces $p\le5$ y la diferencia es a lo sumo dos. Si $r=1$, la otra parte no es vacía y por tanto $p\le4$. La diferencia es entera y no puede superar $7/4$, así que vale a lo sumo uno.

Si $r=0$, solo $d$ puede estar en $S$. De fallar la condición de Hall tendríamos $|S|=|T|+1$ y $p=1$, con igualdad en el recuento de aristas. Toda arista ordinaria incidente en $T\cup\{b\}$ vendría entonces de $S$. Esto separaría $b$ del extremo de cualquier etiqueta de $P$, en contra de la conexidad.

Tomemos un emparejamiento perfecto. Sus aristas en las plazas eligen etiquetas $i\in P$ y $j\in Q$ con extremos distintos. Repongamos $b$ y sus aristas ordinarias. Cerremos el puerto $i$ con el puerto minoritario y unamos los otros cuatro puertos mayoritarios a un vértice nuevo. El emparejamiento sigue cubriendo cada vértice una sola vez. Sus dos aristas en las plazas cubren ahora $b$ y el nuevo vértice, respectivamente. Asignemos un color al emparejamiento y factoricemos el resto cúbico. Al abrir el cierre, $i,j$ y el puerto minoritario llevan el color del emparejamiento. Los otros tres puertos tienen colores distintos porque sus aristas coincidían en el nuevo vértice. $\square$

### 4.3. Puentes

Sea $K$ un contraejemplo al Lema 1.2 con el menor número de vértices posible. Si un conjunto $U$ de vértices contiene $p(U)$ puertos originales y $\delta(U)$ aristas cruzan su corte, entonces
$$
  4|U|=2e(U)+p(U)+\delta(U).
$$
En particular, $p(U)$ y $\delta(U)$ tienen la misma paridad. Cada lado de un puente contiene un número impar de puertos originales, lo que da las distribuciones $1+5$ y $3+3$.

En el primer caso, al abrir el puente la pieza con un puerto original queda equilibrada y tiene dos puertos. Traslademos el original al extremo opuesto del puente, que está en la misma parte que ese puerto. Por minimalidad hay una coloración admisible del polo menor y por transmisión recuperamos la pieza retirada.

En el caso $3+3$, la Sección 2.1 ya resuelve el caso de un puente mixto. En caso contrario, una pieza contiene los tres puertos originales de la izquierda y la otra los tres de la derecha. Abrir el puente deja cuatro posiciones en un mismo lado de cada pieza. Asignemos al puente el color sobrante y elijamos cualquiera de los dos órdenes cíclicos en los originales. La Sección 4.1 realiza ambas asignaciones.

### 4.4. Cortes de tamaño dos

Una vez excluidos los puentes, al retirar un corte de dos aristas quedan exactamente dos piezas conexas. En efecto, cada componente necesita al menos dos de las cuatro posiciones expuestas. Por paridad podemos elegir un lado $U$ con cero o dos puertos originales. Si no hay ninguno, $U$ es una pieza equilibrada de dos puertos. Sustituyámosla por una arista virtual entre los extremos exteriores, apliquemos la minimalidad y transmitamos el color de esa arista por $U$.

**Dos puertos originales en una pieza equilibrada.** Emparejemos cada original de $U$ con una posición del corte del lado opuesto y trasladémoslo al extremo exterior correspondiente. El exterior es conexo y menor, por lo que admite una coloración admisible por minimalidad. Si los dos colores transferidos difieren, los transmitimos por $U$ según la Sección 4.1. Si ambos extremos transferidos llevan el color $d$, están en lados opuestos, pues los tres colores originales de cada lado son distintos. Por ello están emparejados en el orden exterior. Sea $h$ el color ausente de las seis posiciones originales. En $U$ demos a los dos puertos originales el color $h$ y a las dos posiciones del corte el color $d$. La Sección 4.1 realiza este emparejamiento. Los colores del corte siguen coincidiendo con los del exterior y cambiar ambas apariciones originales de $d$ por $h$ conserva el orden.

**Cuatro posiciones del mismo lado.** Por simetría, sean $\ell_i,\ell_j$ los dos originales izquierdos, junto con dos posiciones izquierdas del corte. Sea $k$ el índice restante. La otra pieza tiene como posición minoritaria $\ell_k$ y como posiciones mayoritarias $r_i,r_j,r_k$ y los dos extremos del corte. Apliquemos el Lema 4.1 descartando $r_k$. Elijamos un par repetido formado por un extremo del corte y uno de $r_i,r_j$. Ambos y $\ell_k$ tienen el color $a$. Sean $b$ el color del otro extremo del corte y $c,d$ los colores de los originales derechos restantes.

Supongamos, intercambiando $i,j$ si es necesario, que $r_i$ repite el color $a$ de $\ell_k$. Los dos colores del corte son $a,b$ y quedan $c,d$ para $\ell_i,\ell_j$. Demos a $\ell_j$ uno de los colores $c,d$ que difiera del de $r_j$. El otro sirve en $\ell_i$ porque $r_i$ lleva el color $a$. Por último, $r_k$ tiene color $c$ o $d$, distinto del de $\ell_k$. La Sección 4.1 permite realizar estos cuatro colores distintos en $U$.

### 4.5. Un intercambio local

El último caso admite también una solución directa que solo requiere la ausencia de un puente mixto. Es la vía que sigue la inducción formal.

Con los índices de la Sección 4.4, el Lema 2.2 permite partir de una coloración de todo el polo en la que $\ell_k$ coincide con $r_i$. Esto resuelve las desigualdades en $i$ y $k$ porque los colores de cada lado son distintos. Si $\ell_j$ coincide con $r_j$, intercambiemos los colores de $\ell_i$ y $\ell_j$ en toda la pieza $U$. Por (1), cada uno de los cuatro colores aparece en una sola de sus salidas. Las posiciones del corte conservan así sus colores y el intercambio mantiene la coloración propia incluso en vértices con varias salidas. El nuevo color de $\ell_j$ difiere del de $r_j$ y ninguno de los colores intercambiados es el de $r_i$. El otro caso se obtiene invirtiendo los lados.

En un contraejemplo mínimo, de todo subconjunto propio no vacío de los vértices interiores salen al menos tres aristas ordinarias. Al tomar un solo vértice vemos que su grado ordinario es al menos tres. Como su grado total es cuatro, a lo sumo un puerto original incide en él.

## 5. Supresión de dos vértices adyacentes

Como los seis puertos tienen extremos distintos, hay al menos seis vértices. En orden seis cada vértice es extremo de un puerto y tiene grado ordinario tres. Dos aristas paralelas darían un corte de tamaño a lo sumo dos alrededor de sus extremos. Por tanto, el interior es $K_{3,3}$. Asignemos a la izquierda las etiquetas $0,1,2$ y a la derecha cualquier permutación prescrita de estos colores. Indexemos los vértices por esos colores. Pongamos el color $3$ en la diagonal y en cada arista fuera de ella el único elemento de $\{0,1,2\}$ ausente de sus dos extremos. Cada vértice recibe los cuatro colores. En particular, sirven ambos órdenes cíclicos.

En órdenes mayores, las partes tienen el mismo tamaño y cada una tiene más de tres vértices. Solo tres vértices de $R$ tienen puerto. Elijamos un vértice $y\in R$ sin puerto y sea $x\in L$ un vecino cualquiera de $y$. Solo $x$ puede tener puerto. Si lo tiene, llamémoslo $\ell_0$ reetiquetando simultáneamente ambas ternas. Sea $p$ el número de puertos originales retirados y $m$ la multiplicidad de $xy$. Al contar dos veces las aristas internas del par obtenemos
$$
  3\le\delta(\{x,y\})=8-p-2m.
$$
Como $m\ge1$, las únicas posibilidades son $m=1,2$. Sea $t=4-m$. Contando con multiplicidad, el par tiene $t$ vecinos ordinarios externos en $y$ y $t-p$ en $x$.

Suprimamos el par y llamemos $Q$ al grafo restante. Quedan $6-p$ originales, $t$ posiciones izquierdas del corte que antes conducían a $y$ y $t-p$ posiciones derechas que conducían a $x$. Cada componente de $Q$ tenía al menos tres aristas hacia el par. Por tanto,
$$
  3\,\#\{\text{componentes de }Q\}\le 2t-p\le6.
$$
Si $Q$ tiene dos componentes, entonces $(t,p)=(3,0)$ y cada componente tiene exactamente tres posiciones del corte.

Cuando $p=1$, traslademos $\ell_0$ a una posición izquierda del corte. Emparejemos las posiciones izquierdas restantes con las derechas en cualquier orden y cerremos cada par mediante una arista virtual. Para ver por qué sirve cualquier orden, supongamos que $Q$ tiene dos componentes. Las seis posiciones quedan emparejadas. Si ninguna arista virtual uniera las componentes, las tres posiciones de cada una se repartirían en parejas, lo cual es imposible. Obtenemos así un polo conexo y equilibrado con seis puertos y dos vértices menos. Por minimalidad admite una coloración admisible.

Abramos de nuevo las aristas virtuales. Cada una aporta su color una vez a la lista izquierda del corte y otra a la derecha. Sea $M$ el multiconjunto resultante. Si $p=1$, la lista izquierda contiene además el color del puerto trasladado $\ell_0$. Llamaremos *objetivo* a este patrón junto con los colores admisibles de los originales. Un objetivo es *extensible* si los $t$ colores del corte izquierdo son distintos.

Para ver por qué basta esta condición, devolvamos el puerto original a $x$ si lo habíamos trasladado. Los colores que recibe $x$ fuera de $xy$ forman ahora el multiconjunto $M$ junto con el color restituido, si lo hay. Salvo el orden, es exactamente la lista que recibe $y$. En ambos vértices faltan los mismos $4-t=m$ colores. Distribuyamos esos colores, uno por arista, entre las $m$ aristas paralelas entre $x$ y $y$.

Basta llegar a cualquier objetivo extensible. Las parejas que sirvieron para cerrar el grafo menor ya cumplieron su función al proporcionar la coloración inicial.

## 6. Cómo llegar a un objetivo extensible

Un color repetido en el corte puede impedir el último paso de la Sección 5. Intercambiar dos colores a lo largo de un camino puede eliminar la repetición, pero el mismo camino también puede alcanzar un puerto original. Por eso conservamos la información sobre los colores de las $6-p+2t-p\le12$ posiciones mientras buscamos un objetivo extensible.

### 6.1. Palabras

Ordenemos los puertos originales como $\ell_0,\ell_1,\ell_2,r_0,r_1,r_2$, omitiendo $\ell_0$ si $p=1$, y enumeremos por separado las posiciones izquierdas y derechas del corte. Normalizamos la palabra resultante tomando el mínimo lexicográfico entre las 24 permutaciones globales de colores y las reordenaciones independientes de las dos listas del corte. El orden de los originales que quedan se mantiene.

Para una palabra $z$ denotemos por $z_{<p}$ su prefijo de longitud $p$ y por $z_{\ge p}$ el resto. Antes de normalizar, los objetivos tienen la forma

$$
 z_{\ge p}\ \Vert\ \operatorname{sort}(z_{<p}\cup M)\ \Vert\ M,
 \qquad z\in\{012120,012201\}, \tag{3}
$$

donde $M$ es un multiconjunto ordenado de $t-p$ colores, la unión conserva las multiplicidades y $\Vert$ denota concatenación. Las dos cadenas representan las dos asignaciones cíclicas posibles con las etiquetas izquierdas originales en orden. Para que el objetivo sea extensible, la lista central debe tener $t$ colores distintos.

Solo reordenamos las posiciones del corte para *describir* las incidencias reales. No suponemos ninguna simetría del interior. Podemos indexar una realización de una órbita mediante su representante. Tras los intercambios a lo largo de caminos, normalizamos de nuevo la palabra. Esto basta porque (3) y la posibilidad de extender el objetivo solo dependen de los multiconjuntos indicados del corte.

### 6.2. Regla de exclusión

Supongamos que las palabras de $E$ no pueden aparecer. En una palabra candidata $s$ elijamos dos colores distintos $a,b$. Consideremos todos los emparejamientos de las posiciones de esos colores que satisfagan

$$
 \text{colores iguales en los extremos}\quad\Longleftrightarrow\quad
 \text{lados opuestos de la bipartición}. \tag{4}
$$

Si para *cada* emparejamiento de este tipo existe *algún subconjunto no vacío* de sus pares cuyo intercambio lleva $s$ a $E$ tras normalizar, entonces $s$ tampoco puede aparecer. En cada par elegido intercambiamos $a$ y $b$ en sus dos extremos.

En una coloración que realiza $s$, sigamos las aristas de colores $a,b$ incluyendo las incidencias expuestas. Cada vértice interior tiene una arista de cada color. Las componentes son por tanto ciclos y caminos entre puertos. Un camino entre lados opuestos tiene un número impar de aristas, contando las dos incidencias expuestas, por lo que los colores de sus extremos coinciden. Un camino entre posiciones de un mismo lado tiene longitud par y los colores de sus extremos difieren. Dos puertos en un vértice dan el ejemplo más corto del segundo caso.

El emparejamiento real satisface (4). Los caminos son disjuntos e intercambiar los dos colores en cualquier subfamilia conserva una incidencia de cada color en cada vértice. La hipótesis se aplica en particular a este emparejamiento. La subfamilia indicada produciría una palabra de $E$, lo que contradice su exclusión. Queda probada la regla. En el trabajo anterior del autor sobre recoloración ponderada [11] se elegían componentes alternantes para controlar el peso con un tamaño de clase prescrito. Aquí la elección depende solo de los colores de sus extremos.

**Los dos casos con $t=2$.** En un objetivo que no se extiende, los dos colores izquierdos del corte coinciden, digamos en $a$. Toda posición derecha del corte tiene también color $a$. Si $a$ es un color original, sea $b$ el color sobrante. Ningún extremo tiene color $b$, de modo que ambos extremos izquierdos del corte deben emparejarse con extremos derechos de color $a$. A lo sumo uno de estos puede ser original. Si $a$ es el color sobrante, entonces $p=0$, pues un original trasladado tendría que llevar $a$. Elijamos cualquier color original $b$. Ahora un extremo izquierdo del corte puede emparejarse con un extremo derecho del corte de color $a$ o con el único original izquierdo de color $b$. También en este caso al menos un camino une los dos cortes.

Intercambiemos los colores a lo largo de ese camino. En cada corte una aparición de $a$ pasa a ser $b$ y los originales quedan intactos. Si se trasladó un puerto, queda un $a$ a la izquierda para ese puerto. El objetivo resultante se extiende. Por ejemplo, con $p=0$ la palabra $012120\mid00\mid00$ se convierte en $012120\mid03\mid03$ cuando $b=3$.

### 6.3. Por qué basta un solo perfil

Basta tratar $(3,0)$. A estas alturas solo necesitamos una coloración propia de $Q$ que realice un objetivo. Podemos añadir piezas disjuntas con dos puertos, pues el argumento de caminos de la Sección 6.2 se aplica componente por componente. Para cada pieza tomemos dos vértices unidos por tres aristas paralelas, con un puerto en cada vértice. Los colores de los dos puertos siempre coinciden y podemos elegir libremente su color común.

Si $p=1$, añadamos una pieza de este tipo. Etiquetemos su extremo izquierdo como $\ell_0$ y contemos el derecho como una posición derecha adicional del corte. Démosle inicialmente el color del puerto trasladado. Ahora la terna original de la izquierda está completa y las dos listas del corte coinciden como multiconjuntos. Independientemente de lo anterior, si $t=2$ añadamos una pieza de dos puertos y contemos sus extremos como una posición adicional en cada corte. Así obtenemos un objetivo de perfil $(3,0)$.

Supongamos que hemos recoloreado el grafo ampliado hasta obtener un objetivo extensible. Retiremos primero la pieza que contribuye a ambos cortes, si existe. De las dos listas desaparece el mismo color, por lo que siguen siendo iguales y sin repeticiones. Si añadimos la pieza que lleva $\ell_0$, su extremo derecho del corte tiene el color actual de $\ell_0$. Al retirarla queda exactamente una aparición adicional de ese color en el corte izquierdo, como requiere el puerto trasladado. El objetivo resultante en $Q$ es, por tanto, extensible. Basta que los colores de ambos extremos de cada pieza añadida sigan coincidiendo, aunque hayan cambiado con los intercambios.

### 6.4. Un camino a la vez

Veamos cómo comprobar a mano el caso $(3,0)$. Podemos permutar simultáneamente los tres índices en ambas estrellas, invertir izquierda y derecha en todas partes y renombrar los colores. Las tres operaciones conservan la regla de emparejamiento (4) y la condición de que las dos ternas originales realicen un orden cíclico. Solo cambian los índices, así que no tienen por qué provenir de automorfismos de $Q$.

Normalicemos las ternas originales a $012,120$. En el multiconjunto común del corte, el color sobrante es $3$. Si los colores del corte son distintos, el multiconjunto contiene $3$ o lo omite. Si un color aparece dos veces, el sobrante puede faltar, aparecer una vez o repetirse. Si los tres coinciden, el color común es original o sobrante. Salvo simetrías, son siete posibilidades. En efecto, los desplazamientos cíclicos simultáneos de los índices y un cambio compensatorio de colores rotan $0,1,2$. Al invertir los lados se invierte el orden cíclico, de modo que una transposición de dos colores originales y una reindexación recuperan $012,120$. Podemos así permutar libremente los tres colores originales en el multiconjunto común del corte.

La Tabla 2 enumera los siete objetivos $A,B,C,D,J,K,L$ y cinco palabras intermedias. En la columna de caminos, los números $0,\ldots,5$ indican en orden las *posiciones* originales, desde $\ell_0$ hasta $r_2$. Escribimos $x_i,y_i$ para indicar posiciones izquierda y derecha del corte de *color* $i$. Por ejemplo, $1x_3\to I$ significa que intercambiar los colores del camino entre la posición 1 y un extremo izquierdo del corte de color 3 produce la fila $I$ salvo simetrías. En la fila $J$, $(1,3)$ designa el camino cuyos extremos son las posiciones originales 1 y 3.

*Tabla 2. Intercambios de un camino en el perfil ampliado.*

| Fila | Originales | Corte izq. | Corte der. | Colores | Camino y destino |
|---|---|---|---|---|---|
| $A$ | 012 120 | 012 | 012 | -- | se extiende |
| $B$ | 012 120 | 013 | 013 | -- | se extiende |
| $C$ | 012 120 | 001 | 001 | 03 | $x_0y_0\to B$ |
| $D$ | 012 120 | 033 | 033 | 13 | $x_3y_3\to B$ |
| $E$ | 012 123 | 013 | 001 | 03 | $0y_0\to B$, $5y_0\to B$ |
| $F$ | 012 123 | 123 | 012 | 03 | $0x_3\to B$, $0y_0\to A$ |
| $G$ | 001 123 | 123 | 001 | 03 | $1x_3\to E$, $1y_0\to F$ |
| $H$ | 001 123 | 223 | 002 | 12 | $2x_2\to G$, $x_2y_2\to G$ |
| $I$ | 012 123 | 113 | 011 | 01 | $1y_1\to H$, $x_1y_1\to E$ |
| $J$ | 012 120 | 003 | 003 | 13 | $(1,3)\to C$, $1x_3\to I$ |
| $K$ | 012 120 | 000 | 000 | 01 | $x_0y_0\to C$ |
| $L$ | 012 120 | 333 | 333 | 03 | $x_3y_3\to D$ |

¿Por qué debe aparecer alguno de los caminos indicados? En las filas $C,D,L$, los extremos izquierdos repetidos del corte tienen a lo sumo una pareja posible fuera del corte derecho. En $K$, los tres extremos izquierdos del corte solo tienen dos parejas de ese tipo, las posiciones 1 y 5. En cada una de estas cuatro filas hay, por tanto, un camino entre los cortes. En $E$ hay dos extremos $y_0$ y un solo $x_0$. Las otras parejas posibles de $y_0$ son las posiciones 0 y 5. En $F$ la posición 0 tiene color 0. Por (4) puede unirse a un extremo de otro color en el mismo lado, $x_3$, o a uno del mismo color en el lado opuesto, $y_0$. Estas son también las únicas parejas de la posición 1 en $G$. En $J$ la posición 1 tiene color 1 y sus dos parejas posibles son la posición 3 y $x_3$.

En $H$ la posición 2 puede unirse a $x_2$ o a la posición 3. En este último caso, los dos extremos $x_2$ deben unirse a la posición 4 y a $y_2$, en algún orden. En $I$ cada uno de los dos extremos $y_1$ necesita una pareja entre la posición 1, los dos extremos $x_1$ y el único extremo $y_0$. Al menos uno se une a la posición 1 o a $x_1$.

Para comprobar el destino, cambiemos los dos colores de los extremos y leamos las tres columnas originales como un multiconjunto de pares ordenados, con la entrada izquierda primero. Por ejemplo, el intercambio $1x_3$ en $J$ da $032,120$ con cortes $001,003$. Invirtamos los lados, intercambiemos los colores 0 y 1 y permutemos las dos últimas columnas. Obtenemos $012,123$ con cortes $113,011$, que corresponde a $I$. Cada paso lleva a una fila anterior. Las filas $C,D,E,F$ necesitan un intercambio. Las filas $G,K,L$ necesitan a lo sumo dos, $H$ a lo sumo tres, $I$ a lo sumo cuatro y $J$ a lo sumo cinco. La Sección 6.3 da ahora un objetivo extensible para el perfil original. Al reinsertar $x,y$ como en la Sección 5 llegamos a una contradicción con la minimalidad. Queda demostrado el Lema 1.2 y se completa el Teorema 1.1. $\square$

### 6.5. Una comprobación independiente de los cuatro perfiles

Para verificar la Tabla 2 necesitamos una fila por órbita de objetivos. En las filas que no se extienden directamente, todo emparejamiento permitido debe ofrecer un intercambio que lleve a una fila anterior. Partimos de ambos órdenes cíclicos y de las $4^3$ ternas ordenadas del corte para cada uno. Al ordenar cada terna y aplicar las simetrías de la Sección 6.4 quedan las siete filas objetivo. En cada una de las diez filas que requieren un intercambio, emparejamos el primer extremo disponible con cada pareja que permite (4) y repetimos el proceso con los extremos restantes. En cada uno de los 202 emparejamientos resultantes, al menos un intercambio de la tabla lleva a una fila anterior. El [companion de formalización](https://github.com/jtraverso/two-precolored-stars/blob/main/05_formalization/companion-es.pdf), disponible en el repositorio del proyecto, registra esta comprobación por separado del cálculo siguiente.

Para una comprobación independiente conservamos los cuatro perfiles y mantenemos fijos los índices originales. En cada perfil CERTO [16] construye su propia lista $T$ de objetivos antes de leer las exclusiones. Para cada uno de los dos órdenes cíclicos de (3) recorre las $4^{t-p}$ listas ordenadas de colores de las aristas virtuales. Copia cada lista en ambos cortes y, si $p=1$, añade el color trasladado al corte izquierdo. Normaliza cada palabra como en la Sección 6.1 y conserva un representante de cada órbita. En esta enumeración aparece todo multiconjunto de tamaño $t-p$. Un objetivo es extensible precisamente cuando su corte izquierdo contiene $t$ colores distintos.

Supongamos que no aparece ningún objetivo extensible. Sea $E_0$ el conjunto de esos objetivos extensibles. En la ronda $j+1$ el certificado especifica una palabra y dos colores para cada exclusión propuesta. El verificador empareja el primer extremo disponible con cada pareja compatible por turno y procede recursivamente con los extremos restantes. Para cada emparejamiento completo prueba subconjuntos no vacíos hasta que uno lleva a $E_j$. Solo una vez comprobadas todas las entradas de la ronda amplía $E_j$ a $E_{j+1}$. Este orden impide que una exclusión dependa de otra de la misma ronda.

La Tabla 3 recoge los recuentos de los certificados adjuntos. Para verificar directamente las dos primeras columnas numéricas, consideremos (3). Hay dos órdenes cíclicos posibles. Una vez fijadas las tres etiquetas izquierdas, el multiconjunto $M$ de tamaño $t-p$ dispone de cuatro colores, lo que da $2\binom{t-p+3}{3}$ elecciones de orden y multiconjunto. Estas elecciones representan órbitas distintas. Incluso si $p=1$, las posiciones restantes $\ell_1,\ell_2$ fijan los colores $1,2$. La posición del color $1$ entre los tres originales derechos distingue los dos órdenes cíclicos. Conocido el orden, las demás posiciones derechas fijan el color $0$ y solo queda $3$ como color sobrante. Por tanto, un cambio de nombres que lleve un objetivo a otro fija los cuatro colores y conserva $M$.

Para $p=0$ elegimos $t$ colores distintos entre cuatro para obtener un objetivo extensible. Para $p=1$ elegimos $t-1$ entre los tres colores distintos del trasladado. Los recuentos de objetivos extensibles son, respectivamente, $2\binom{4}{t}$ y $2\binom{3}{t-1}$.

*Tabla 3. Exclusiones en los cuatro perfiles de corte.*

| $(t,p)$ | Órbitas | Extensibles | Exclusiones extra | Emparejamientos | Subconjuntos |
|---|---:|---:|---:|---:|---:|
| $(3,0)$ | 40 | 8 | 63 | 1,174 | 7,594 |
| $(2,0)$ | 20 | 12 | 8 | 48 | 128 |
| $(3,1)$ | 20 | 6 | 20 | 116 | 376 |
| $(2,1)$ | 8 | 6 | 2 | 4 | 4 |
| Total | 88 | 32 | 93 | 1,342 | 8,102 |

En la primera fila hay que excluir $40-8=32$ objetivos. De las 63 exclusiones adicionales, 32 corresponden a esos objetivos y 31 a palabras intermedias. El verificador comprueba que cada objetivo normalizado pertenezca al conjunto final de palabras excluidas. Este último paso importa porque contar las exclusiones no basta para detectar que se ha omitido un objetivo.

La prueba finita llega así a la misma conclusión para cada perfil sin la ampliación de la Sección 6.3 ni las simetrías adicionales de la Tabla 2.

## 7. Seis vértices y seis paletas

En un puerto prescribimos un color y preguntamos dónde podía volver a aparecer. En un vértice al que le faltan dos incidencias, especificar los dos colores ausentes equivale a especificar los dos presentes. ¿Podemos dar un par distinto a cada uno de esos vértices? La *paleta* de un vértice es el conjunto de colores que inciden en él. Con cuatro colores hay seis paletas posibles de tamaño dos. Todos los vértices de grado cuatro reciben la misma paleta completa.

Las coloraciones que distinguen vértices [7] exigen distinguirlos a todos y el índice de paletas [8] minimiza el número de paletas. Para grafos simples, Balister, Kostochka, Li y Schelp [12, Teorema 1] acotan por dos la diferencia entre las multiplicidades de paletas de igual tamaño en una coloración óptima para su objetivo. Esa desigualdad por sí sola permite las multiplicidades $2,2,1,1,0,0$. Para obtener las seis paletas separaremos los colores en dos pares y haremos que cuatro vértices reciban un color de cada par.

#### Teorema 7.1

Sea $H$ un multigrafo bipartito finito y conexo con exactamente seis vértices de grado dos y todos los demás de grado cuatro. Existe una coloración propia de aristas con cuatro colores que asigna paletas distintas a los seis vértices si y solo si $|V(H)|$ es impar.

**Demostración.** Si aparecen las seis paletas, cada color figura en tres de ellas. También aparece en cada vértice de grado cuatro. Como cada clase de color es un emparejamiento, el número de vértices incidentes en sus aristas es par. Ese número es
$$
  3+(|V(H)|-6)=|V(H)|-3,
$$
lo que obliga a que $|V(H)|$ sea impar.

Recíprocamente, supongamos que el orden es impar. Sean $t$ el número de los seis vértices que están a la izquierda y $n_L,n_R$ los números de vértices de grado cuatro en cada lado. Al igualar las dos sumas de grados obtenemos
$$
  4n_L+2t=4n_R+2(6-t),\qquad n_L-n_R=3-t.
$$
Como $n_L+n_R=|V(H)|-6$ es impar, también lo es $n_L-n_R$. Por tanto, $t$ es par. Salvo intercambio de lados, los seis vértices se distribuyen como $2+4$ o $0+6$. Elijamos $x,y$ en el lado con dos vértices en el primer caso y dos cualesquiera de los seis en el segundo. Los otros cuatro vértices, que denotamos por $U$, quedan en un mismo lado.

Queremos asignar a $x$ la paleta $\{a,b\}$ y a $y$ la paleta $\{c,d\}$. En cada vértice de $U$ queremos un color de cada par. Primero repartimos las aristas en dos grupos, rojo para $a,b$ y azul para $c,d$. Los grados rojos que buscamos son dos en $x$, cero en $y$, uno en $U$ y dos en cada vértice de grado cuatro.

Todos los grados son pares. Al cortar un recorrido euleriano en $x,y$ obtenemos dos recorridos entre ellos sin aristas comunes. Suprimamos los tramos cerrados para obtener dos caminos disjuntos en aristas. Ambos tienen longitud par porque $x,y$ están en un mismo lado. Demos a cada arista peso $1/2$. En cada camino, comenzando en $x$, cambiemos los pesos a $1,0,1,0,\ldots,1,0$. Cada camino suma $1/2$ en $x$ y resta $1/2$ en $y$. En un vértice interior suma y resta $1/2$ por parejas, incluso si ambos caminos pasan por él. Por tanto, los nuevos grados ponderados en $x,y$ son dos y cero.

Las aristas que aún tienen peso un medio forman ahora un subgrafo de grados pares. Descompongámoslo en ciclos, todos de longitud par, y alternemos pesos cero y uno en cada ciclo. Llamemos rojas a las aristas de peso uno y azules a las restantes. En el grafo rojo $x$ tiene grado dos y $y$ grado cero, y en el azul estos papeles se invierten. Cada vértice de $U$ tiene grado uno en cada grafo. Cada vértice de grado cuatro original tiene grado dos en ambos.

Tanto en el grafo rojo como en el azul, los vértices de $U$ tienen grado uno y todos los demás vértices no aislados tienen grado dos. Las componentes con aristas son, por tanto, ciclos y dos caminos con extremos en $U$. Alternemos $a,b$ en las componentes rojas y $c,d$ en las azules. Cada camino tiene longitud par, así que sus extremos reciben colores distintos.

Por ejemplo, si los caminos rojos emparejan $1$ con $2$ y $3$ con $4$, las clases de los colores $a$ y $b$ en $U$ pueden formar cualquiera de las particiones $13\mid24$ o $14\mid23$. Invertir los colores de un camino permite elegir una u otra. En general, cada emparejamiento por caminos admite dos de las tres particiones de $U$ en dos pares. Elijamos una partición roja permitida y después una azul permitida distinta. Dos particiones distintas en pares no comparten ninguna parte. Por ello cada par rojo corta a cada par azul en exactamente un vértice. Las paletas resultantes en $U$ son
$$
 \{a,c\},\quad \{a,d\},\quad \{b,c\},\quad \{b,d\}.
$$
Los vértices $x$ y $y$ reciben $\{a,b\}$ y $\{c,d\}$, respectivamente. $\square$

### 7.1. Una segunda construcción con el teorema de Hall

La elección anterior de $x,y,U$ permite también una demostración que evita elegir caminos. Asignemos cada arista a uno de sus extremos y llamémosla roja si la asignamos al izquierdo y azul si la asignamos al derecho. Un vértice $v$ de grado $d(v)$ dispone inicialmente de $d(v)/2$ plazas para las aristas asignadas. Cuando $x,y$ están a la izquierda, añadimos una plaza en $x$ y quitamos una en $y$. Cuando están a la derecha invertimos ambos cambios, porque una plaza derecha cuenta una arista azul.

Emparejemos las plazas con las aristas incidentes. Para cualquier conjunto de plazas, sea $S$ el conjunto de vértices representados en él. Sus aristas disponibles son exactamente las que tocan $S$. Si hay $e(S)$ aristas internas y $\delta(S)$ aristas que cruzan el corte, su número es
$$
 e(S)+\delta(S)=\frac12\sum_{v\in S}d(v)+\frac12\delta(S).
$$
Todo corte tiene tamaño par porque cada grado es par. Si $S$ es no vacío y propio, la conexidad implica por tanto $\delta(S)/2\ge1$. La demanda en $S$ supera la mitad de la suma de sus grados a lo sumo en uno, por lo que incluso una selección parcial de plazas satisface la desigualdad de Hall. En el conjunto completo de vértices los cambios se cancelan. El teorema de Hall empareja todas las plazas y, como su número total es $|E(H)|$, cada arista queda asignada. Los grados rojos y azules son exactamente los de la primera construcción.

Para las aristas rojas identifiquemos por parejas arbitrarias los cuatro vértices de $U$. Como están en el mismo lado, el multigrafo resultante sigue siendo bipartito y tiene grado máximo dos. Una coloración propia de aristas con dos colores da a las dos aristas de cada vértice identificado colores opuestos $a,b$. Separemos de nuevo las parejas. Ahora exactamente dos vértices de $U$ llevan $a$ y dos llevan $b$. Para las aristas azules identifiquemos entre sí los dos vértices que llevan $a$ y hagamos lo mismo para $b$. Una coloración propia con $c,d$ separa a los miembros de cada pareja roja. Al deshacer las identificaciones obtenemos cada paleta mixta una vez. A su vez, $x$ recibe ambos colores rojos y $y$ ambos azules. $\square$

## Preguntas abiertas

Un puente mixto detecta exactamente cuándo se extienden cuatro órdenes. Con cinco órdenes aparece toda correspondencia prescrita, por lo que la obstrucción afecta a una permutación completa. ¿Qué rasgo del interior distingue cinco órdenes de seis? En particular, ¿se extienden los seis si de todo subconjunto propio no vacío de los vértices interiores salen al menos tres aristas ordinarias?

Para $3,4,5$ vértices por lado, numerando primero los vértices con puerto, exactamente $1$, $159$ y $47\,091$ matrices de multiplicidades, respectivamente, satisfacen esta condición de corte. En el último caso, al permutar de manera independiente los dos vértices sin puerto de cada lado quedan $11\,895$ órbitas. La comprobación exhaustiva mediante emparejamientos de la Sección 6 del companion confirma que los seis órdenes se extienden en cada matriz.

## Verificación formal

El archivo `Paper.lean` reúne los ocho resultados numerados. Se encuentra en la subcarpeta `lean` de `05_formalization` junto con las fuentes de las demostraciones. La prueba del Lema 4.1 usa las dos plazas de la Sección 4.2. La inducción del Teorema 1.1 también admite la vía más breve de la Sección 4.5, de modo que puede prescindir de ese lema. Para el Teorema 7.1 la prueba formal sigue la construcción de la Sección 7.1.

CERTO [16] generó los cuatro certificados de la Tabla 3. Lean verifica las rondas de exclusión por reducción en el núcleo. El argumento sobre el grafo proporciona los caminos alternantes reales, ejecuta los intercambios y repone los vértices suprimidos. La formalización usa únicamente la extensionalidad proposicional, la elección clásica y la validez de los cocientes. El companion describe las comprobaciones independientes y el alcance de la compilación.

## Agradecimientos

El autor agradece profundamente a su esposa María Paz y a sus hijos Lucas, Juan Cristóbal, Francisca, Raimundo y Benjamín su amor, paciencia y apoyo.

## Uso de inteligencia artificial y herramientas computacionales

El autor utilizó ChatGPT y Codex, de OpenAI, para explorar argumentos, editar el manuscrito y desarrollar código de verificación. Una revisión con apoyo de IA sugirió la pregunta sobre los seis órdenes y señaló las referencias [17]–[19]. CERTO generó los certificados finitos. Un programa independiente en JavaScript comprobó las exclusiones y enumeró los ejemplos. Python tradujo las rondas a datos de Lean. Las pruebas formales se desarrollaron con Lean 4 y Mathlib. El autor asume la responsabilidad de las matemáticas, el código, las referencias y la presentación. Ningún sistema de IA figura como autor.

## Referencias

[1] P. Hall, [On representatives of subsets](https://doi.org/10.1112/jlms/s1-10.37.26), *Journal of the London Mathematical Society* 10 (1935), 26–30.

[2] A. J. W. Hilton and C. A. Rodger, [Edge-colouring regular bipartite graphs](https://doi.org/10.1016/S0304-0208(08)73556-4), *North-Holland Mathematics Studies* 62 (1982), 139–158.

[3] C. Kaklamanis, P. Persiano, T. Erlebach, and K. Jansen, [Constrained bipartite edge coloring with applications to wavelength routing](https://doi.org/10.1007/3-540-63165-8_205), *ICALP 1997*, LNCS 1256, 493–504.

[4] I. Caragiannis, C. Kaklamanis, and P. Persiano, [Edge coloring of bipartite graphs with constraints](https://cs.au.dk/~iannis/publ/C6-mfcs99.pdf), *MFCS 1999*, LNCS 1672, 376–386.

[5] I. Caragiannis, C. Kaklamanis, and P. Persiano, [Edge coloring of bipartite graphs with constraints](https://www.sciencedirect.com/science/article/pii/S030439750000400X), *Theoretical Computer Science* 270 (2002), 361–399.

[6] M. A. Fiol and J. Vilaltella, [Some results on the structure of multipoles in the study of snarks](https://arxiv.org/abs/1308.0480), *Electronic Journal of Combinatorics* 22 (2015), P1.45.

[7] A. C. Burris and R. H. Schelp, [Vertex-distinguishing proper edge-colorings](https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291097-0118%28199710%2926%3A2%3C73%3A%3AAID-JGT2%3E3.0.CO%3B2-C), *Journal of Graph Theory* 26 (1997), 73–82.

[8] C. J. Casselgren and P. A. Petrosyan, [Some results on the palette index of graphs](https://arxiv.org/abs/1805.00260), *Discrete Mathematics & Theoretical Computer Science* 21(3) (2019), article 11.

[9] C. J. Casselgren, K. Markström, and L. A. Pham, [Edge precoloring extension of hypercubes](https://arxiv.org/abs/1711.01066), *Journal of Graph Theory* 95 (2020), 410–444. DOI 10.1002/jgt.22561.

[10] N. Robertson, D. P. Sanders, P. Seymour, and R. Thomas, [Reducibility in the four-color theorem](https://thomas.math.gatech.edu/PAP/reduce.pdf), manuscript (1995), arXiv:1401.6481 (2014).

[11] J. P. Traverso Gianini, [Weighted edge recoloring and 1-factorization across a cut](https://doi.org/10.5281/zenodo.24521352), preprint 1.0 (2026).

[12] P. N. Balister, A. V. Kostochka, H. Li, and R. H. Schelp, [Balanced edge colorings](https://doi.org/10.1016/S0095-8956(03)00073-X), *Journal of Combinatorial Theory, Series B* 90 (2004), 3–20.

[13] J. P. Traverso Gianini, [The exact block-type spectrum in the Colbourn–Dinitz–Rosa problem](https://doi.org/10.5281/zenodo.23987251), Bicolorings of Steiner triple systems I, preprint (2026).

[14] J. P. Traverso Gianini, [A proof of the Colbourn–Dinitz–Rosa conjecture](https://doi.org/10.5281/zenodo.23987256), Bicolorings of Steiner triple systems II, preprint (2026).

[15] J. P. Traverso Gianini, [Prescribed block types and abundance in bicolored Steiner triple systems](https://doi.org/10.5281/zenodo.24201563), Bicolorings of Steiner triple systems III, preprint (2026).

[16] J. P. Traverso Gianini, [CERTO](https://github.com/jtraverso/certo-math/tree/v0.41.0), mathematical certification software, version 0.41.0 (2026).

[17] O. Marcotte and P. D. Seymour, [Extending an edge-coloring](https://doi.org/10.1002/jgt.3190140508), *Journal of Graph Theory* 14 (1990), 565–573.

[18] J. Fiala, [NP completeness of the edge precoloring extension problem on bipartite graphs](https://doi.org/10.1002/jgt.10088), *Journal of Graph Theory* 43 (2003), 156–160.

[19] K. Edwards, A. Girão, J. van den Heuvel, R. J. Kang, G. J. Puleo, and J.-S. Sereni, [Extension from precoloured sets of edges](https://doi.org/10.37236/6303), *Electronic Journal of Combinatorics* 25(3) (2018), P3.1. DOI 10.37236/6303.
