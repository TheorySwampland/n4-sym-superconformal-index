# Certified contact count on a fixed principal rectangle

Date: 2026-10-22. A validated continuation from the actual first negative-slit Sturm anchor gives exactly zero opposite-pair contacts in

$$
\mathcal R=\{w:-8\leq\operatorname{Re}w\leq8,\quad
|\operatorname{Im}w|\leq3.05\},\qquad
w=\Log\frac{m}{1-m}.
\tag{1}
$$

The statement concerns the fixed marked \(\chi_2\) branch used in [the strip flow](complex-gap-schlesinger-strip-flow.md), entered from its lower negative-slit anchor. It is a rigorous count on this one rectangle. The earlier qualitative compact reduction does not specify a rectangle containing every possible contact; consequently this result does not prove global emptiness on the whole principal domain.

## Certified input

The [anchor certificate](complex-gap-boundary-anchor-ball.json), [proof](complex-gap-boundary-anchor-ball.md), and [Arb implementation](complex_gap_boundary_anchor_ball.py) enclose the true first Sturm anchor, with

$$
\begin{aligned}
L_*&=20.40349603397428026060880869749243684601610903823615153712194390369633151369995488,\\
r_*&=0.02346242171219268306143183762863300006992648944650242302485429056425737012332048708.
\end{aligned}
\tag{2}
$$

The certified balls have radii less than \(1.00001\,10^{-60}\) and \(1.00001\,10^{-70}\), respectively. Here

$$
\mu=\frac1{e^L-1},\qquad m_0=-\mu,\qquad h_0=-r,\qquad
w_0=-L-i\pi.
\tag{3}
$$

The sign checks defining this enclosure are evaluated with explicit analytic series tails, rather than inferred from repeated floating calculations. They certify the two trace-radius signs and the two midpoint-flux signs; full-half-interval positivity identifies the first Sturm mode. The strict monotonicity theorem in [the negative-modulus boundary spectrum](complex-gap-negative-modulus-boundary-spectrum.md) supplies uniqueness. Each serialized ball is the exact decimal interval

$$
[\texttt{midpoint\_integer}\pm\texttt{radius\_integer}]
\,10^{\texttt{power\_of\_ten}}.
\tag{4}
$$

The contour validator reads these intervals directly and does not replace the variable initial location \(w_0\) by its midpoint.

## Polynomial flow and contact function

Use the exact lift

$$
\begin{aligned}
a_w&=mbu,& b_w&=(m-1)au,& u_w&=ab,\\
m&=(1+e^{-w})^{-1},&
a^2&=b^2+u^2,&
\Sigma&=a^2-mu^2.
\end{aligned}
\tag{5}
$$

The actual initial data are \(a=b=\sqrt r\), \(u=0\). A fourth component \(T\), initially zero, satisfies

$$
T_w=-\Sigma=-a^2+mu^2.
\tag{6}
$$

It is a continued logarithm of the isomonodromic tau function, up to its arbitrary initial constant. By [the contact-divisor theorem](complex-gap-tau-contact-count.md),

$$
\mathcal F=e^T u
\tag{7}
$$

is the restriction of a holomorphic function on the principal strip. Its zeros are exactly the true opposite-pair contacts, each simple; it is nonzero at canonical bundle jumps. Therefore

$$
N_{\mathcal C}(\mathcal R)
=\frac{\Delta_\Gamma\arg u}{2\pi}
+\frac{\Delta_\Gamma T}{2\pi i},
\qquad \Gamma=\partial\mathcal R
\tag{8}
$$

whenever the separate boundary quantities are defined. The validator proves that \(u\) is nonzero on every boundary segment, so no removable-singularity convention is needed on this particular contour.

## Analytic step enclosure

The [validator](complex_gap_schlesinger_ball.py) uses 512-bit Arb arithmetic and Taylor degree \(N=80\). At a complex center ball \(W\), let

$$
E\geq|e^{-W}|,\qquad d\leq|1+e^{-W}|.
$$

For a candidate disk radius \(R\), set

$$
\delta=d-E(e^R-1),\qquad
M=\frac1\delta,\qquad M_1=\frac{Ee^R}{\delta}.
\tag{9}
$$

Only \(\delta>0\) is accepted. Throughout every disk of radius \(R\) about an exact center enclosed by \(W\), the logistic coefficient is analytic and obeys \(|m|\leq M\), \(|m-1|\leq M_1\).

Choose a state variation radius \(B\), and put

$$
A=|a_0|_{\rm up}+B,\quad
B_1=|b_0|_{\rm up}+B,\quad U=|u_0|_{\rm up}+B.
$$

The program halves \(R\), starting from \(1/4\), until

$$
\begin{aligned}
R\max(MB_1U,M_1AU,AB_1)&<B/2,\\
R\max(M(B_1+U),M_1(A+U),A+B_1)&<1/2.
\end{aligned}
\tag{10}
$$

These are a self-mapping bound and a contraction bound for the complex Picard operator on the polydisk of radius \(B\). They prove existence of the analytic solution throughout the disk and bound its variation there by \(B\). The fourth component has variation at most

$$
B_T=R(A^2+MU^2).
\tag{11}
$$

Taylor coefficients are obtained by exact coefficient convolution in (5)–(6), including the logistic recurrence \(m_w=m-m^2\). All coefficient calculations use outward ball arithmetic. For a displacement \(\zeta\), with \(q=|\zeta|_{\rm up}/R<1/4\), Cauchy's estimate bounds each of the three omitted state tails by

$$
\epsilon=B\frac{q^{N+1}}{1-q},
\tag{12}
$$

and the omitted \(T\) tail by the same expression with \(B_T\) in place of \(B\). A complex disk of radius \(\epsilon\) is enclosed by a complex rectangle with both coordinate radii \(\epsilon\).

Intermediate displacements are exact dyadic complex numbers. The last displacement of each segment is the whole ball \(\text{target}-W\), and its output center is reset to the target ball. This retains the uncertain initial location without repeated artificial growth from subtracting and re-adding the same center ball. The initial path first moves from \(-L-i\pi\) to \(-L-3i\), then to \(-8-3i\), and then to the lower left corner of (1); the rectangle is traversed counterclockwise.

## Boundary nonvanishing and integer isolation

On each contour step, the coefficient enclosure gives

$$
D_u=\sum_{k=1}^N |u_k|_{\rm up}|\zeta|_{\rm up}^k+\epsilon.
\tag{13}
$$

The step is shortened until \(D_u<|u_0|_{\rm low}/2\). Thus the entire image of that segment stays in a disk avoiding zero. In particular the change of argument is the principal argument of \(u_{\rm end}/u_{\rm start}\). The computed endpoint quotient is also required to have strictly positive real part. Summing its Arb argument balls encloses the continuous argument change, without a sampling or aliasing assumption.

The [completed certificate](complex-gap-schlesinger-ball-certificate.json) records:

| Quantity | Certified result |
| --- | --- |
| Validated Taylor step count, including the approach path | \(1446\) |
| Smallest Picard disk radius | \(1/32\) |
| Largest state tail per step | \(<2.849\,10^{-50}\) |
| Largest propagated coordinate radius | \(<4.049\,10^{-40}\) |
| Lower bound for \(|u|\) on the contour | \(>0.00212441846\) |
| Enclosure of \(\Delta\arg u/(2\pi)\) | \([\,\pm1.12\,10^{-37}\,]\) |
| Real and imaginary radii of \(\Delta T/(2\pi i)\) | \(<2.07\,10^{-41}\) each |
| Real and imaginary radii of the contact count | \(<1.12\,10^{-37}\), \(<2.07\,10^{-41}\) |

The contact count is a nonnegative integer by (7)–(8), and its real enclosure lies strictly inside \((-1/2,1/2)\). Its exact value is therefore zero. The proof uses the full analytic segment enclosures; the stored audit nodes are only a compact record of propagation.

Separately, the enclosure of \(\Delta T/(2\pi i)\) isolates the integer zero. Since the canonical tau function is holomorphic, it has no zeros in this rectangle; equivalently, there is no canonical bundle jump there.

## Retained exploratory diagnostic

The earlier floating implementation [complex_gap_schlesinger_anchor.py](complex_gap_schlesinger_anchor.py) and its [center check](complex-gap-schlesinger-center.json), [strip grid](complex-gap-schlesinger-strip-grid.json), [strip contour](complex-gap-schlesinger-strip-contour.json), [wide contour](complex-gap-schlesinger-wide-contour.json), [refined wide contour](complex-gap-schlesinger-wide-refined.json), and [near-boundary contour](complex-gap-schlesinger-near-boundary-contour.json) are retained as exploratory diagnostics. They provided no validated exclusion. The coarse wide contour produced an aliased winding of one for the squared detector \(-u^2\); the refined wide contour gave zero winding for both that detector and the simple detector \(u\). The thinner near-boundary run again showed why a sampled squared detector can alias, while its simple-detector winding and integrated contact counter were numerically zero. These observations are not additional certified counts. The interval calculation on (1) is the sole rigorous interior count established here.

## Reproduction and scope

From the repository root, run

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/complex_gap_boundary_anchor_ball.py \
    --floating-data research/n4-sym-index-dressed-entropy/work/complex-gap-boundary-anchor.json \
    --output research/n4-sym-index-dressed-entropy/work/complex-gap-boundary-anchor-ball.json
uv run research/n4-sym-index-dressed-entropy/work/complex_gap_schlesinger_ball.py
~~~

Both scripts pin python-flint 0.9.0. The anchor script consumes the numerical anchor only as a proposed center and validates it by sign and tail bounds. The second script refuses an anchor whose status is not certified.

This calculation removes the possibility of an actual contact in (1), including any candidate concealed by a canonical bundle jump. It leaves the rest of the principal strip uncounted. Extending the rectangle or combining its boundary with explicit collision and slit-lip bounds would be a separate task.
