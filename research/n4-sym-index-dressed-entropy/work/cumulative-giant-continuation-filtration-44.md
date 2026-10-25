# Giant-sector continuation and the physical filtration

Date: 2026-10-25. Batch 44, baseline 3ee47cb. The exploration entry was reread in full. This note identifies a recent exact rank-duality theorem and determines what its expansion prescription supplies for the physical coefficient problem. An elementary balanced specialization shows that its individual continued sectors have unbounded negative physical height, collective poles depending on the sector rank, and contributions from ranks proportional to the full charge height after projection to nonnegative charges. The theorem can still be correct, and the coefficientwise positive-cone projection can still exist. These facts prevent a direct transfer of a two-denominator letter estimate to the previously established Fredholm finite-window bound. They do not rule out a useful regrouping of the continued sectors.

No numerical computation is used.

## Source theorem

The primary source is Min-xin Huang, [*Giant Graviton Expansions from Symmetric Functions and Free Fermions*, arXiv:2610.18452v1](https://arxiv.org/html/2610.18452v1#S2), submitted 2026-10-13. Section 2 proves

$$
\frac{I_N(t,u,v;p,q)}{I_\infty(t,u,v;p,q)}
=\sum_{m\ge0}t^{mN}C_m,
\qquad
C_m=I_m(t^{-1},q,p;v,u),
\qquad pq=tuv.
\tag{1}
$$

Its prescription keeps \(0<|t|<1\) fixed and uses

$$
(u,v,p,q)=\varepsilon(u_0,v_0,p_0,q_0),
\qquad p_0q_0=tu_0v_0.
\tag{2}
$$

At each \(\varepsilon\)-order the fixed-rank dual coefficients are rationally continued in their first argument to \(t^{-1}\); the sector sum converges at that order. This is not a claim about the simultaneous physical radial expansion. In particular, the dual expression denotes that continued coefficient prescription, rather than an unchanged unitary contour at \(|t^{-1}|>1\).

The dual letter is

$$
\widehat f_k
=1-\frac{(1-t^{-k})(1-p^k)(1-q^k)}{(1-u^k)(1-v^k)}.
\tag{3}
$$

There are only two scalar denominators in (3). The issue below is whether the prescribed coefficient continuation permits a physical Wiener estimate using them. The source does not prove the full three-species giant expansion, whose cycles carry additional data.

## Exact balanced specialization

Set

$$
v=p=q=0.
\tag{4}
$$

This respects the balance relation and leaves the original letter

$$
f_k=t^k+u^k-t^ku^k
=t^k+(1-t^k)u^k.
\tag{5}
$$

Write \(Z_N(t,u)\) for its normalized-Haar matrix integral. The pure-\(t\) Hall–Littlewood decomposition is particularly simple: the residual substitution sends every homogeneous symmetric function of degree \(d\) to \(u^d\) times itself. Therefore the diagonal coefficient indexed by \(\lambda\) is exactly \(u^{|\lambda|}\), and finite-rank orthogonality gives

$$
Z_N(t,u)
=\sum_{\ell(\lambda)\le N}
\frac{u^{|\lambda|}}{(t;t)_{N-\ell(\lambda)}}
=\sum_{\ell=0}^N
\frac{u^\ell}{(u;u)_\ell(t;t)_{N-\ell}}.
\tag{6}
$$

The second equality uses the partition generating series at exact length \(\ell\). It also gives the independent rank-generating identity

$$
\sum_{N\ge0}Z_N(t,u)\zeta^N
=\frac1{(\zeta;t)_\infty(\zeta u;u)_\infty}.
\tag{7}
$$

The stable factor is

$$
Z_\infty(t,u)=\frac1{(t;t)_\infty(u;u)_\infty}.
\tag{8}
$$

The continued sector prescribed by (1) is exactly

$$
\boxed{
C_m(t,u)
=\frac{(-1)^m t^{m(m+1)/2}}{(t;t)_m}
\frac{(u;u)_\infty}{(t^{-m}u;u)_\infty}.
}
\tag{9}
$$

Here every coefficient in \(u\) is first interpreted as a rational function of \(t\). To derive (9) directly from the length trace, use

$$
\sum_\lambda u^{|\lambda|}z^{\ell(\lambda)}
=\prod_{j\ge1}(1-zu^j)^{-1}
\tag{10}
$$

with \(z=t^{-m}\), divide by the trace \(\prod_{j\ge1}(1-u^j)^{-1}\), and use

$$
\frac1{(t^{-1};t^{-1})_m}
=\frac{(-1)^m t^{m(m+1)/2}}{(t;t)_m}.
\tag{11}
$$

The same expression is the normalized residue at the pole \(\zeta=t^{-m}\) of (7): multiplying by \(1-\zeta t^m\) and evaluating at that pole produces (9) after multiplication by \((t;t)_\infty(u;u)_\infty\). Thus the collective pole below is already visible without a choice of polynomial basis.

## Physical height and a sharp rank example

Use the physical height inherited from the original scalar fugacities,

$$
h(t^r u^d)=2(r+d).
\tag{12}
$$

For each \(d\ge0\), the most negative power of \(t\) in the coefficient of \(u^d\) in

$$
\frac{(u;u)_\infty}{(t^{-m}u;u)_\infty}
\tag{13}
$$

is \(t^{-md}\), with coefficient one. Indeed, it comes uniquely from taking \(d\) copies from \((1-t^{-m}u)^{-1}\). Any use of a denominator factor indexed by \(j>1\) uses fewer than \(d\) such copies at total \(u\)-degree \(d\); a nonconstant numerator term has the same effect. Since \((t;t)_m^{-1}\) has constant term one and only nonnegative powers of \(t\), equation (9) implies

$$
\boxed{
\operatorname{ord}_t[u^d]\bigl(t^{mN}C_m(t,u)\bigr)
=mN+\frac{m(m+1)}2-md.
}
\tag{14}
$$

The corresponding monomial has nonzero coefficient \((-1)^m\) and height

$$
h_{m,d}=2mN+m(m+1)-2(m-1)d.
\tag{15}
$$

For every fixed \(m\ge2\), this tends to \(-\infty\) with \(d\). For \(m=1\), infinitely many distinct monomials have the same height \(2N+2\). Hence these ordered sectors do not individually belong to the original height-completed coefficient algebra. Equation (15) is an exact statement about their support, not a growth estimate produced by taking absolute values.

Projection to nonnegative \(t,u\) exponents changes the conclusion but does not recover the Fredholm rank range. For every odd \(m\ge1\), put

$$
d=N+\frac{m+1}2.
\tag{16}
$$

The exponent in (14) is then zero, and its coefficient is unique. Consequently

$$
\boxed{
[t^0u^{N+(m+1)/2}]\bigl(t^{mN}C_m(t,u)\bigr)
=-1
\qquad(m\text{ odd}).
}
\tag{17}
$$

This is a physical nonnegative-charge coefficient of height

$$
H=2N+m+1.
\tag{18}
$$

Thus an actual continued sector with \(m=H-2N-1\) contributes to that finite physical window. With \(H\) proportional to \(aN^2\), such ranks are proportional to \(aN^2\). They cannot be replaced by the Fredholm cutoff \(m=O(aN)\). These are different sector decompositions.

This does not mean that the positive-charge projection of (1) is ill-defined. At fixed \(d,r\ge0\), (14) tends to \(+\infty\) as \(m\to\infty\), so only finitely many sectors can contribute to \([t^ru^d]\). A finite positive-charge window therefore has a finite projected sector sum in this specialization. Its rank range and required cancellation differ from those of the height-local Fredholm expansion.

## Collective pole and contour implication

For fixed generic \(0<|t|<1\), (9) has a simple pole at

$$
u=t^m.
\tag{19}
$$

The factor \(1-t^{-m}u\) vanishes there; the numerator and all other factors are nonzero. The ordered Taylor series in \(u\) consequently has radius at most \(|t|^m\). A chamber such as \(|u|<|t|\), motivated by the residual letter \((t^{-1}-1)u/(1-u)\), is insufficient uniformly in \(m\). The collective pole is caused by the complete rank-\(m\) contraction, and is absent from a letterwise inspection.

No fixed positive choice of \(|u|,|t|<1\) lies inside \(|u|<|t|^m\) for every \(m\). Continuing beyond those poles can be meaningful, but it changes the coefficient or contour prescription and must be treated before estimating the full sum. In the exact generating function (7), the additional pole family \(\zeta=u^{-j}\), \(j\ge1\), makes the omitted contour data explicit. This observation suggests joint residue regrouping; it does not by itself prove a useful bound for that regrouping.

## Consequence

The recent theorem provides an exact smaller-rank dual source with two scalar denominators under a stated ordered expansion. Its own prescription does not yield the complete physical-window estimate needed for an exponent better than \(5/4\). Equations (14), (17), and (19) locate the missing step: one must regroup the ordered sectors or otherwise prove a transfer compatible with the original physical projection and its macroscopic rank range. Bounding the displayed dual letter or a fixed-rank continued scalar measure alone does not supply that transfer.

No new entropy upper bound or conclusion about the original proposition is claimed here.
