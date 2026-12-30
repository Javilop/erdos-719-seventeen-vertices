# Packing tetrahedra on seventeen vertices

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Certificates](data) · [Integer checker](ci/check.py) · [Verification workflow](https://github.com/Javilop/erdos-719-seventeen-vertices/actions/workflows/verify.yml)

**30 December 2026.** The end of Section 3 (p. 4) now spells out why a cover by twenty pairs contradicts the preceding bound at an active point. The statements and finite certificates are unchanged.

Let $h$ count the distinct triples in a family on seventeen points. A tetrahedron consists of all four triples on four points. Let $m$ be the maximum number of tetrahedra that can be chosen without repeating a triple. We prove

$$h-3m\le\mathrm{ex}_3(17,K_4^{(3)}),\qquad 15m\ge 7h-3060.$$

The first inequality proves the seventeen-point case in rank three of [Erdős Problem 719](https://www.erdosproblems.com/719). This is a partial result on the general problem. The second gives **at least 37 edge-disjoint tetrahedra in any family of 515 triples** on these points.

## Checking the incidence counts

A [review guide](REVIEW-rbnhxz.md) derives the extension counts and separates the case of at least 515 triples or 37 packed tetrahedra. This case follows from the article's dense estimate alone. The [six-point enumeration](ci/six_full.cpp) and its [driver](ci/full.py) are available from revision `66a683b`.

## How to verify

Use Python 3.10 or later from the repository root. The programs use only the standard library.

~~~sh
python3 -B -O ci/check.py
python3 -B -O ci/identities.py
python3 -B -O ci/negative.py
~~~

- The [checker](ci/check.py) reads seven files of integer multipliers and recomputes every local minimum and strict inequality in the paper. It checks every labelled five-point pattern, then uses a separate enumeration for the six-point terms with 34 possible first-five patterns up to relabelling and 1,024 possible extensions each. See the [expected totals](counts.txt).
- The [identity tests](ci/identities.py) check the cyclic family, the Steiner system, the sampling weights and incidence counts on examples.
- The [negative controls](ci/negative.py) check all seven certificates unchanged and reject 59 deliberately corrupted inputs.
- The [workflow](.github/workflows/verify.yml) checks the file digests, runs the three programs and archives their output. These are arithmetic checks supporting the written proof.

## Cross-check on six points

Run `python3 -B ci/full.py` with a C++20 compiler to repeat the independent check of the six-point minima for the 17-active and dense certificates. The [driver](ci/full.py) reads the published integer coefficients, bounds the absolute sums for signed 64-bit arithmetic and compiles the [enumerator](ci/six_full.cpp). It also checks that the program rejects a truncated input table.

The enumerator visits all 1,048,576 labelled six-point hypergraphs directly. Each bit marks a missing triple in lexicographic order, starting at the least significant bit. The output gives each minimum and a mask attaining it. This checks the six-point part of the certificate. The Python checker above verifies the full incidence calculation.

## Scope and dependencies

Section 2 gives a weighted packing lemma for any block size with a suitable Steiner system. In the application, when a sampled system on sixteen points omits a point of a tetrahedron, only the opposite face can be lost. Sections 4 and 5 estimate the resulting sum by counting the number of pairs of a triple blocked at each outside point. Choosing three of the fourteen outside points leads to the six-point terms.

Theorem 2 uses [dense.json](data/dense.json) with all points unmarked, no degree cap beyond the trivial one and the sampling weight for seventeen points. It is independent of the two earlier vertex and packing results.

For Theorem 1 the six other certificates correspond to the possible numbers of active points in a smallest counterexample. These are the earlier theorems used in Section 3.

- [Theorem 1 on sixteen points](https://github.com/Javilop/erdos-719-sixteen-vertices/blob/f33d5afc34c67b515308e599f58d2d7edab4a24c/paper.pdf) bounds the decomposition cost after deleting a point and a packing from its link.
- [Theorem 1 on deleting ten triples](https://github.com/Javilop/erdos-719-twenty-one/blob/dcefb839b33b163effcc9dcff3b4b9c95b03f050/paper.pdf) supplies a maximum packing whose deletion leaves a pair cover of the required size. We use this result only for links with packing number at most ten.

The two cited papers have their own computational dependencies. The link argument builds on work by [C. Davis and contributors](https://github.com/1337isnot1337/solved-conjectures/blob/9a18b679ae4035ffba65a6470a998b47b4fe9e46/research/erdos-719-clique-decomposition/LINK-REDUCTION.md).

## Attribution and licensing

Javi Lopez used OpenAI Codex extensively in the research, proof development, coding, testing and writing. The paper, original exposition and data are [CC BY 4.0](LICENSE-DATA). The original verification code is [MIT](LICENSE). See the [source notes](THIRD-PARTY-NOTICES.md).
