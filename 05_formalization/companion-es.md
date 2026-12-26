# Dos estrellas precoloreadas — Companion de las demostraciones

**Juan Pablo Traverso Gianini**  
Investigador independiente, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)  
Preprint 1.0 · 26 de diciembre de 2026  
[DOI 10.5281/zenodo.25645081](https://doi.org/10.5281/zenodo.25645081) · [Repositorio del proyecto](https://github.com/jtraverso/two-precolored-stars)

## Guía de las demostraciones y verificación formal

En *Extensión de dos estrellas precoloreadas en multigrafos bipartitos 4-regulares* se conocen los colores de las aristas de una estrella. ¿En qué órdenes pueden aparecer en la estrella vecina? Un solo emparejamiento perfecto puede resolver una correspondencia propuesta. Para resolver tres a la vez necesitamos saber cómo afecta a los demás colores un cambio de emparejamiento. Esta distinción surgió al trabajar en el espectro de tres colores de los sistemas de ternas de Steiner bicoloreados (CDR IV). El problema de grafos es autónomo y su demostración prescinde de hipótesis sobre sistemas de ternas.

Este companion sigue la numeración del paper. La Sección 1 vincula los ocho resultados con Lean. Las Secciones 2 y 3 comparan las pruebas y ponen a prueba las hipótesis. Las Secciones 4 y 5 explican el cálculo finito y su verificación. La Sección 6 describe un experimento independiente. Salvo indicación en contrario, las rutas son relativas a `05_formalization` en el repositorio adjunto.

## 1. Lectura de los enunciados formales

En `lean/Paper.lean` el espacio de nombres es `TwoStars.Paper`. Un polo registra los dos conjuntos de vértices, las aristas ordinarias con sus propios identificadores y dos listas de tres vértices de unión. Al insertar los dos centros y su arista común recuperamos el grafo con sus estrellas. Etiquetas distintas pueden tener el mismo extremo. Distinguir las aristas por sus identificadores es esencial cuando varias tienen los mismos dos extremos.

El tipo `Order` consta de un booleano y un índice módulo tres. El booleano es falso para las permutaciones pares. La acción sobre las etiquetas convierte un orden en su lista de imágenes. Para pertenecer al conjunto de órdenes debe existir una coloración propia que lo realice.

* **Teorema 1.1** (`theorem_1_1`). La clasificación garantiza dos órdenes de cada paridad, el criterio para que haya exactamente cuatro y la cota de cinco en ausencia de puente mixto. Para probar que se alcanzan las cotas, el enunciado cuantifica sobre cualquier cota inferior del tamaño y cada una de las tres cardinalidades posibles. Véanse `Classification.lean` y `Sharp.lean`.
* **Lema 1.2** (`lemma_1_2`). Partimos de una permutación arbitraria de las etiquetas. Una sola coloración evita las tres igualdades indicadas. Aquí confluyen la inducción y el cálculo finito.
* **Lema 2.1** (`lemma_2_1`). La correspondencia prescrita ocurre exactamente cuando, al suprimir los dos extremos indicados, queda un emparejamiento perfecto. Basta la regularidad, incluso si el interior es disconexo.
* **Lema 2.2** (`lemma_2_2`). Bajo la hipótesis de conexidad, la ausencia de ese emparejamiento produce la separación mixta con las etiquetas indicadas. Ambas implicaciones aparecen juntas en `Bridge.lean`.
* **Corolario 3.1** (`corollary_3_1`). El catálogo tiene dieciséis familias etiquetadas. Cada una aparece en interiores simples arbitrariamente grandes. En `Catalog.lean` se distinguen las nueve familias que excluyen una correspondencia, las seis que omiten una sola permutación y la familia completa.
* **Corolario 3.2** (`corollary_3_2`). Para toda unión y todo orden exterior, `Glue.lean` construye un conjunto de órdenes intermedios distintos de tamaño al menos $|F|+|G|-6$ y al menos dos. Cada uno tiene testigos a ambos lados de la unión.
* **Lema 4.1** (`lemma_4_1`). En `FiveOne.lean` un subconjunto de las cinco etiquetas representa una partición prescrita. Da igual si la etiqueta descartada pertenece a ese subconjunto. La conclusión proporciona dos etiquetas y una coloración que acredita su factibilidad.
* **Teorema 7.1** (`theorem_7_1`). Para un multigrafo bipartito conexo con los grados indicados, tener orden impar equivale a admitir una coloración cuya función de paletas sea inyectiva en los seis vértices de grado dos. En `SixPalettes.lean` se usa la asignación de incidencias de la Sección 7.1 del paper.

## 2. Por qué bastan las dos plazas

En el Lema 4.1, las dos plazas del dibujo corresponden a restricciones del emparejamiento. El conjunto formal de vértices de la derecha es $Y$ con un elemento adicional. Como el emparejamiento excluye las aristas ordinarias que llegan a $b$, podemos reutilizar el nombre $b$ para la primera plaza. La segunda es el elemento nuevo. Las aristas permitidas hacia las plazas proceden de partes distintas de la partición y el emparejamiento no puede elegirlas en el mismo vértice de $X$.

En la cota de incidencias $4(|S|-|T|)\le p+3$, la integralidad da justo lo que necesitamos. Con una plaza disponible, $p\le4$ acota el miembro derecho por siete. Sin plazas disponibles el único valor problemático es cuatro. La igualdad satura entonces todas las incidencias ordinarias de $T$ y de $b$. El extremo de cualquier etiqueta elegible queda fuera de $S$, por lo que la conexidad descarta la igualdad. Solo en este paso del argumento de Hall usamos la conexidad.

En el código, `Five.hall` prueba las desigualdades de vecindad. Las dos aristas distinguidas del emparejamiento se conservan al enviar una a $b$ y la otra al vértice nuevo. Luego `Five.paint` colorea el grafo cúbico restante y recupera las cinco etiquetas. En particular, los tres puertos no seleccionados reciben tres colores distintos porque sus aristas incidían en un vértice común. La declaración `Five.crossing` reúne ambos pasos.

La conexidad es necesaria. Tomemos una componente con tres aristas paralelas entre $x$ y $b$, con el puerto descartado en $x$ y el minoritario en $b$. Pongamos los cuatro puertos elegibles en un vértice aislado del lado $X$. Las tres aristas ordinarias obligan a que el color del puerto en $x$ coincida con el minoritario. Todo par repetido contiene el puerto descartado.

### 2.1. Una prueba del mismo lema por intercambio

La siguiente demostración explica la función de la posición descartada en términos de emparejamientos y describe a la vez la estructura de todos los pares factibles.

Un par es factible precisamente cuando sus extremos $x,z$ son distintos y al suprimir $x,z,b$ queda un emparejamiento perfecto. Tal emparejamiento es la parte ordinaria del color repetido. Recíprocamente, demos ese mismo color al emparejamiento y a los tres puertos indicados, unamos los tres puertos mayoritarios restantes a un nuevo vértice de $Y$ y factoricemos el grafo cúbico.

Estos pares satisfacen el intercambio de bases. Dados los pares factibles $P,Q$ y una posición $p\in P\setminus Q$, sustituyamos esa posición por otra de $Q$ con el mismo extremo si existe. En caso contrario tomemos la diferencia simétrica de los dos emparejamientos testigo en el grafo sin $b$. El camino alternante que parte del extremo de $p$ termina en un vértice libre solo en el segundo emparejamiento, pues ambos saturan $Y\setminus\{b\}$. El intercambio a lo largo del camino sustituye $p$ por un elemento de $Q\setminus P$.

Toda posición pertenece a algún par. Unamos esa posición a la minoritaria mediante una arista y conectemos las cuatro restantes a un nuevo vértice de $Y$. La factorización del cierre regular prueba la afirmación.

Veamos ahora que ninguna posición es obligatoria. Supongamos que $p$ pertenece a todo par factible y elijamos un testigo para $p,q$ con extremos $x,z$. En el grafo sin $b$ partamos de $x$, sigamos aristas ajenas al emparejamiento hacia $Y$ y volvamos hacia $X$ por aristas del emparejamiento. Sean $A$ y $B$ los conjuntos alcanzados en $X$ y $Y$, respectivamente, como en la Figura 1. Cada vértice alcanzado de $B$ está emparejado con un vecino de $A$. Recíprocamente, a cada vértice de $A$ salvo $x$ llegamos por su arista del emparejamiento. El emparejamiento establece así una biyección entre $B$ y $A\setminus\{x\}$, luego $|A|=|B|+1$. La búsqueda no puede alcanzar $z$ porque el regreso a $X$ debe seguir una arista del emparejamiento y $z$ está libre.

![Búsqueda alternante desde el vértice libre x. Las flechas hacia B siguen aristas ajenas al emparejamiento y las que vuelven a A siguen el emparejamiento. Las flechas gruesas marcadas con M son aristas del emparejamiento. La arista discontinua lleva al vértice suprimido b y queda fuera de la búsqueda.](figures/search-es.svg)

Si un segundo puerto tuviera su extremo en $A$, un intercambio por un camino alternante mínimo hasta ese extremo lo dejaría libre en lugar de $x$. Para otro puerto en $x$ el camino tiene longitud cero. Ambas opciones sustituyen $p$, por lo que $p$ es el único puerto de $A$. Todas las aristas ordinarias que salen de $A$ terminan en $B$ o en $b$. Los vértices de $B$ tienen cuatro incidencias ordinarias cada uno y $b$ tiene tres, lo que da

$$
 4|A|-1\le 4|B|+3=4|A|-1.
$$

La igualdad utiliza todas las aristas ordinarias incidentes en $B\cup\{b\}$. Esto separa $A\cup B\cup\{b\}$ de $z$, en contra de la conexidad.

Los pares factibles forman las bases de un matroide de rango dos sin lazos y sin elementos comunes a todas las bases. Veamos cómo funciona el intercambio tras descartar una posición $d$. Algún par factible $Q$ evita $d$. Si una posición restante $e$ solo aparece en un par $\{e,d\}$, intercambiar $d$ con un elemento de $Q$ produce un par que contiene $e$ y evita $d$. Así, todas las posiciones restantes siguen apareciendo. Si ningún par cruzara la partición dada, cada parte contendría un par factible. Intercambiemos un elemento del primer par con uno del segundo. El par resultante cruza la partición, una contradicción. $\square$

### 2.2. Otras dos elecciones de demostración

La inducción principal admite una vía más breve cuando las cuatro posiciones de una pieza quedan del mismo lado. Una vez resueltas las correspondencias individuales prohibidas, basta una correspondencia disponible a través del corte y un intercambio de dos colores dentro de la pieza. Es el argumento de la Sección 4.5 del paper. Esto explica por qué la inducción formal puede prescindir del lema de cinco puertos frente a uno.

Para la pieza equilibrada de cuatro puertos de la Sección 4.1 también hay una alternativa útil al teorema de Hall.

Una pieza conexa y equilibrada con dos puertos a cada lado permite realizar cualquiera de los dos emparejamientos entre lados con colores distintos en los pares. Para verlo cerremos los pares deseados mediante las aristas $e,f$. Unamos los extremos de $e$ por un camino simple del interior original. Este camino tiene longitud impar y evita ambas aristas añadidas. En el ciclo par que forma con $e$, añadamos una copia de cada segunda arista comenzando por $e$ y quitemos una copia de cada arista intermedia. Los grados siguen siendo cuatro y ninguna multiplicidad resulta negativa.

Factoricemos el grafo modificado. Las dos copias de $e$ pertenecen a emparejamientos perfectos distintos porque tienen los mismos extremos. La arista $f$ pertenece a un único emparejamiento, por lo que al menos uno de los dos que contienen $e$ evita $f$. En ese emparejamiento proyectemos cada copia añadida sobre su arista original. La proyección es inyectiva en el emparejamiento porque las copias paralelas comparten ambos extremos y el emparejamiento utiliza a lo sumo una. Obtenemos un emparejamiento perfecto en el grafo cerrado que contiene $e$ y evita $f$. Tras colorear el emparejamiento y factorizar el resto cúbico, al abrir $e,f$ quedan los pares deseados con colores diferentes.

Para el teorema de las seis paletas, el recorrido de la Sección 7 y la asignación de la Sección 7.1 resuelven el mismo problema de equilibrio. En Lean basta la asignación. La conexidad importa incluso en orden impar. Tomemos dos pares disjuntos de vértices unidos por una arista doble cada uno y una tercera componente formada por un camino de longitud dos con cada arista duplicada. El grafo tiene siete vértices y los grados requeridos. Cada arista doble aislada obliga a que sus dos extremos tengan la misma paleta.

## 3. Cotas ajustadas y una reducción más breve

Dos obstáculos ilustran la diferencia entre el tamaño de una familia y el número de maneras de unir dos familias. Un puente mixto puede excluir los dos órdenes que contienen una correspondencia prescrita. Si ambas piezas prohíben $0\mapsto0$, la unión identifica etiquetas iguales y el orden exterior deseado intercambia $0,1$, el primer orden $f$ no puede llevar ni $0$ ni $1$ a $0$. Las únicas posibilidades son $120$ y $210$. Se alcanza así la cota inferior absoluta del Corolario 3.2. Cuando una familia es completa, la identidad $g=\pi\circ f^{-1}\circ h^{-1}$ da también la igualdad en la cota que depende de los tamaños. Si la segunda familia es completa, sirve todo orden de la primera. Si la primera es completa, cada orden de la segunda determina un único orden intermedio.

En la prueba finita conviene distinguir dos preguntas. ¿Cuántos perfiles hay que tratar en el paper? ¿Cuántos conviene que compruebe directamente el verificador? La reducción de la Sección 6.3 del paper permite trabajar a mano solo con el perfil $(3,0)$. Un par de vértices unidos por tres aristas paralelas copia el color original que falta al corte opuesto. Otro par de este tipo amplía ambas listas del corte si $t=2$. Cada par añadido constituye una componente separada. Esto es válido porque la regla de exclusión actúa sobre caminos alternantes de un grafo ya coloreado. Aplicamos la regla después de encontrar el objetivo inicial. Aplicar la hipótesis de inducción a esta ampliación disconexa exigiría otra justificación.

Para cada color, sean $l,r$ sus números de apariciones en los dos cortes, $u$ su presencia en el original trasladado y $e$ su contribución debida al par añadido en ambos cortes. Tras la ampliación, la igualdad de los recuentos y la ausencia de repeticiones a la izquierda se escriben como
$$
 l+e=r+u+e,\qquad l+e\le1.
$$
Al cancelar términos obtenemos $l=r+u$ y $l\le1$. Todos los recuentos corresponden a la coloración *posterior* a los intercambios. Un par añadido puede cambiar de color común sin afectar al argumento.

El archivo suplementario `supplement/Checks.lean` verifica el cálculo de los dos órdenes y estas identidades de multiplicidades. La ampliación del grafo es una alternativa escrita. La prueba principal en Lean verifica directamente los cuatro perfiles. El mayor tiene doce posiciones de frontera. El ejemplo con exactamente dos órdenes intermedios prueba que la cota para la unión es óptima. El tamaño del cálculo finito es propio de esta demostración.

### 3.1. Verificación manual de la tabla breve

Para la Tabla 2 del paper basta trabajar con los tres pares ordenados de colores originales y las dos listas ordenadas del corte. Una permutación simultánea de los índices solo cambia el orden de los tres pares. Invertir los lados invierte cada par e intercambia las dos listas. Es esencial hacer ambas cosas a la vez.

A continuación se indican todos los cambios de color necesarios para leer la tabla. Escribamos $abcd$ para las imágenes de $0,1,2,3$ bajo un cambio de nombres. Tras el intercambio a lo largo del camino indicado, invirtamos primero los lados solo en la segunda opción de $J$. Después renombremos los colores y ordenemos las columnas. Las opciones de cada fila siguen el orden de la Tabla 2.

$$
\begin{array}{c|cc@{\qquad}c|cc}
 &\text{Primero}&\text{Segundo}&&\text{Primero}&\text{Segundo}\\ \hline
 C&0123&&D&0123&\\
 E&3120&0123&F&3012&3012\\
 G&0132&0132&H&0213&0123\\
 I&0213&0123&J&0321&1023\\
 K&0123&&L&0123&
\end{array}
$$

Por ejemplo, en $G$ la primera opción deja los originales izquierdos en $031$ y el corte izquierdo en $012$. El cambio de nombres $0132$ da $021$ y $013$. Los originales derechos pasan a ser $132$ y el corte derecho sigue siendo $001$. Al permutar las dos últimas columnas obtenemos $E$.

Los números máximos de intercambios restantes en las filas de $A$ a $L$, eligiendo la peor opción en cada una, son
$$
 0,\ 0,\ 1,\ 1,\ 1,\ 1,\ 2,\ 3,\ 4,\ 5,\ 2,\ 2.
$$
La cota de cinco se refiere a la reducción de frontera una vez encontrado un objetivo. Un solo intercambio puede recolorear un camino arbitrariamente largo.

El archivo `supplement/SinglePath.lean` comprueba que se cubren ambas asignaciones cíclicas con cada terna ordenada del corte y verifica las elecciones de caminos, las filas de destino y el descenso de las cotas indicadas. Una enumeración independiente en `audit/single_path.py` recorre los 202 emparejamientos etiquetados de las diez filas. Estas comprobaciones suplementarias se refieren a la tabla finita. La prueba principal sobre grafos utiliza las cuatro trazas directas que describimos a continuación.

## 4. Del intercambio en un camino al certificado

### 4.1. Por qué bastan los emparejamientos

Elijamos dos colores y orientemos sus aristas en sentidos opuestos respecto de la bipartición. Cada vértice interior tiene una arista entrante y una saliente. Al partir de un puerto entrante y seguir sucesores debemos llegar a un puerto saliente. De lo contrario, la función sucesor daría una inyección del conjunto finito de aristas alcanzables en sí mismo que omitiría la primera. La unicidad de los predecesores impide que los caminos se fusionen. Al invertir el recorrido vemos que se cubren todos los puertos salientes. Así quedan emparejados los puertos.

Intercambiar los dos colores en cualquier selección de estos caminos conserva los recuentos de colores en cada vértice interior. La palabra candidata determina qué extremos pueden emparejarse, pero el grafo determina qué emparejamiento ocurre. Los cuantificadores de la prueba reflejan esta distinción. Los dos colores se deben elegir antes de conocer el emparejamiento. El subconjunto de caminos que se intercambian puede depender del emparejamiento.

### 4.2. Qué se comprueba

En cada perfil las exclusiones iniciales son exactamente los objetivos extensibles, bajo la hipótesis provisional de que ninguno aparece. CERTO enumera los objetivos normalizados a partir de los órdenes cíclicos y los colores del corte. En cada ronda verifica cada exclusión propuesta con respecto a las rondas anteriores. Una elección válida debe funcionar para todo emparejamiento admisible. Por último comprueba que se hayan excluido todos los objetivos.

Los 88 objetivos incluyen 32 extensibles desde el inicio. Los certificados breves usan 93 exclusiones adicionales. De ellas, 56 cubren los objetivos restantes y 37 son palabras intermedias. Solo para $(3,0)$ la descomposición correspondiente es $63=32+31$. La Tabla 3 del paper recoge la enumeración etiquetada. Entre los cuatro perfiles recorre 1,342 emparejamientos y prueba 8,102 subconjuntos, deteniéndose en el primer subconjunto que funciona para cada emparejamiento.

Los certificados de referencia usaban 346 exclusiones. Los breves ahorran 253 pasos, cerca del 73 por ciento, con los mismos conjuntos de objetivos. La comparación se refiere a la longitud de los certificados adjuntos. Al verificador le basta una secuencia válida, exista o no otra más corta.

### 4.3. Cómo lee Lean una palabra

A cada clase de color le corresponde un dígito
$$
 b+64l+256r,\qquad 0\le b<64,\qquad 0\le l,r\le3,
$$
donde los bits de $b$ indican qué posiciones originales llevan ese color. El dígito vale a lo sumo $63+192+768=1023$. Ordenar los cuatro dígitos y usar la base $1024$ elimina los nombres de los colores. Si los dígitos coinciden, una sola permutación de nombres permite emparejarlos, incluso para clases vacías. Los archivos `Buckets.lean` y `Rename.lean` justifican estas operaciones.

Lean agrupa las parejas idénticas y admite una selección vacía en las sumas que enumera. Una selección vacía no puede excluir una palabra nueva, pues esta ya tendría que pertenecer al conjunto anterior. La comprobación independiente en JavaScript distingue las posiciones y solo prueba subconjuntos no vacíos. Los recuentos del paper corresponden a esta enumeración.

Para una palabra extensible, una vez restituido el original trasladado, los dos vértices suprimidos reciben el mismo conjunto de $t$ colores en sus incidencias expuestas. Los $4-t$ colores restantes se asignan a las aristas paralelas entre ellos en el mismo orden en ambos extremos. Este paso del certificado sobre palabras al grafo se demuestra en `Restore.lean` y se usa en la inducción.

## 5. Reproducción de las comprobaciones

El paquete incluye las especificaciones de CERTO 0.41.0 y los certificados guardados. Al traducir las cuatro trazas de referencia se recuperaron sus archivos originales de Lean byte por byte. Como controles negativos, en la repetición de referencia se omitió por turno cada uno de los 56 objetivos no iniciales y se probaron las 12 fusiones de rondas adyacentes. El verificador rechazó todos los cambios. Para los tres ejemplos pequeños, un cálculo independiente de satisfacibilidad prueba seis órdenes por ejemplo. Los 15 casos positivos tienen modelos y los tres negativos cuentan con refutaciones verificadas.

En las cuatro trazas abreviadas retiramos por separado cada uno de los 93 pasos. Cada supresión invalidó la prueba al mantener los demás movimientos fijos. En cambio, dos de diez fusiones de rondas adyacentes funcionaron. Por tanto, algunas exclusiones se pueden comprobar juntas. Esta prueba distingue el número de pasos de su distribución en rondas y deja abierta la posibilidad de acortar la secuencia eligiendo otros movimientos.

Los archivos que utiliza el paper son las cuatro trazas abreviadas. El programa `lean/generate_traces.py` traduce los datos de las rondas a Lean. El núcleo verifica los pasos finitos junto con los enunciados que los vinculan a coloraciones reales. La validez del argumento matemático es independiente de la búsqueda que encontró esos pasos.

La compilación limpia del proyecto usa Lean 4.35.0-rc3 con una caché de Mathlib fijada a una revisión concreta. Parte de un directorio de salida vacío y compila 95 módulos del proyecto y 13 de la dependencia fijada. La auditoría consulta 362 declaraciones, incluidos los ocho enunciados de la Sección 1. Sus únicos axiomas son la extensionalidad proposicional, la elección clásica y la validez de los cocientes. El paquete registra los hashes de las fuentes y los objetos, la salida ordenada de los axiomas y las revisiones de las herramientas. Las cinco comprobaciones suplementarias se registran por separado. El README indica los comandos para repetir las pruebas y distingue la compilación del proyecto de una reconstrucción de Mathlib.

## 6. Los seis órdenes en interiores pequeños

Este experimento aborda la pregunta final del artículo. Las ocho demostraciones son independientes del cálculo. El programa `small_interiors.py` está en la carpeta `03_reproducibility` de la raíz del repositorio.

Sea $n\in\{3,4,5\}$ el tamaño de cada parte. El corte de un solo vértice obliga a que los tres puertos de cada lado tengan extremos distintos. Numeremos primero esos vértices en el orden de los puertos. Enumeramos las matrices de enteros no negativos cuyas sumas de filas y de columnas son $3,3,3$ seguidos de $n-3$ cuatros. La entrada de la celda $(i,j)$ cuenta las aristas paralelas entre esos vértices.

Para comprobar todos los cortes, sea $X$ el conjunto de vértices izquierdos de una orilla. Sea $j$ un vértice derecho de grado $d_j$ y sea $b_j$ el número de aristas que lo unen con $X$. Si situamos $j$ en esa orilla, cruzan $d_j-b_j$ aristas, y si lo situamos en la opuesta cruzan $b_j$. Como podemos elegir la posición de cada vértice derecho por separado, para cada $X$ propio no vacío el corte mínimo tiene tamaño
$$
\sum_j\min(b_j,d_j-b_j).
$$
Al tomar complementos basta examinar una o dos filas. Si $X$ es vacío o contiene todo el lado izquierdo, en un corte con ambas orillas no vacías cruzan todas las aristas de al menos un vértice. Conservamos las matrices para las que cada corte examinado tiene tamaño al menos tres.

Para cada orden permutamos las tres primeras columnas de modo que los puertos correspondientes tengan el mismo índice. Cada color de puerto empareja todos los vértices salvo sus dos extremos. El cuarto color empareja todos los vértices. La matriz debe ser, por tanto, suma de tres matrices de emparejamiento que omiten cada una su propio par y de una matriz de permutación. Recíprocamente, en cada celda asignamos las contribuciones de los sumandos a aristas paralelas distintas. Cada sumando determina así su clase de color, lo que prueba la suficiencia.

Obtenemos $1$, $159$ y $47\,091$ matrices. Para $n=5$, los intercambios independientes de las dos últimas filas y las dos últimas columnas dan $9$ órbitas de tamaño uno, $231$ de tamaño dos y $11\,655$ de tamaño cuatro. En total son $11\,895$ órbitas. El programa prueba los seis órdenes en cada matriz etiquetada con independencia de su órbita. Las $283\,506$ pruebas dan resultado positivo.

**Uso de herramientas computacionales.** El autor utilizó ChatGPT y Codex como apoyo para desarrollar demostraciones, programas de verificación y la exposición. Los documentos adjuntos distinguen las alternativas escritas, las declaraciones verificadas y las pruebas computacionales. El autor es responsable de los argumentos y su presentación.
