# Extending Two Precolored Stars in 4-Regular Bipartite Multigraphs

**Juan Pablo Traverso Gianini**  
Independent researcher, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)  
Preprint 1.0 · December 26, 2026  
[DOI 10.5281/zenodo.25645081](https://doi.org/10.5281/zenodo.25645081) · [Project repository](https://github.com/jtraverso/two-precolored-stars)

## Abstract

A proper four-edge coloring of a 4-regular bipartite multigraph can realize any assignment of four distinct colors at one vertex. At a neighbor joined to it by a single edge, in which of the six orders can the remaining three colors appear? Testing each prescribed pair of edges separately can miss an obstruction to realizing all three pairs together. We prove that if deleting the two vertices leaves a connected graph, at least two even and two odd orders extend. Exactly four extend if and only if a bridge of the remaining graph separates the six exposed ends into two triples, each meeting both sides of the bipartition. Otherwise at least five extend. Both bounds are sharp for arbitrarily large simple graphs. The last step of the proof reduces to twelve boundary positions. Starting from a target coloring there, at most five switches along alternating paths suffice to restore the two deleted interior vertices. We also show that in a connected bipartite multigraph with six vertices of degree two and all others of degree four, the six vertices can receive distinct pairs of colors in a proper four-edge coloring exactly when the order is odd.

**Keywords.** Edge precoloring extension, bipartite multigraphs, alternating paths, palettes.  
**2020 Mathematics Subject Classification.** 05C15, 05C70.

## 1. The order at the second star

A proper four-edge coloring of a 4-regular bipartite multigraph partitions its edges into four perfect matchings. Hall's theorem [1] supplies the first matching. Removing it leaves a regular bipartite multigraph of degree three, and repeating the argument gives the other three. We can therefore prescribe the colors of the four edges incident with any one vertex by naming the matchings in the desired order.

Now prescribe the colors at a second vertex adjacent to the first. If the vertices share just one edge, its color is already settled. A first approach is to ask, for each of the three remaining colors, which edges at the second vertex could receive it. Even a complete list of the nine possible correspondences can leave the answer undecided. In the hexagon of Figure 1 every correspondence occurs in some coloring, but the three correspondences across the single edges never occur together.

Let $u$ and $v$ be adjacent vertices of a finite 4-regular bipartite multigraph $G$ and suppose that $uv$ has multiplicity one. Delete $u,v$ and retain the six other incident edges as exposed ends, which we call *ports*. Write $K$ for the remaining graph with its ports. The three ports formerly incident with $u$ have endpoints in one part $L$ of the bipartition. Label them $\ell_0,\ell_1,\ell_2$, and label the three ports in the other part $R$ by $r_0,r_1,r_2$. The labels distinguish the ports even when their endpoints coincide.

An extension determines a permutation $\pi$ of $\{0,1,2\}$ by the rule
$$
  \pi(i)=j \quad\Longleftrightarrow\quad
  \ell_i\text{ and }r_j\text{ have the same color}.
$$
Write $F(K)$ for the set of permutations so obtained. We count each order once, regardless of the number of colorings that realize it.

A bridge of the ordinary graph of $K$ is *mixed* if its deletion leaves one component with two left ports and one right port, and the other with one left port and two right ports.

#### Theorem 1.1

Let $u,v$ be adjacent vertices joined by a single edge in a finite 4-regular bipartite multigraph $G$. Suppose that the ordinary graph $G-\{u,v\}$ is connected, and let $K$ be this graph with its six exposed ends labeled as above. Then $F(K)$ contains at least two even and at least two odd permutations. Exactly four orders extend if and only if $K$ has a mixed bridge. In its absence at least five extend. Each of $4,5,6$ occurs, and both lower bounds are attained for arbitrarily large simple graphs with six distinct attachment vertices.

The bridge in the theorem belongs to the graph left after deleting $u,v$. Paths through the two stars may bypass it in $G$. Connectivity matters here. Take three disjoint pairs of vertices with three parallel edges in each pair, and give each vertex one port. In each component the two port colors must agree. The pairing of the components then forces a single order.

![Two interiors after the stars are removed. The dashed segment on the left is the mixed bridge. In the hexagon on the right the single edges join equally indexed ports. Both drawings retain the individual ports.](figures/interiors.svg)

### 1.1. Related questions

This question arose while studying how to prescribe the numbers of blocks of each type in bicolored Steiner triple systems. The first two papers in the Colbourn–Dinitz–Rosa (CDR) series address the large-order spectrum [13] and existence at every admissible order [14]. The third treats prescribed interior counts for a fixed number of colors [15]. In ongoing work on the remaining three-color spectrum (CDR IV), a local difficulty is to reconcile color choices made on different pieces of a construction. Here we isolate the extension problem at two stars. Its hypotheses refer only to the bipartite multigraph.

Hilton and Rodger [2, Theorem 1] characterized when two specified edges of a regular bipartite multigraph can receive the same color with as many colors as the degree. Orient every edge from left to right. The obstruction is a cut of size equal to the degree that contains both edges and has all its edges directed the same way across the cut. For two spokes, one at each star, this is precisely the mixed bridge of Section 2 with the prescribed port split. To determine an order we have to realize three such correspondences in a single coloring. The hexagon shows why testing them separately falls short.

The constrained coloring problems of Kaklamanis, Persiano, Erlebach, and Jansen [3] and Caragiannis, Kaklamanis, and Persiano [4, Problem A], [5] ask how many colors suffice to extend precolorings at two vertices in opposite parts. We keep the palette at four and vary the order at the second vertex. Even two precolored edges in a regular bipartite graph can prevent extension with the original palette [9, Proposition 5.2].

For an arbitrary set of precolored edges, Marcotte and Seymour [17] compare the number of edges still to be colored in each subset with the available matching sizes summed over the colors. Even on cubic bipartite graphs, deciding whether a partial three-edge coloring extends is NP-complete [18]. Edwards et al. [19] study the case in which the precolored edges form a matching. Here the prescribed edges meet at two centers, and we count the orders that extend.

We describe a piece by the colorings it permits on its exposed ends. This is the point of view of multipoles in the study of cubic graphs [6]. In Section 6 we use a consistency test related to the signed-matching test of Robertson, Sanders, Seymour, and Thomas [10, §3]. In our setting, bipartiteness restricts the possible endpoint pairings without imposing a cyclic order on the boundary positions.

### 1.2. The boundary formulation

A pole consists of an ordinary graph and identified ports. Each port contributes one incidence at its endpoint. Throughout Sections 1–6 the ordinary graph is bipartite and the total degree at every vertex is four. A coloring assigns a color to each ordinary edge and each port, with four distinct colors at every vertex. For any color $a$, counting incidences on the two sides gives

$$
 p_L(a)-p_R(a)=|L|-|R|. \tag{1}
$$

Here $p_L(a)$ and $p_R(a)$ count the ports of color $a$ on the indicated sides. Indeed, if $m_a$ ordinary edges have color $a$, then $|L|=m_a+p_L(a)$ and $|R|=m_a+p_R(a)$. For a piece with $p_L,p_R$ ports in total, counting all incidences yields
$$
  4|L|=|E|+p_L,\qquad 4|R|=|E|+p_R,\qquad p_L-p_R=4(|L|-|R|).
$$
This last identity holds before we choose a coloring and will determine the possible shapes of a cut.

A pole with three ports on each side is balanced, meaning $|L|=|R|$. Once its three left colors are distinct, (1) puts the same three colors on the right. The unused color goes on $uv$ when the stars are restored. A global renaming puts the desired colors at $u$. Conversely, removing the stars from any extension gives exactly such a pole coloring. In either description, connectivity refers to the same ordinary graph $K$. Removing the stars exposes six ends and leaves every edge between surviving vertices in place.

#### Lemma 1.2 (Avoiding a prescribed pairing)

Let $K$ be a connected balanced six-pole with three ports on each side. For every bijection $\sigma$ between the two triples there is a proper coloring with distinct left colors such that $\ell_i$ and $r_{\sigma(i)}$ have different colors for all $i$.

To see the parity consequence, let $\pi$ be an order that avoids $\sigma$. Then $\sigma^{-1}\pi$ has no fixed point. The only two such permutations on three letters are $(012)$ and $(021)$ in cycle notation. Both are even, so the orders avoiding $\sigma$ are exactly the other two orders of its parity. If two orders of that parity were missing, choosing the third one as $\sigma$ would contradict Lemma 1.2.

We first characterize the missing entries of $F(K)$. This settles the mixed-bridge case directly and explains when equality can hold in the parity bound. Sections 4–6 prove Lemma 1.2 by induction. The only finite calculation needed for that proof uses twelve exposed positions.

Section 7 asks a related question. Can we give six degree-two vertices six different pairs of colors? In both constructions Hall's theorem allows us to decide which edges will carry a prescribed color or pair of colors before we color the remaining edges.

## 2. When one correspondence fails

#### Lemma 2.1

Let $a$ and $b$ be the endpoints of $\ell_i$ and $r_j$. Some $\pi\in F(K)$ satisfies $\pi(i)=j$ if and only if the ordinary graph $K-\{a,b\}$ has a perfect matching.

**Proof.** This equivalence does not require connectivity. Suppose the ports have the same color. Distinctness on each side excludes that color from all four other ports. Every vertex except $a$ and $b$ must therefore see the color on an ordinary edge, and those edges form the required matching.

Conversely, give a perfect matching of the indicated graph and the two specified ports one color. At every vertex three incidences remain. Attach the two remaining left ports to a new right vertex, the two remaining right ports to a new left vertex, and join the new vertices. The resulting cubic bipartite multigraph splits into three perfect matchings. The edge between the new vertices takes one color at both ends, leaving the same two distinct colors on the two pairs of ports. Opening the construction finishes the coloring. $\square$

#### Lemma 2.2

No order in $F(K)$ sends $i$ to $j$ if and only if some mixed bridge has a component whose original ports are $r_j$ and the two left ports other than $\ell_i$.

**Proof.** By Lemma 2.1 and Hall's theorem, failure gives an inclusion-minimal deficient set $S\subseteq L\setminus\{a\}$ in the graph with $a,b$ deleted. Its neighborhood $T$ there has size $|S|-1$, since deleting any member of $S$ leaves a set satisfying Hall's inequality. Put $U=S\cup T\cup\{b\}$. This set has equal side sizes. Every edge leaving it runs from $T\cup\{b\}$ to $L\setminus S$.

Let $p_L(U)$ and $p_R(U)$ count the original ports in $U$, let $e(U)$ be its number of ordinary internal edges, and let $\delta(U)$ count crossing edges with multiplicity. The two degree sums are
$$
\begin{aligned}
4|S|&=e(U)+p_L(U),\\
4(|T|+1)&=e(U)+p_R(U)+\delta(U).
\end{aligned}
$$
The left sides are equal. Subtraction gives

$$
  \delta(U)=p_L(U)-p_R(U)\le 2-1=1. \tag{2}
$$

The inequality uses the positions of $a$ and $b$. At most two left ports lie in $U$, whereas $r_j$ belongs to $U$. As $b$ lies inside and $a$ outside, connectivity gives $\delta(U)\ge1$. We must have $\delta(U)=1$, $p_L(U)=2$, and $p_R(U)=1$. The unique crossing edge is the required bridge.

Conversely, open such a bridge at the component $U$ in the statement. Its three original ports contribute a left surplus of one. Including the cut position must give a multiple of four, so that position is on the right and the piece is balanced. If $r_j$ had the color of $\ell_i$, neither left port in $U$ could carry that color. Equation (1) rules this out. $\square$

To recover the cut in [2], put $u$ on the shore $U$ of the bridge and $v$ on the other shore. In $G$ the crossing edges are the bridge, $\ell_i$, $r_j$, and $uv$, all directed into $U\cup\{u\}$. Conversely, in any directed four-edge cut containing the two spokes, their heads $u,b$ lie together and their tails $a,v$ lie opposite them. The edge $uv$ already accounts for a third crossing. Since $K$ connects $a$ to $b$, the last crossing is an ordinary edge. Removing it separates the ports exactly as in Lemma 2.2.

### 2.1. Equality in the parity bound

Suppose a mixed bridge forbids the entry $i\mapsto j$. Any second mixed bridge lies entirely in one component of the first deletion. The three labels in the opposite component stay together when the second bridge is removed. Since each new side contains exactly three labels, the two splits coincide. By Lemma 2.2, this is the only forbidden entry.

Let $\pi(i)\ne j$ and choose the index $k$ outside $\{i,\pi^{-1}(j)\}$. There are just two orders sending $k$ to $\pi(k)$. The one other than $\pi$ interchanges the images of the two remaining indices and sends $i$ to $j$. Lemma 2.2 guarantees an order with $k\mapsto\pi(k)$, so that order must be $\pi$. The two orders avoiding any prescribed pairing differ by a 3-cycle, so at most one uses $i\mapsto j$. This proves avoidance in the mixed case independently of the reduction in Sections 4–6.

For the converse, suppose exactly four orders extend. The parity bound from Lemma 1.2 leaves one missing order of each parity. Write them as $\pi$ and $\rho$. The odd permutation $\rho^{-1}\pi$ is a transposition and fixes exactly one index $i$. Hence $\pi(i)=\rho(i)=j$ for some $j$. The only two ways to complete this entry are precisely $\pi$ and $\rho$, so Lemma 2.2 gives a mixed bridge.

## 3. Sharp examples and all labeled families

Use one row per left vertex and one column per right vertex. The following three matrices specify ordinary edge multiplicities.

$$
 A_4=\begin{pmatrix}2&0\\1&2\end{pmatrix},\qquad
 A_5=\begin{pmatrix}1&2&0\\0&1&2\\2&0&1\end{pmatrix},\qquad
 A_6=(1).
$$

The subscript gives $|F(K)|$. Figure 1 shows the first two interiors. In Table 1, $001$ in the left column means that $\ell_0,\ell_1$ are attached to $L_0$ and $\ell_2$ to $L_1$. In the last column, $102$ denotes the image list $(1,0,2)$.

*Table 1. Port endpoints and attainable image lists.*

| Interior | Left endpoints | Right endpoints | Orders |
|---|---|---|---|
| $A_4$ | 001 | 011 | 012, 021, 102, 201 |
| $A_5$ | 012 | 012 | 021, 102, 120, 201, 210 |
| $A_6$ | 000 | 000 | all six |

In $A_4$ the edge $L_1R_0$ is a mixed bridge. It forbids $2\mapsto0$, which accounts for the two omissions. In $A_6$ the single edge takes the spare color.

For $A_5$, suppose the identity extends and write $c_i$ for the common port color at $L_i,R_i$. Let $d$ be the spare color. Indices are taken modulo three. The two edges from $L_i$ to $R_{i+1}$ must use the two colors outside $\{c_i,c_{i+1}\}$, namely $c_{i+2}$ and $d$. The single edge $L_iR_i$ would then have to carry two different colors, $c_{i+1}$ at its left endpoint and $c_{i-1}$ at its right endpoint. Since the hexagon has no bridge, the other five orders all extend. Each individual entry appears in two orders in $S_3$, so every entry remains possible.

### 3.1. Simple interiors

The construction in the proof of [9, Proposition 5.2] uses copies of a complete bipartite graph with one edge removed. Here we use the same observation to preserve all boundary orders at once. Delete an edge from $K_{4,4}$ and retain a port at each end. Equation (1) forces their colors to agree. Conversely, closing the ports and naming the factor containing the restored edge gives any desired common color.

Replace each ordinary edge by a fresh copy of this two-port graph. Attach the old left endpoint to the right end of the copy and the old right endpoint to the left end. Each old coloring extends through the copies. Conversely, the two attachment edges of any copy have the same color, so contracting them back to a single edge recovers an old coloring. Thus the replacement preserves $F(K)$ in both directions.

To separate coincident port endpoints, attach a fresh copy to each port as well. Join its opposite end to the old endpoint and leave its end on the original side exposed. The same transmission argument keeps every port color. Each old edge now runs through its own copy, so the graph is simple and connected, with six distinct attachment vertices. Repeating the construction increases both part sizes and preserves the whole family of orders. For a simple six-order example one can also take $K_{3,3}$ with one port per vertex, as in Section 5.

#### Corollary 3.1

There are exactly sixteen possible labeled sets $F(K)$. Nine omit the two permutations containing a specified entry, six omit a specified permutation, and one contains all of $S_3$.

**Proof.** Section 2.1 gives the only possible shape of a four-element family. The other two sizes are immediate. Independent relabeling of the two triples moves the forbidden entry of $A_4$ or the missing permutation of $A_5$ to any desired one. $\square$

#### Corollary 3.2 (Joining two pieces)

Join the three right ports of one connected balanced six-pole to the three left ports of another by a bijection $h$. If their order sets are $F,G$, every outer order $\pi$ extends with distinct colors at the join in at least $|F|+|G|-6\ge2$ different intermediate orders.

**Proof.** Let $f\in F$ and $g\in G$ be the two orders. Following a color from left to right gives $\pi=g\circ h\circ f$, or equivalently $g=\pi\circ f^{-1}\circ h^{-1}$. For a fixed $\pi$ this correspondence is a bijection on $S_3$. Among the $|F|$ choices of $f$, at most $6-|G|$ can require a missing $g$. At least
$$
  |F|-(6-|G|)=|F|+|G|-6\ge4+4-6=2
$$
choices remain. For each, rename the three joining colors and the spare color in the second piece to agree with the first. $\square$

The lower bound of two is sharp. Relabel two copies of $A_4$ so that each forbids $0\mapsto0$. Join equal labels and let the desired outer order $\pi$ exchange $0$ and $1$. We need $f(0)\ne0$ and $(\pi\circ f^{-1})(0)\ne0$. The latter condition says $f^{-1}(0)\ne1$, so together they force $f(2)=0$. Exactly two image lists remain, $120$ and $210$. Both work because the two pieces can be colored independently before their joining colors are identified.

## 4. Small cuts in a minimum counterexample

For the proof of Lemma 1.2, reindex the right ports so that the forbidden pairs are $\ell_i,r_i$. Call a coloring *admissible* if the left colors are distinct and each forbidden pair has different colors. Its permutation is one of the two 3-cycles.

When we open a cut, each crossing edge leaves a position in each piece. To put the pieces back together we must assign the same color to the two positions of each cut edge. We begin with the small pieces that can occur on one side of a cut of size one or two.

### 4.1. Pieces with at most four ports

In a balanced piece with two ports, (1) forces the same color at both ports. Any requested common color works. Join the ports, factor the resulting regular graph, and give that color to the factor containing the added edge. For a four-port piece with all positions on one side, attaching them to one new vertex on the opposite side forces four different colors. Renaming the factors realizes any order of the four.

Now consider a connected balanced piece with two ports on each side. Choose either pairing across the sides and close its pairs with two edges $e,f$. To realize the pairing in two distinct colors, it suffices to find a perfect matching through $e$ avoiding $f$. Color this matching, factor the cubic remainder, and reopen the two edges. Renaming the colors gives any two requested distinct colors.

This instance of the separation lemma attributed to Häggkvist in [2] has a short Hall proof. Write $e=ab$ with $a$ on the left. Delete $a,b$ and remove $f$ if it survives. If Hall's condition fails for a left set $S$, let $T$ consist of its remaining neighbors together with $b$. Then $|T|\le |S|$. In the closed graph let $d_+$ count edges from $S$ to the complement of $T$ and $d_-$ edges into $T$ from outside $S$. Only $f$ can contribute to $d_+$, while $e$ contributes to $d_-$. Subtracting the degree sums gives
$$
  0\le 4(|S|-|T|)=d_+-d_-\le 1-1=0.
$$
Equality leaves precisely $e,f$ across the cut of $S\cup T$. But $a$ and $b$ are on opposite shores and the original piece connects them without either closing edge. Hall's theorem now supplies the matching to which we add $e$.

### 4.2. Five ports against one

Consider a connected piece with five ports on one side $X$ and a single port on the other side $Y$, at a vertex $b$. The difference of the degree sums gives $4(|X|-|Y|)=5-1=4$. By (1) the color at $b$ occurs twice among the five positions, and each other color occurs once. Call a pair of majority positions *feasible* if it can carry the repeated color. At a two-edge cut we will want one of these positions to be a cut end and the other to be an original port.

#### Lemma 4.1

After discarding any one of the five positions from consideration, every partition of the other four into two nonempty sets admits a feasible repeated pair crossing the partition.

**Proof.** Let $d$ be the discarded label and $P,Q$ the two nonempty parts. The port $d$ is still present. We only exclude it from the repeated pair. We seek the edges of the color at $b$ first. No ordinary edge at $b$ can have that color, and exactly one port from each of $P,Q$ must have it.

Delete $b$ and place two new vertices on the $Y$ side, one for each part. Keep all ordinary edges avoiding $b$. For each label in $P$ join its endpoint to the first new vertex, and for each label in $Q$ join its endpoint to the second. Call the two new vertices *slots*. Since $|X|=|Y|+1$, the two sides of this auxiliary graph have the same size.

![The matching problem for five ports against one. The dashed edges select one label from each part. In the closure the chosen edge from P goes to b and the chosen edge from Q goes to the new vertex. The other three ports, including d, also go to the new vertex. Ordinary edges are suppressed.](figures/slots.svg)

Let $S\subseteq X$ and let $T$ be its ordinary neighbors other than $b$. Write $r$ for the number of slots reached from $S$ and $p$ for the number of original ports on $S$, counting the discarded one and any coincident endpoints with their multiplicities. Hall's inequality is $|S|\le |T|+r$. In the original piece all $4|S|-p$ ordinary edges from $S$ end in $T\cup\{b\}$. Since $b$ has only three ordinary incidences,
$$
  4|S|-p\le 4|T|+3,\qquad 4(|S|-|T|)\le p+3.
$$

If $r=2$, then $p\le5$ and the difference is at most two. If $r=1$, the other part is nonempty, so $p\le4$. The difference is an integer and cannot exceed $7/4$, hence is at most one.

If $r=0$, only $d$ can lie on $S$. A failure of Hall would force $|S|=|T|+1$ and $p=1$, with equality in the edge count. Every ordinary edge at $T\cup\{b\}$ would then come from $S$. This separates $b$ from the endpoint of any label in $P$, contrary to connectivity.

Take a perfect matching. Its slot edges select labels $i\in P$ and $j\in Q$ with distinct endpoints. Restore $b$ and its ordinary edges. Close port $i$ against the minority port and attach the other four majority ports to one new vertex. The matching still covers every vertex exactly once. Its two slot edges now cover $b$ and the new vertex, respectively. Give the matching one color and factor the cubic remainder. When we open the closure, $i,j$ and the minority port carry the matching color. The other three ports have different colors because their edges met at the new vertex. $\square$

### 4.3. Bridges

Let $K$ be a counterexample to Lemma 1.2 with the fewest vertices. If a set $U$ of vertices carries $p(U)$ original ports and has $\delta(U)$ crossing edges, then
$$
  4|U|=2e(U)+p(U)+\delta(U).
$$
In particular $p(U)$ and $\delta(U)$ have the same parity. Each side of a bridge carries an odd number of original ports, giving the splits $1+5$ and $3+3$.

In the first case the piece with one original becomes a balanced two-port piece on opening the bridge. Move its original to the far endpoint of the bridge, which is on the same side as that original. Minimality gives an admissible coloring of the smaller pole and transmission restores the removed piece.

In the $3+3$ case a mixed bridge is already handled by Section 2.1. Otherwise one piece has all three left originals, the other all three right originals. Opening the bridge gives four positions on the same side in each piece. Give the bridge the spare color and choose either cyclic order on the originals. Section 4.1 realizes both assignments.

### 4.4. Cuts of size two

Once bridges have been excluded, deleting a two-edge cut leaves precisely two connected pieces. Indeed, each component needs at least two of the four exposed positions. Parity lets us choose a side $U$ with zero or two original ports. With none, $U$ is a balanced two-port piece. Replace it by a virtual edge between the exterior endpoints, use minimality, and transmit the color of that edge through $U$.

**Two originals on a balanced shore.** Pair each original in $U$ with an opposite cut position and move it to the corresponding exterior endpoint. The exterior is connected and smaller, so minimality supplies an admissible coloring. If the two transferred colors differ, transmit them through $U$ by Section 4.1. If both transferred ends have color $d$, they lie on opposite sides, since the three original colors on each side are distinct. They are therefore paired in the exterior order. Let $h$ be the color absent from the six original positions. In $U$ give the two original ports color $h$ and the two cut positions color $d$. Section 4.1 realizes this pairing. The cuts still match the exterior, and changing both original occurrences of $d$ to $h$ preserves the order.

**Four positions on the same side.** By symmetry take two left originals $\ell_i,\ell_j$ and two left cut positions. Write $k$ for the remaining index. The other piece has minority position $\ell_k$ and majority positions $r_i,r_j,r_k$ and the two cut ends. Apply Lemma 4.1 after discarding $r_k$ from consideration. Choose a repeated pair with one cut end and one of $r_i,r_j$. They and $\ell_k$ have color $a$. Let the other cut end have color $b$ and the remaining right originals colors $c,d$.

Suppose, after interchanging $i,j$ if necessary, that $r_i$ repeats the color $a$ of $\ell_k$. The two cut colors are $a,b$, leaving $c,d$ for $\ell_i,\ell_j$. Give $\ell_j$ whichever of $c,d$ differs from the color of $r_j$. The remaining color works at $\ell_i$ because $r_i$ has color $a$. Finally, $r_k$ has color $c$ or $d$ and hence differs from $\ell_k$. Section 4.1 realizes the four distinct colors in $U$.

### 4.5. A local exchange

The last case also has a direct solution that uses only the absence of a mixed bridge. This is the route taken in the formal induction.

With the indices of Section 4.4, Lemma 2.2 lets us start with a coloring of the whole pole in which $\ell_k$ matches $r_i$. This settles the inequalities at $i$ and $k$ because colors on each side are distinct. If $\ell_j$ matches $r_j$, transpose the colors of $\ell_i$ and $\ell_j$ on the entire piece $U$. Equation (1) puts each of the four colors on exactly one of its exits. The cut positions therefore keep their colors, and the transposition preserves properness even at vertices incident with more than one exit. The new color at $\ell_j$ differs from that of $r_j$, and neither transposed color is the color of $r_i$. Interchanging the sides gives the other case.

In a minimum counterexample, at least three ordinary edges leave every nonempty proper subset of the interior vertices. Taking a single vertex as the subset shows that its ordinary degree is at least three. Since its total degree is four, it carries at most one original port.

## 5. Deleting two adjacent vertices

The six ports now have distinct endpoints, so there are at least six vertices. At order six, every vertex is a port endpoint of ordinary degree three. A parallel pair would give a cut of size at most two around its endpoints. The interior must therefore be $K_{3,3}$. Assign the left labels $0,1,2$ and any prescribed permutation of these colors on the right. Index the vertices by these colors. Put color $3$ on the diagonal and on each off-diagonal edge use the unique member of $\{0,1,2\}$ absent from its two endpoints. Each vertex sees all four colors. In particular, either cyclic order works.

At larger order the two sides have the same size and each has more than three vertices. Only three vertices of $R$ carry a port. Choose a vertex $y\in R$ with no port and let $x\in L$ be any neighbor of $y$. Only $x$ can carry a port. If present, name it $\ell_0$ by simultaneously relabeling both triples. Let $p$ count the removed original ports and let $m$ be the multiplicity of $xy$. Twice counting the internal edges of the pair gives
$$
  3\le\delta(\{x,y\})=8-p-2m.
$$
Since $m\ge1$, the only possibilities are $m=1,2$. Put $t=4-m$. The pair has $t$ ordinary neighbors counted with multiplicity outside it at $y$ and $t-p$ at $x$.

Delete the pair and call the remaining graph $Q$. There are $6-p$ surviving originals, $t$ left cut positions formerly leading to $y$, and $t-p$ right cut positions formerly leading to $x$. Every component of $Q$ had at least three edges to the pair. Hence
$$
  3\,\#\{\text{components of }Q\}\le 2t-p\le6.
$$
If $Q$ has two components, then $(t,p)=(3,0)$ and each component has exactly three cut positions.

When $p=1$, relocate $\ell_0$ to one left cut position. Pair the remaining left cut positions with the right ones in any order and close each pair by a virtual edge. To see why any order works, suppose $Q$ has two components. All six positions are then paired. If no virtual edge joined the components, the three positions in each would split into pairs, which is impossible. The result is a connected balanced six-pole with two fewer vertices. Minimality supplies an admissible coloring.

Open the virtual edges again. Each contributes its color once to the left cut list and once to the right. Let $M$ be the resulting multiset. If $p=1$, the left list also contains the color of the relocated $\ell_0$. Call this pattern, with the admissible original colors, a *target*. The target is *liftable* when the $t$ colors on the left cut are distinct.

To see why distinctness suffices, restore the original to $x$ if it was moved. The colors seen at $x$ outside $xy$ now consist of $M$ and the restored color, if any. This is exactly the list seen at $y$, up to order. The same $4-t=m$ colors are missing at both vertices. Assign them once each to the $m$ parallel edges between $x$ and $y$.

It suffices to reach any liftable target. The pairs used to close the smaller graph can be forgotten once they have supplied the initial coloring.

## 6. From a target to a liftable target

A repeated cut color can prevent the last step of Section 5. Interchanging two colors along a path may remove the repetition, but the same path may also reach an original port. We therefore keep the colors at all $6-p+2t-p\le12$ positions while searching for a liftable target.

### 6.1. Words

Order the original ports as $\ell_0,\ell_1,\ell_2,r_0,r_1,r_2$, omitting $\ell_0$ if $p=1$, then list the left cut and right cut positions separately. Normalize the resulting word by taking the lexicographic minimum under the 24 global color permutations and independent reorderings of the two cut lists. The order of surviving originals is unchanged.

For a word $z$ write $z_{<p}$ for its prefix of length $p$ and $z_{\ge p}$ for the rest. Before normalization the targets have the form

$$
 z_{\ge p}\ \Vert\ \operatorname{sort}(z_{<p}\cup M)\ \Vert\ M,
 \qquad z\in\{012120,012201\}, \tag{3}
$$

where $M$ is a sorted multiset of $t-p$ colors, union keeps multiplicities, and $\Vert$ denotes concatenation. The two strings are the two possible cyclic assignments with the original left labels in order. Liftability asks whether the middle list has $t$ distinct colors.

Cut positions are reordered only to *describe* the actual incidences. No symmetry of the interior is assumed. An actual realization of an orbit can be indexed by its representative. After switching paths the new word is normalized again. This is sufficient because (3) and liftability depend only on the indicated cut multisets.

### 6.2. The exclusion rule

Suppose that the words in $E$ cannot occur. In a candidate word $s$ choose two different colors $a,b$. Consider every pairing of the positions of these colors satisfying

$$
 \text{equal end colors}\quad\Longleftrightarrow\quad
 \text{opposite sides of the bipartition}. \tag{4}
$$

If for *each* such pairing *some nonempty* subset of its pairs switches $s$ into $E$ after normalization, then $s$ cannot occur either. A switch exchanges $a$ and $b$ at both ends of every chosen pair.

For a coloring realizing $s$, follow the edges of colors $a,b$ and include the dangling incidences. Each interior vertex has one edge of each color. The components are therefore cycles and paths between ports. A path between opposite sides has an odd number of edges, counting the two dangling incidences, so its end colors agree. A path between positions on the same side has even length and its end colors differ. Two ports at one vertex give the shortest example of the second case.

The actual pairing satisfies (4). The paths are disjoint, and switching the two colors on any subfamily preserves one incidence of each color at every vertex. The hypothesis applies in particular to this pairing. The indicated subfamily would produce a word in $E$, contrary to its exclusion. This proves the rule. In the author's earlier work on weighted recoloring [11], alternating components were selected to control the weight at a prescribed class size. Here the choice depends only on the colors at their ends.

**Both cases with $t=2$.** In a target that fails to lift, the two left cut colors coincide, say at $a$. Every right cut position also has color $a$. If $a$ is an original color, take $b$ to be the spare color. No end has color $b$, so both left cut ends must pair with right ends of color $a$. At most one of these can be an original. If $a$ is the spare color, then $p=0$, since a relocated original would have to carry $a$. Choose any original color $b$. Now a left cut end can pair with a right cut end of color $a$ or with the unique left original of color $b$. Again at least one path joins the two cuts.

Switch such a path. One occurrence of $a$ becomes $b$ on each cut and the originals are unchanged. If a port was relocated, one $a$ remains on the left for that port. The resulting target lifts. For instance, with $p=0$ the word $012120\mid00\mid00$ becomes $012120\mid03\mid03$ when $b=3$.

### 6.3. Why one profile suffices

It suffices to treat $(3,0)$. At this point we use only a proper coloring of $Q$ displaying a target. We can add disjoint two-port pieces, since the path argument in Section 6.2 works component by component. For each piece take two vertices joined by three parallel edges, with a port at each vertex. The two ports always agree, and their common color can be chosen freely.

When $p=1$, add one such piece. Label its left end $\ell_0$ and count its right end as an extra right cut position. Initially give it the color of the relocated port. The original triple on the left is now complete and the two cut lists coincide as multisets. Independently, when $t=2$, add a two-port piece, counting its ends as one extra position on each cut. This produces a target of profile $(3,0)$.

Suppose the enlarged graph has been recolored to display a liftable target. First remove any piece contributing to both cuts. The same color disappears from both lists, which stay equal and have no repetition. If we added the piece carrying $\ell_0$, its right cut end has the current color of $\ell_0$. Removing it leaves exactly one extra occurrence of that color on the left cut, as required for the relocated port. The resulting target on $Q$ therefore lifts. This argument uses only the equality of the two ends of each added piece, even if switches have changed their colors.

### 6.4. A single path at a time

We now give a hand check for $(3,0)$. We may permute the three indices simultaneously on the two stars, exchange left and right everywhere, and rename the colors. All three operations preserve the pairing rule (4) and the condition that the two original triples realize a cyclic order. They reindex the problem, so they need not come from automorphisms of $Q$.

Normalize the original triples to $012,120$. For the common cut multiset, the spare color is $3$. If the cut colors are distinct, the multiset either contains $3$ or omits it. If a color occurs twice, the spare can be absent, single, or doubled. If all three agree, their common color is original or spare. These are seven possibilities up to symmetry. Indeed, simultaneous cyclic shifts of the indices and a compensating color change rotate $0,1,2$. Exchanging sides reverses the cyclic order, so combining it with a transposition of two original colors and reindexing restores $012,120$. We can therefore permute the three original colors arbitrarily in the common cut multiset.

Table 2 lists the seven targets $A,B,C,D,J,K,L$ and five intermediate words. In the path column the numbers $0,\ldots,5$ denote the original *positions* in order, starting at $\ell_0$ and ending at $r_2$. Write $x_i,y_i$ for any left and right cut positions of *color* $i$. For example, $1x_3\to I$ means that switching the path between position 1 and a left cut end of color 3 produces row $I$ up to symmetry. In row $J$, $(1,3)$ means the path with endpoints at original positions 1 and 3.

*Table 2. Single path switches for the enlarged profile.*

| Row | Originals | Left cut | Right cut | Colors | Path and resulting row |
|---|---|---|---|---|---|
| $A$ | 012 120 | 012 | 012 | -- | lifts |
| $B$ | 012 120 | 013 | 013 | -- | lifts |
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

Why must one of the listed paths occur? In rows $C,D,L$ the repeated left cut ends have at most one possible partner outside the right cut. In $K$ the three left cut ends have just two such partners, positions 1 and 5. Each of these four rows therefore supplies a path between the cuts. In $E$ there are two ends $y_0$ and only one $x_0$. The other possible partners of $y_0$ are positions 0 and 5. In $F$, position 0 has color 0. By (4) it can meet a different color on the same side at $x_3$, or the same color across the cut at $y_0$. These are also the only partners for position 1 in $G$. In $J$, position 1 has color 1 and its two possible partners are position 3 and $x_3$.

In $H$, position 2 can meet $x_2$ or position 3. In the latter case the two ends $x_2$ must meet position 4 and $y_2$, in some order. In $I$, each of the two ends $y_1$ needs a partner among position 1, the two ends $x_1$, and the single end $y_0$. At least one meets position 1 or $x_1$.

To check a destination, change the two end colors and read the three original columns as a multiset of ordered pairs, with the left entry first. For example, switching $1x_3$ in $J$ gives $032,120$ with cuts $001,003$. Exchange sides, interchange colors 0 and 1, and swap the last two columns. This gives $012,123$ with cuts $113,011$, which is $I$. Every step goes to an earlier row. Rows $C,D,E,F$ need one switch. Rows $G,K,L$ need at most two, $H$ at most three, $I$ at most four, and $J$ at most five. Section 6.3 now gives a liftable target for the original profile. Reinserting $x,y$ as in Section 5 contradicts minimality. This proves Lemma 1.2 and completes Theorem 1.1. $\square$

### 6.5. An independent check of all four profiles

We check that Table 2 covers every target orbit. In each row that does not lift directly, every allowed pairing must admit a switch to an earlier row. Start with both cyclic orders and all $4^3$ ordered cut triples for each. Sorting each triple and applying the symmetries of Section 6.4 leaves the seven target rows. For each of the ten rows requiring a switch, pair the first available end with each partner allowed by (4) and repeat on the remaining ends. In each of the 202 resulting pairings at least one listed switch leads to an earlier row. The [formal companion](https://github.com/jtraverso/two-precolored-stars/blob/main/05_formalization/companion-en.pdf), available in the project repository, records this check separately from the calculation below.

For an independent check we retain all four profiles and keep the original indices fixed. For each one CERTO [16] builds its own list $T$ of targets before reading the exclusions. For each of the two cyclic orders in (3), it runs through all $4^{t-p}$ ordered lists of colors on the virtual edges. It copies each list to both cuts and, if $p=1$, adds the relocated color to the left cut. It normalizes each word as in Section 6.1 and keeps one representative of each orbit. Every multiset of size $t-p$ occurs in this enumeration. A target is liftable precisely when its left cut contains $t$ distinct colors.

Assume that no liftable target occurs. Let $E_0$ consist of those liftable targets. In round $j+1$, the certificate specifies a word and two colors for each proposed exclusion. The verifier pairs the first available end with every compatible partner in turn and recurses on the remaining ends. For each completed pairing it tries nonempty subsets until one reaches $E_j$. Only after every entry in the round succeeds does the verifier enlarge $E_j$ to $E_{j+1}$. This order prevents one exclusion from depending on another in the same round.

Table 3 gives the counts for the accompanying certificates. To check the first two columns of counts directly, consider (3). There are two choices of cyclic order. After fixing the three left labels, the multiset $M$ of size $t-p$ has four possible colors, giving $2\binom{t-p+3}{3}$ choices of order and multiset. These choices represent distinct orbits. Even when $p=1$, the surviving positions $\ell_1,\ell_2$ fix colors $1,2$. The position of color $1$ among the three right originals distinguishes the two cyclic orders. Once the order is known, the other right positions fix color $0$, leaving only $3$ for the spare color. Thus a renaming that carries one target to another fixes all four colors and preserves $M$.

For $p=0$ choose $t$ distinct colors from four to obtain a liftable target. For $p=1$ choose $t-1$ from the three colors other than the relocated color. The two liftable counts are therefore $2\binom{4}{t}$ and $2\binom{3}{t-1}$, respectively.

*Table 3. Exclusion counts for the four cut profiles.*

| $(t,p)$ | Target orbits | Initially liftable | Further exclusions | Pairings | Subsets tested |
|---|---:|---:|---:|---:|---:|
| $(3,0)$ | 40 | 8 | 63 | 1,174 | 7,594 |
| $(2,0)$ | 20 | 12 | 8 | 48 | 128 |
| $(3,1)$ | 20 | 6 | 20 | 116 | 376 |
| $(2,1)$ | 8 | 6 | 2 | 4 | 4 |
| Total | 88 | 32 | 93 | 1,342 | 8,102 |

In the first row, $40-8=32$ targets need to be excluded. Of the 63 further exclusions, 32 are these targets and 31 are intermediate words. The verifier checks membership of every normalized target in the final excluded set. This last test matters because counting the exclusions alone cannot detect an omitted target.

The finite proof therefore reaches the same conclusion for each profile without the enlargement of Section 6.3 or the additional symmetries of Table 2.

## 7. Six vertices and six palettes

At a port we prescribed one color and asked where it could reappear. At a vertex with two missing incidences, specifying the two missing colors is equivalent to specifying the two present ones. Can we make these pairs different at every such vertex? The *palette* of a vertex is the set of colors incident with it. With four colors there are six possible palettes of size two. Every vertex of degree four sees the same full palette.

Vertex-distinguishing colorings [7] require distinction at every vertex, and the palette index [8] minimizes the number of palettes. For simple graphs, Balister, Kostochka, Li, and Schelp [12, Theorem 1] bound the difference between multiplicities of equal-size palettes by two in a coloring optimal for their objective. That inequality alone allows the six multiplicities $2,2,1,1,0,0$. To obtain all six, we will separate the colors into two pairs and arrange for four of the vertices to see one color from each pair.

#### Theorem 7.1

Let $H$ be a finite connected bipartite multigraph with exactly six vertices of degree two and all other vertices of degree four. A proper four-edge coloring giving the six vertices distinct palettes exists if and only if $|V(H)|$ is odd.

**Proof.** If all six palettes occur, each color appears in three of them. It also appears at every vertex of degree four. A color class is a matching, so the number of its incident vertices is even. That number is
$$
  3+(|V(H)|-6)=|V(H)|-3,
$$
which forces $|V(H)|$ to be odd.

Conversely, suppose the order is odd. Let $t$ of the six vertices lie on the left, and let $n_L,n_R$ count the degree-four vertices on the respective sides. Equating the two degree sums gives
$$
  4n_L+2t=4n_R+2(6-t),\qquad n_L-n_R=3-t.
$$
Since $n_L+n_R=|V(H)|-6$ is odd, so is $n_L-n_R$. Thus $t$ is even. The split of the six vertices, up to reversing the sides, is $2+4$ or $0+6$. Choose $x,y$ on the side with two in the first case and any two of the six in the second. The other four vertices, denoted by $U$, lie on one side.

Our aim is to give $x$ the palette $\{a,b\}$ and $y$ the palette $\{c,d\}$. At each vertex of $U$ we want one color from each pair. We first divide the edges into two groups, red for $a,b$ and blue for $c,d$. The required red degrees are two at $x$, zero at $y$, one on $U$, and two at every vertex of degree four.

All degrees are even. Splitting an Euler tour at $x,y$ gives two edge-disjoint walks between them. Erase closed subwalks to obtain two edge-disjoint paths. Both have even length because $x,y$ lie on the same side. Give every edge weight $1/2$. On each path, starting at $x$, change the weights to $1,0,1,0,\ldots,1,0$. Each path adds $1/2$ at $x$ and subtracts $1/2$ at $y$. At an internal vertex it adds and subtracts $1/2$ in pairs, even if both paths visit the vertex. The new weighted degrees at $x,y$ are therefore two and zero.

The remaining half-weight edges now have even degree at each vertex. Decompose them into cycles, all even, and alternate weights zero and one around each cycle. Call the edges of weight one red and their complement blue. In the red graph $x$ has degree two and $y$ degree zero, with these roles reversed in blue. Every vertex in $U$ has degree one in each graph. Every original degree-four vertex has degree two in each.

In each of the red and blue graphs the vertices in $U$ have degree one, and all other nonisolated vertices have degree two. Hence the components with edges consist of cycles and two paths with ends in $U$. Alternate $a,b$ on the red components and $c,d$ on the blue ones. Each path has even length, so its ends get different colors.

For example, if the red paths pair $1$ with $2$ and $3$ with $4$, the color classes of $a$ and $b$ on $U$ can form either partition $13\mid24$ or $14\mid23$. Reversing the colors along a path makes either choice possible. In general each path pairing permits two of the three partitions of $U$ into two pairs. Choose any permitted red partition and then a different permitted blue partition. Two distinct partitions into pairs have no common part. Hence each red pair meets each blue pair in exactly one vertex. The resulting palettes on $U$ are
$$
 \{a,c\},\quad \{a,d\},\quad \{b,c\},\quad \{b,d\}.
$$
The vertices $x$ and $y$ receive $\{a,b\}$ and $\{c,d\}$, respectively. $\square$

### 7.1. A second construction using Hall's theorem

The choice of $x,y,U$ above also leads to a proof that avoids choosing paths. Assign each edge to one of its endpoints, declaring it red if assigned to the left and blue if assigned to the right. A vertex $v$ of degree $d(v)$ starts with $d(v)/2$ slots for assigned edges. When $x,y$ lie on the left, add a slot at $x$ and remove one at $y$. When they lie on the right, reverse the two changes, since a right slot counts a blue edge.

Match slots to incident edges. For any set of slots, let $S$ consist of the vertices represented in it. Its available edges are exactly the edges meeting $S$. With $e(S)$ internal edges and $\delta(S)$ crossing edges, their number is
$$
 e(S)+\delta(S)=\frac12\sum_{v\in S}d(v)+\frac12\delta(S).
$$
Every cut is even because each degree is even. If $S$ is nonempty and proper, connectivity therefore gives $\delta(S)/2\ge1$. The demand on $S$ exceeds half its degree sum by at most one, so even a partial selection of slots satisfies Hall's inequality. At the full vertex set the changes cancel. Hall's theorem matches all slots, and their total number is $|E(H)|$, so every edge is assigned. The red and blue degrees are precisely those in the first construction.

For the red edges, identify the four vertices of $U$ in arbitrary pairs. They lie on the same side, so the resulting multigraph remains bipartite and has maximum degree two. A proper two-edge coloring gives the two edges at each identified vertex opposite colors $a,b$. Split the pairs again. Exactly two vertices of $U$ now carry $a$ and two carry $b$. For the blue edges identify the two vertices carrying $a$ with each other and do the same for $b$. A proper coloring with $c,d$ separates the members of each red pair. On splitting, we obtain each mixed palette once. Meanwhile $x$ sees both red colors and $y$ both blue colors. $\square$

## Further questions

A mixed bridge detects exactly when four orders extend. With five orders, every prescribed correspondence occurs, so the obstruction concerns an entire permutation. What feature of the interior distinguishes five orders from six? In particular, do all six extend if at least three ordinary edges leave every nonempty proper subset of the interior vertices?

With $3,4,5$ vertices per side and the port vertices labeled first, exactly $1$, $159$, and $47\,091$ multiplicity matrices, respectively, satisfy this cut condition. In the last case, swapping the two vertices without ports independently on each side leaves $11\,895$ orbits. All six orders extend for every matrix by the exhaustive matching test in Section 6 of the companion.

## Formal verification

The file `Paper.lean` collects the eight numbered results. It is in the `lean` subdirectory of `05_formalization` alongside the proof sources. The proof of Lemma 4.1 uses the two slots of Section 4.2. The induction for Theorem 1.1 also has the shorter route through Section 4.5, so it can proceed independently of that lemma. For Theorem 7.1 the formal proof uses the construction of Section 7.1.

CERTO [16] generated the four certificates in Table 3. Lean checks their exclusion rounds by kernel reduction. The graph argument supplies the actual alternating paths, realizes the switches, and restores the deleted vertices. The formalization uses only propositional extensionality, classical choice, and soundness of quotients. The companion describes the independent checks and the scope of the build.

## Acknowledgments

The author is deeply grateful to his wife María Paz and his children Lucas, Juan Cristóbal, Francisca, Raimundo, and Benjamín for their love, patience, and support.

## Use of artificial intelligence and computational tools

The author used ChatGPT and Codex, by OpenAI, to explore arguments, edit the manuscript, and develop verification code. An AI-assisted review suggested the question about six orders and drew attention to [17]–[19]. CERTO generated the finite certificates. An independent JavaScript program checked the exclusions and enumerated the examples. Python translated the rounds into Lean data. Lean 4 and Mathlib were used for the formal proofs. The author takes responsibility for the mathematics, code, references, and presentation. No AI system is listed as an author.

## References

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
