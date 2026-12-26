# Dos estrellas precoloreadas — Guía de las pruebas

**Juan Pablo Traverso Gianini**  
Investigador independiente, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)  
Preprint 1.0 · 26 de diciembre de 2026  
[DOI 10.5281/zenodo.25645081](https://doi.org/10.5281/zenodo.25645081) · [Repositorio del proyecto](https://github.com/jtraverso/two-precolored-stars)

## Cómo seguir la demostración

Los ocho enunciados aparecen en `Paper.lean` bajo `TwoStars.Paper`. Las rutas siguientes parten de `05_formalization/lean`. El paper cuenta una sola vez cada permutación, aunque varias coloraciones la realicen.

**Teorema 1.1** (`theorem_1_1`). Apliquemos el Lema 1.2 a los órdenes ausentes de una paridad dada. Dos órdenes ausentes de paridad opuesta coinciden en una correspondencia. El Lema 2.2 convierte esa obstrucción en un puente mixto. Los ejemplos y la sustitución de cada arista por una pieza de dos puertos prueban que las cotas se alcanzan en grafos simples arbitrariamente grandes.

**Lema 1.2** (`lemma_1_2`). Secciones 4–6. Primero reducimos los cortes pequeños y luego suprimimos dos vértices vecinos. El caso base de seis vértices es el grafo bipartito completo entre dos ternas. En el último paso, un objetivo con colores distintos en el corte izquierdo permite reponer ambos vértices. La tabla escrita usa un camino a la vez tras la ampliación. Lean verifica por exclusión los cuatro perfiles originales.

**Lema 2.1** (`lemma_2_1`). Suprimamos los dos extremos de los puertos. El color prescrito se restringe a un emparejamiento perfecto. Recíprocamente, cerramos los cuatro extremos restantes con dos vértices nuevos y factorizamos el resto cúbico. Aquí podemos prescindir de la conexidad.

**Lema 2.2** (`lemma_2_2`). Una obstrucción minimal de Hall da un conjunto equilibrado con una única arista que cruza el corte. La conexidad descarta que no haya cruces. Para la implicación inversa aplicamos la identidad de incidencias (1) en el lado indicado del puente.

**Corolario 3.1** (`corollary_3_1`). Reetiquetemos los ejemplos de la Tabla 1 por separado a cada lado. Hay nueve maneras de prohibir una correspondencia, seis de omitir una permutación y una familia completa. Cada familia etiquetada se puede realizar en tamaños arbitrariamente grandes.

**Corolario 3.2** (`corollary_3_2`). Un orden exterior prescrito determina el segundo orden a partir del primero mediante una biyección. La cota de la intersección cuenta órdenes intermedios distintos. El ejemplo que alcanza dos se verifica por separado en `supplement/Checks.lean` dentro de `05_formalization`.

**Lema 4.1** (`lemma_4_1`). En `FiveOne.lean` las dos plazas seleccionan una etiqueta de cada parte. La etiqueta descartada sigue en el grafo. Sin plazas disponibles, la igualdad en la cota de grados desconectaría la pieza. La inducción formal también puede usar el intercambio de la Sección 4.5.

**Teorema 7.1** (`theorem_7_1`). Cada color debe incidir en un número par de vértices. Recíprocamente, la construcción de Hall de la Sección 7.1 asigna las incidencias antes de que dos coloraciones sucesivas con dos colores separen las paletas. El recorrido euleriano de la Sección 7 es una demostración escrita alternativa.

## Evidencia

Las cuatro trazas y su verificación están en `05_formalization/audit`. Allí se registran la compilación limpia del proyecto y la salida de axiomas en `freeze.json` y `lean.log`. Cinco comprobaciones suplementarias cubren el ejemplo óptimo de unión, la cancelación y la tabla breve. El companion explica el alcance de cada comprobación.
