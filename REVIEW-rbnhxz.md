# Seventeen vertices · matching the incidences to the certificates

This guide concerns [Sections 3–7](paper.tex#L169-L460) at `66a683b`. Write $h$ for present triples, $d=680-h$ for holes, $m$ for the largest packing of tetrahedra without repeating a triple, and $T_j$ for the tetrahedron-free maximum.

**A route with no earlier vertex or cover premise.** For Theorem 2 take [dense.json](data/dense.json) alone. All vertices are unmarked regardless of activity, all degrees are allowed, and `cap` is zero throughout. The only packing input is [the sampling lemma](paper.tex#L87-L167) with $(n,q,k)=(17,16,3)$. The six other rows also need the reduction given at the end of this note.

## A case of the decomposition independent of the earlier orders

For **$h\ge515$ or $m\ge37$**, the dense row already gives the decomposition bound in rank three at order 17. To see the lower bound on $T_{17}$, split the points into classes of sizes $6,6,5$ in cyclic order. Take the triples meeting all three classes and those with two points in one class and one in the next. There are $180+90+75+60=405$ triples. Four points have a missing triple if three lie together. In either of the remaining patterns, $2+2$ and $2+1+1$, two points in one class and one in its predecessor form a missing triple for some class. Thus $T_{17}\ge405$.

The inequality from Theorem 2 gives $7h\le3060+15m$. If the cost $h-3m$ exceeds 405, then $h\ge406+3m$, hence $6m\le218$. Thus $m\le36$ and $h\le514$, contrary to either sufficient condition above. Choosing a maximum packing and then the leftover individual triples gives the required partition. This argument uses the dense row and the sampling lemma. The earlier order and cover inputs only enter the full proof below.

## Why the extension counts match

For a fixed triple $f$ let $J=1$ for a hole and $0$ otherwise. Let $t_p$ count the holes on a pair and write $s_f$ for the sum of the three pair counts in $f$. Define $r_x$ for each of the fourteen outside vertices $x$ as the number of holes on $f\cup\{x\}$ **minus $J$**. These are precisely the holes formed from $x$ and a pair of $f$. Let $m_i$ count the $x$ with $r_x=i$.

* On the [first record](ci/check.py#L92-L105), $s_f-3J$ counts the holes seen from outside, since only $f$ itself is charged three times. On the [second record](ci/check.py#L107-L125) the same number is $\sum i m_i$. For a present face, degree $c_f=m_0$ counts completely unblocked extensions. For a hole both records use $c_f=-1$, even if $m_0>0$. Thus the `star3` key agrees exactly. The blocked outside points for a present face form a union of three sets of sizes $t_p$, giving $\max t_p\le14-c_f\le s_f$.
* For a sorted list $I$ of two or three counts with multiplicities $b_i$, the number of unordered outside subsets realizing it is $\prod_i\binom{m_i}{b_i}$. There is no factorial factor. Each choice gives precisely one pair consisting of the containing five- or six-set and its distinguished triple $f$. This cancels `extend` and `n3`, respectively. The totals over $I$ are 91 and 364 per triple. The latter rule is absent when $a<17$.
* The two records have independent lower bounds $T,Y$. Even when their minimizers disagree on $s_f$, the score for each actual triple is at least $T+Y$.

## Other charges and signs

Start with $L=910000000$, $\lambda=7/5$ for dense and $1$ otherwise. Each hole is in 91 five-sets. Charge $L\lambda/91$ each time. For a tetrahedron charge $\lfloor3Lw\rfloor$. With the notation of the sampling lemma, $w^{-1}=13-12Q+D/13$ on seventeen points. If an inactive point is discarded for one of the marked cases, use the sixteen-point $Q$ and drop $D/13$. This gives exactly [the integer expression](ci/check.py#L127-L145). The starting sum is at most $L(\lambda d+3m)$.

[The five-set, point and pair rules](paper.tex#L267-L302) cancel as follows. A four-set with $r$ marks has $a-4+r$ unmarked and $17-a-r$ marked extensions. Each type is charged the signed count of the opposite type, with opposite signs. An incident hole at a point occurs in 91 five-sets. Two holes through a fixed centre sharing a second point occur together 13 times. If only the centre is common, their union itself gets weight 13. At a fixed pair the other vertices split into four bins by mark and by hole status. Choosing a three-set with specified bin sizes gives exactly the four binomial factors. There are $15-t_p$ present and $t_p$ missing triples on the pair. Each face of degree $c$ is paid $c$ times by the tetrahedra containing it.

[Only two signs matter](paper.tex#L346-L376). For $p=uv$, summing $s_f$ over all triples through $p$ gives $15t_p+(2d_u-t_p)+(2d_v-t_p)$, where $d_x$ is the hole degree. With the caps below this is at most $13t_p+124+44r$ for $r$ marked endpoints. For `spread(c,j)`, the neighbouring face $g$ of degree at least $14-j>c$ supplies $1+c_g$ distinct present triples through the common pair. Thus $t_p\le j$. The other faces use distinct pairs in a fixed face of one tetrahedron. Across its $c$ tetrahedra the subtraction pays for all ordered additions. [The sign tests](ci/check.py#L198-L212) ensure these two rules contribute nonpositively.

## Six vertices, including two direct checks by hand

[The Python check](ci/check.py#L149-L182) relabels the first five points only. It tests that the 34 orbits cover all 1024 prefixes, then tries every ten-bit extension. Relabelling preserves the sum because each triple is distinguished in turn and its three outside counts are sorted. As a second route, run `python3 -B ci/full.py` with a C++20 compiler. [The driver](ci/full.py#L15-L49) looks up both prices after sorting and bounds the sum of twenty terms for signed 64-bit arithmetic. [The enumerator](ci/six_full.cpp#L14-L51) visits every twenty-bit mask, testing exactly the three outside triples per vertex. One bits mean holes in lexicographic triple order, starting at bit zero.

| Row | Mask | Value of $U$ | Hand calculation |
|---|---:|---:|---|
| [17 active](data/a17.json) | 65535 | −4 | $4(-1712173)+12(570724)+4(0)$ |
| [Dense](data/dense.json) | 0 | −9084260 | $20(-454213)$ |

In the first mask the present triples are precisely those on the final four points. They give four lists $(0,3,3)$. The twelve holes using one of the first two points give $(2,2,3)$. The four using both give $(3,3,3)$, whose missing price defaults to zero. These examples show attainment. The exhaustive comparisons supply the lower bounds.

## Total and the inherited inputs

Multiply each local minimum on an $r$-set with $j$ marks by $\binom a{r-j}\binom{17-a}j$ for $r=5,1,2$. Then add $680(T+Y)+2380\min(0,B_*)+12376U$ as in [the final sum](paper.tex#L421-L458). Only actual tetrahedra contribute the block term. Set $U=0$ in rows 12–16.

For dense the seven contributions in order (five-sets, points, pairs, first and second triple records, blocks, six-sets) give
$$
293177563952+0+128621098320-4760-80920-4760-112426801760=309371770072.
$$
This exceeds $1699L/5$. Hence $7d+15m>1699$, so $15m\ge7h-3060$. At $h=515$ this gives $m\ge37$.

For Theorem 1 a smallest failure has $d+3m\le274$ by the cyclic construction. The [increment and degree-one exclusion](paper.tex#L184-L208) give $T_{17}-T_{16}\ge66$ and no degree-one face. For the latter, remove the other three faces of its unique block. No surviving tetrahedron uses the retained face, so the block can be added back to any surviving packing.

At $v$, take a **maximum** pair-disjoint packing of opposite triples and let its size be $p$. Removal of $v$ and these triples reduces the packing number by at least $p$. [The order-16 inequality](https://github.com/Javilop/erdos-719-sixteen-vertices/blob/f33d5afc34c67b515308e599f58d2d7edab4a24c/paper.tex#L49-L62) now gives $d_v\le120-67-2p$. For $1\le p\le10$, [the deletion theorem](https://github.com/Javilop/erdos-719-twenty-one/blob/dcefb839b33b163effcc9dcff3b4b9c95b03f050/paper.tex#L59-L66) gives **some** maximum packing whose removal leaves a cover costing at most $2p$ pairs. Keep $v$ and delete those $p$ triples and the present triples obtained by adjoining $v$ to the cover pairs. This destroys every block through $v$. The packing drop is again at least $p$. We removed between one and $3p$ triples, contradicting minimality at the same order. Thus $p\ge11$ at active points, giving the caps 31 and 53. If $a\le11$, a balanced split of the at most ten other active points gives a cover costing at most twenty pairs and the same contradiction.

The six marked-case totals all exceed $274L$. The least surplus is $344027240$ at $a=17$. Compare `python3 -B ci/check.py` with [counts.txt](counts.txt). These checks concern the seven certificates. The two displayed external implications retain their own computational dependencies. This guide was prepared with OpenAI Codex.
