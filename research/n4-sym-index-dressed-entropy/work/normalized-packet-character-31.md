# Character calculation of the complete packet

Date: 2026-10-23. This targeted exploratory batch tests new ranks, determinant layers and source degrees in the generic normalized-packet conjecture. An exact source-marked Haar algorithm checks 9,184 distinct coefficients at ranks four through six; no negative target coefficient was found. This remains finite evidence. A separate all-rank derivation shows that one cannot replace the proposed normalization by the weaker power \((1-h)^{-r}\), even at source degree one with both flavor degrees nonzero.

## Exact source formula

Use

\[
\mathcal F_{N,r}(q,h,u)=
\frac1{(h;h)_\infty(1-h)^{2r}}
\int_{U(N)} X_1^r
\exp\left(\sum_{m\ge1}\frac{f_m X_m}{m}\right)dU,
\]

\[
X_m=p_m(U)p_m(U^{-1}),\qquad
f_m=\frac{q^m+u^m-q^mu^m-h^m}{1-h^m}.
\tag{1}
\]

There is no source factorial. For a cycle partition \(\lambda\), define

\[
f_\lambda=\prod_m f_m^{m_m(\lambda)},\qquad
z_\lambda=\prod_m m^{m_m(\lambda)}m_m(\lambda)!,
\]

\[
H_N(\gamma)=
\sum_{\substack{\mu\vdash|\gamma|\\\ell(\mu)\le N}}
\chi^\mu(\gamma)^2.
\]

Frobenius expansion and Haar orthogonality give the exact identity

\[
\boxed{
\mathcal F_{N,r}=
\frac1{(h;h)_\infty(1-h)^{2r}}
\sum_\lambda\frac{f_\lambda}{z_\lambda}
H_N(\lambda\cup1^r).
}
\tag{2}
\]

Indeed multiplying the integrand term \(p_\lambda(U)p_\lambda(U^{-1})\) by \(X_1^r\) adds \(r\) fixed points to both cycle types. The physical finite-rank restriction is exactly \(\ell(\mu)\le N\). All signs of the single-letter coefficients remain inside the polynomial products.

Formula (2) is an alternative to the Laurent gauge-product expansion of the previous batch. It does not impose a separate cutoff on a Macdonald bath. Since it is the full Haar integral at a specified thermal degree, it retains every bath partition of that degree and every endpoint contribution. In particular, no positivity of an individual bath summand is assumed.

## Finite computation

For a rectangular coefficient region

\[
0\le a\le A,\quad0\le b\le B,\quad0\le c\le C,
\qquad [q^a u^b h^c],
\]

every \(f_m\) has minimum total degree \(m\), so only

\[
|\lambda|\le A+B+C
\tag{3}
\]

can contribute. A part greater than \(\max(A,B,C)\) contributes zero. All three fugacity exponents are nonnegative, so intermediate rectangular truncation is exact.

The script [normalized-packet-character-31.py](normalized-packet-character-31.py) implements (2) as follows.

* A beta-set Murnaghan–Nakayama recurrence computes symmetric-group characters. Once the remaining cycle type consists only of fixed points, the hook-length dimension formula supplies the answer immediately. This makes large source degree substantially cheaper than expanding its Laurent polynomial.
* Shapes are generated directly with at most the largest requested rank many rows. Squared characters are accumulated by row count, providing every requested rank simultaneously.
* Truncated three-variable polynomial products generate \(f_\lambda\). All rational weights use the common denominator \((A+B+C)!\); final divisibility is checked exactly.
* A one-variable partition-number convolution supplies \((h;h)_\infty^{-1}\), followed by \(2r\) exact prefix convolutions for \((1-h)^{-2r}\).

All arithmetic is integral. The character cache is capped at 700,000 entries. Each output records the complete coefficient list and a SHA-256 digest, rather than only selected positive examples.

## New coefficient region

The four stress directions were new rank, a second determinant layer with large source degree, comparable nonzero flavor degrees, and deeper geometric deformation. Their outcomes are

| Rank | Source degree \(r\) | Bounds \((\deg q,\deg u,\deg h)\) | Coefficients per rank/source | Negative target coefficient | Time | Peak resident memory |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 4, 5, 6 | 1, 2, 4, 8, 12 | (6, 3, 6) | 196 | 0 | 0.60 s | 143.5 MB |
| 4, 5 | 1, 4, 12, 24 | (10, 3, 8) | 396 | 0 | 33.64 s | 696.8 MB |
| 4, 5 | 1, 2 | (8, 8, 8) | 729 | 0 | 4.47 s | 360.3 MB |
| 4, 5 | 1, 2, 3 | (5, 5, 16) | 612 | 0 | 10.76 s | 528.4 MB |

Every row denotes a complete rectangular coefficient region, not a slice with omitted lower bath partitions. The second row includes thermal degree ten at rank five, hence baths with two complete determinant columns such as \((2,2,2,2,2)\). The first row includes the first complete determinant column at rank six. The third row makes both flavor degrees large at new ranks. The fourth probes geometric degree beyond the first-order theorem in [ward-native-first-normalized-deformation-31.md](ward-native-first-normalized-deformation-31.md).

There are 12,696 checked entries when overlaps are counted, and 9,184 distinct \((N,r,a,b,c)\) entries. Every retained coefficient is strictly positive in these boxes. Overlapping entries agree exactly. The [summary record](normalized-packet-character-summary-31.json) gives the distinct count and the checks below.

The full outputs are

* [New rank](normalized-packet-character-31.json).
* [Second determinant layer and large source](normalized-packet-character-deep-31.json).
* [Balanced flavor degree](normalized-packet-character-mixed-31.json).
* [Deeper geometric degree](normalized-packet-character-thermal-31.json).

The positivity observed here does not imply generic coefficient positivity beyond the finite regions, nor the conditional norm estimate or the original entropy-window equality.

## Check and structural benchmark

The implementation was compared once against the independent Laurent-product algorithm from the preceding batch at \(N=2,r=3\), through \(q^2u^2h^2\). All 27 coefficients agree. This is a check of the new source insertion, Haar normalization and scalar normalization, rather than a new evidence box.

For \(N\ge a+b+c+r\), the exact stable formula is

\[
\boxed{
\mathcal F_{\infty,r}=
\frac{r!}
{(q;q)_\infty(u;u)_\infty(1-q)^r(1-u)^r(1-h)^r}.
}
\tag{4}
\]

The saved computations agree with (4) on all 428 stable-range entries counted with overlap. Its derivation and the first finite-rank correction are in [ward-native-stable-defect-31.md](ward-native-stable-defect-31.md). In particular, with \(k=N+1-r\) for \(r\le N\), the first defect is

\[
\mathcal F_{N,r}-\mathcal F_{\infty,r}
=-H_k(q,u)+hH_{k-1}(q,u)+O_{\ge k+1},
\]

where \(H_j(q,u)=q^j+q^{j-1}u+\cdots+u^j\). The defect has both signs. Thus positivity of every finite-rank correction is already excluded as a proof strategy.

The same note proves the complete-bath identity

\[
\boxed{
[q\,u^{N-2}h^2]
\frac{\mathcal S_{N,1}}{1-h}=-1
\qquad(N\ge3).
}
\tag{5}
\]

This is a failure of the weaker normalization, not a negative coefficient of the target \(\mathcal F_{N,1}=\mathcal S_{N,1}/(1-h)^2\). The first two omitted symmetric-group representations, the sign representation and the conjugate standard representation, give its all-rank derivation. It rules out dropping one of the two proposed normalizing factors already at source degree one. It does not establish positivity at power two, or sharpness over arbitrary real exponents.

The new data exhibit (5) concretely:

\[
[q u^2 h]\mathcal F_{4,1}=9,\qquad
[q u^2 h^2]\mathcal F_{4,1}=8,
\]

\[
[q u^3 h]\mathcal F_{5,1}=15,\qquad
[q u^3 h^2]\mathcal F_{5,1}=14.
\]

Multiplication by \(1-h\) gives \(-1\) in each case. In particular, the positive target coefficients need not be nondecreasing in geometric degree. A proof requiring that stronger monotonicity would fail even in these complete sums.

## Reproduction

From the repository root:

```shell
uv run python research/n4-sym-index-dressed-entropy/work/normalized-packet-character-31.py
uv run python research/n4-sym-index-dressed-entropy/work/normalized-packet-character-31.py --ranks 4 5 --sources 1 4 12 24 --bounds 10 3 8 --output research/n4-sym-index-dressed-entropy/work/normalized-packet-character-deep-31.json
uv run python research/n4-sym-index-dressed-entropy/work/normalized-packet-character-31.py --ranks 4 5 --sources 1 2 --bounds 8 8 8 --output research/n4-sym-index-dressed-entropy/work/normalized-packet-character-mixed-31.json
uv run python research/n4-sym-index-dressed-entropy/work/normalized-packet-character-31.py --ranks 4 5 --sources 1 2 3 --bounds 5 5 16 --output research/n4-sym-index-dressed-entropy/work/normalized-packet-character-thermal-31.json
```

The evidence is restricted to these finite boxes. The method can test a proposed exact source identity or a targeted additional coefficient without rebuilding a high-dimensional Laurent density. It supplies no analytic control for unbounded rank, source degree or simultaneous fugacity degree.
