# Source-retaining residue capacity

Date: 2026-10-20. A common central contour deformation against $h$ fixed exceptional slots has an exact residue expansion involving at most $2h$ captured core variables. The statement retains an arbitrary jointly holomorphic physical source and every exceptional pair factor. It does not require an Andréief representation of that source. The mechanism is the finite jet dimension of the one-variable pole divisor, together with the quadratic core diagonal zero. Mixed-square coefficients remain in the exceptional factor and are not set to zero. Combining this local identity with a primitive forward-node subset using at most $D$ original anchors gives a conditional bound of $3D$ marked original roots and a retained core of at least $N-4D$ slots. The missing global requirement is an actual deformation of the original compact trace current with all its boundary faces included. The deduction awaits independent review.

This note complements the simultaneous subset current of [double-scalar-growing-wall-subset.md](double-scalar-growing-wall-subset.md), the exact finite capture border of [double-scalar-capture-determinant.md](double-scalar-capture-determinant.md), the complete mean current of [double-scalar-closed-mean-current.md](double-scalar-closed-mean-current.md), and the nonzero local square current of [double-scalar-trace-square-period.md](double-scalar-trace-square-period.md). It concerns the source-retaining core residue operation, not an estimate of individual colored Young activities.

## Central pole divisor

Use

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{1}
$$

Let $U\Subset\mathbb C^*$ be a sufficiently small central domain. Assume, for every $s,s'\in\{t,u\}$,

$$
sU\cap U=\varnothing,
\qquad ss'U\cap U=\varnothing.
\tag{2}
$$

The closures may be used in (2) to supply strict margins. Near a common primitive cubic scalar phase, a fixed sufficiently small central domain has this property. No condition on $D$ times the scalar phase splitting is needed for this elementary separation.

Fix $h$ exceptional physical slots $E=(e_1,\ldots,e_h)$, and define their one-body interaction with a core variable by

$$
W_E(w)=\prod_{a=1}^h Q(w/e_a).
\tag{3}
$$

Its possible poles in $U$ are

$$
w=s e_a,\qquad w=e_a/s,
\qquad s=t,u.
\tag{4}
$$

For one fixed $e_a$, a forward candidate $se_a\in U$ and an inverse candidate $e_a/s'\in U$ would imply $ss'U\cap U\ne\varnothing$. Thus all its candidates in $U$ have one orientation, and there are at most two, counted with multiplicity. At $t=u$, two simple candidates can merge into one double candidate; this preserves the count. After cancellation of numerator zeros, let the actual pole divisor of $W_E(w)\,dw/w$ in $U$ be

$$
\mathfrak d_E=\sum_{a\in\mathcal A}m_a[a],
\qquad M=\sum_{a\in\mathcal A}m_a\le2h.
\tag{5}
$$

Colliding exceptional slots also preserve the multiplicity bound $2h$. The set $\mathcal A$, the orders $m_a$, and their coefficients are allowed to depend meromorphically on all exceptional variables.

There is no central descendant enlargement of (4). Once a core variable is captured at $a\in U$, its new pair factor $Q(w/a)$ has poles at $sa,a/s\notin U$, by the first part of (2). A later core variable therefore sees no new pole in $U$ from that capture. This observation is local to the common central domain; it does not constrain later transports outside $U$.

## Full source and diagonal factor

For core variables $w_1,\ldots,w_n\in U$, the first part of (2) makes

$$
\prod_{i<j}Q(w_i/w_j)=\Delta_n(w)^2 A_n(w),
\qquad
\Delta_n(w)=\prod_{i<j}(w_j-w_i),
\tag{6}
$$

with $A_n$ jointly holomorphic on $U^n$. No nonvanishing assumption on $A_n$ is needed. Explicitly, each pair contributes

$$
\frac{Q(w_i/w_j)}{(w_j-w_i)^2}
=-\frac{(1-tu w_i/w_j)(1-tu w_j/w_i)}
{w_iw_j\prod_{s=t,u}(1-sw_i/w_j)(1-sw_j/w_i)}.
\tag{7}
$$

All remaining interactions with already marked central slots are also holomorphic on $U$ and can be included in a symmetric holomorphic function $H_n(w;E)$. In the physical application this function contains $A_n$, the actual source $F=e^{R_N}B_N$, and every other regular factor. It need not factor over the core coordinates. The physical source is evaluated on its original complete alphabet throughout.

Write $K_{\mathrm{exc}}(E)$ for every factor involving only exceptional or previously marked slots, including their full pair kernel and any coefficient inherited from earlier captures. This factor may have mixed composite poles. For a core contour $\gamma\subset U$, define

$$
\mathcal J_n(\gamma;E)
=\frac{K_{\mathrm{exc}}(E)}{n!}
\int_{\gamma^n}\Delta_n(w)^2H_n(w;E)
\prod_{j=1}^nW_E(w_j)\,d\mu(w_j),
\qquad d\mu(w)=\frac{dw}{2\pi iw}.
\tag{8}
$$

Every contour, pole tube, and source evaluation below must remain in one common domain of holomorphy of the original $F$. Replacing $F$ by an independent lower-rank source is not part of (8).

## Exact truncated current

Suppose $\gamma_+-\gamma_-$ is homologous in $U\setminus\mathcal A$ to the sum $\rho$ of positively oriented small circles around the crossed poles. All other poles are excluded. This is a statement about the complete contour difference: if the original deformation has connector or endpoint pieces, those pieces are included in $\gamma_+-\gamma_-$.

Because there are no core pair poles in $U^n$, the ordinary product expansion is legitimate for the full form (8):

$$
\mathcal J_n(\gamma_+;E)
=K_{\mathrm{exc}}(E)
\sum_{k=0}^{n}\frac1{k!(n-k)!}
\int_{\rho^k\times\gamma_-^{n-k}}
\Delta_n(w)^2H_n(w;E)
\prod_{j=1}^nW_E(w_j)\,d\mu(w_j).
\tag{9}
$$

In fact every term with $k>M$ vanishes:

$$
\boxed{
\mathcal J_n(\gamma_+;E)
=K_{\mathrm{exc}}(E)
\sum_{k=0}^{\min(n,M)}\frac1{k!(n-k)!}
\int_{\rho^k\times\gamma_-^{n-k}}
\Delta_n(w)^2H_n(w;E)
\prod_jW_E(w_j)\,d\mu(w_j),
\qquad M\le2h.
}
\tag{10}
$$

Here is a direct proof that also handles confluence and the coupled source. Expand $\rho^k$ by assigning its $k$ variables to the pole sites. Suppose $k_a$ of them surround a site $a$ of order $m_a$. Write those variables as $a+z_i$. Their mutual diagonal factor is divisible by

$$
\Delta_{k_a}(z)^2,
\tag{11}
$$

whose total degree is $k_a(k_a-1)$. After factoring the pole denominators, everything else is holomorphic in these variables. The coefficient required by the simultaneous residue has degree at most $m_a-1$ in each variable, hence total degree at most $k_a(m_a-1)$. If $k_a>m_a$, (11) already has greater total degree, so that residue is zero. Therefore every nonzero capture has $k_a\le m_a$ at every site, and $k\le\sum_a m_a=M$.

This proof does not differentiate or expand the physical source separately, does not bound its absolute value, and does not assume that the captures occur at distinct nodes. It remains valid for a multiple pole as an exact jet statement.

For generic simple nodes, (10) becomes the usual subset formula. Put

$$
r_a=\operatorname*{Res}_{w=a}W_E(w)\frac{dw}{w}.
\tag{12}
$$

Then the contribution of a subset $S\subset\mathcal A$, $k=|S|\le n$, is

$$
\frac{K_{\mathrm{exc}}(E)}{(n-k)!}
\left(\prod_{a\in S}r_a\right)
\int_{\gamma_-^{n-k}}
\Delta_n(S,Y)^2H_n(S,Y;E)
\prod_jW_E(y_j)\,d\mu(y_j).
\tag{13}
$$

The $k!$ assignments of distinct nodes to captured labels cancel the $1/k!$ in (10). Consequently the normalization is the natural remaining $1/(n-k)!$; no factor $n^k$ is introduced by the choice of captured core labels. Every full-source value, core-to-capture factor, and exceptional coefficient remains in (13).

## Finite jet factorization

The precise finite-rank statement behind (10) can be expressed without changing its source assumptions. Let the residue functional of the one-body form be

$$
\mathcal R(f)
=\sum_{a\in\mathcal A}\sum_{\ell=0}^{m_a-1}
c_{a,\ell}J_{a,\ell}(f),
\qquad
J_{a,\ell}(f)=\frac{f^{(\ell)}(a)}{\ell!}.
\tag{14}
$$

The product rule gives

$$
\mathcal R(fg)=\sum_{a\in\mathcal A}\sum_{p,q=0}^{m_a-1}
J_{a,p}(f)\,C^{(a)}_{pq}\,J_{a,q}(g),
\qquad
C^{(a)}_{pq}=
\begin{cases}
c_{a,p+q},&p+q<m_a,\\
0,&p+q\ge m_a.
\end{cases}
\tag{15}
$$

Thus the residue bilinear form factors through the $M$-dimensional jet space

$$
\bigoplus_{a\in\mathcal A}\mathbb C[w]/(w-a)^{m_a}.
\tag{16}
$$

For polynomial moments, with $U_{i,(a,p)}=J_{a,p}(w^i)$, the contour moment matrix changes by

$$
\Delta\mathsf M=U\left(\bigoplus_a C^{(a)}\right)U^{\mathsf T},
\qquad\operatorname{rank}\Delta\mathsf M\le M.
\tag{17}
$$

When $H_n$ factorizes into one-body factors, Andréief turns the complete integral into a moment determinant and (17) is its ordinary rank-$M$ update. For a general coupled $H_n$, that scalar determinant replacement is not justified. Equations (10) and (15), however, remain exact: they express the finite jet residue operation on the full alternating kernel before the arbitrary symmetric source is integrated. This is the source-retaining meaning of the finite-rank residue mechanism here.

The number of captured variables does not give a linear bound on the total source jet order. At one pole of order $m$, a term with $k\le m$ captured variables has total residue degree $k(m-1)$; removing the diagonal factor of degree $k(k-1)$ leaves degree $k(m-k)$ for the holomorphic factors. This quadratic allowance is attained by a simple analytic source. With additive local coordinates $z_i$ and $H(z)=\exp(\tau\sum_i z_i)$,

$$
\boxed{
\frac1{k!}\operatorname*{Res}_{z_1=\cdots=z_k=0}
\Delta_k(z)^2 e^{\tau\sum_i z_i}
\prod_{i=1}^k\frac{dz_i}{z_i^m}
=(-1)^{k(k-1)/2}
\left[\prod_{j=0}^{k-1}\frac{j!}{(m-k+j)!}\right]
\tau^{k(m-k)}.
}
\tag{17a}
$$

Indeed, Andréief expresses the left side as the determinant with entries $\tau^{m-1-i-j}/(m-1-i-j)!$ for $0\le i,j<k$, where a negative factorial denotes a zero entry. Factoring the powers of $\tau$ leaves degree $k(m-k)$. Factoring $1/(m-1-i)!$ from row $i$ turns the remaining columns into falling factorials in $m-1-i$; their Vandermonde determinant gives the displayed constant. Taking $k$ near $m/2$ therefore gives source-parameter degree of order $m^2$, although only $k\le m$ variables are captured. A fixed-width source norm might control the corresponding derivative cost, but that requires an estimate beyond the mark count. Formula (17a) is a generic holomorphic-source example; it does not assert a quadratic degree obstruction for the completed physical Fourier-trace current, whose source and cancellations must be retained.

## Composite capture and marked root

A double capture can leave a nonzero mixed-square pole in $K_{\mathrm{exc}}(E)$ or in the evaluated regular factors. Nothing in the degree proof removes that coefficient. It only bounds the number of central core variables involved. For example, two distinct core nodes can be captured simultaneously and their coefficient can subsequently have a pole when two exceptional slots approach a product-content relation. The double capture uses two of the $M\le2h$ available jet slots. Its external period is therefore compatible with (10), including the nonzero square period established in the trace-square note.

More generally, hold the complete exceptional tuple fixed while performing one central deformation. The no-descendant property after (5) prevents each core capture from recursively enlarging the central node pool. Further external contour motion may change that pool or produce additional residue strata; it must be incorporated into one completed current before applying a global count. Reapplying the bound independently at an unbounded sequence of unrelated stages would not give a total $2h$ bound.

Suppose now that an exact primitive simultaneous forward-node current has used $a\le D$ original anchor labels, and all $D$ auxiliary physical slots are kept as the exceptional alphabet. Any of them that lies in $U$ introduces no central pole, so the number $h$ of relevant exceptional slots is at most $D$. On one central deformation satisfying the hypotheses of (10), at most $2h\le2D$ additional original core labels are captured. Therefore

$$
\boxed{
\#\{\text{marked original roots}\}\le a+2h\le3D,
\qquad
n_{\mathrm{retained}}\ge r-3D=N-4D.
}
\tag{18}
$$

Overlaps only improve the count. This is a conditional exact support bound, not a uniform norm of the captured coefficients. In particular it supplies neither an estimate for the retained signed core nor a bound for the uncanceled composite exceptional poles.

## Real trace and cycle requirement

There is a useful local coordinate check that the pole count is compatible with the original trace constraint. Let $r$ original angular offsets obey $\sum_i\xi_i=0$, and select one already marked original root as reference, say $\xi_r$. Put

$$
\zeta_i=\xi_i-\xi_r\quad(1\le i<r),
\qquad
\xi_r=-\frac1r\sum_{i<r}\zeta_i.
\tag{19}
$$

Scale every physical slot by $v_r^{-1}$. The reference root becomes $1$; all pair kernels and the gauge-invariant actual source are unchanged. The other original roots are $e^{2\pi i\zeta_i}$, and the scaled auxiliary slots remain independent holomorphic coordinates. Thus the same fixed-node pole list can be used in a local quotient chart on the original complexified trace manifold, without putting a complex value into the real trace parameter. The induced real measure obeys

$$
dH_{r-1}(\xi)=\frac1{\sqrt r}\,d^{r-1}\zeta.
\tag{20}
$$

The actual compact trace section becomes the coupled polytope determined by $\xi_i\in[-L,L]$ through (19), rather than a product of independent closed core contours. Equation (19) therefore does not prove that its global current can be replaced by the product cycle in (8). Boundary faces of that polytope, and the simultaneous scaling of the auxiliary cycles when the reference root moves, must be retained in an actual deformation. Nor does proving (10) at fixed holomorphic Fourier parameter authorize exchanging a continued, nondecaying Fourier trace integral with the residue operation.

The precise unresolved step is consequently geometric and analytic: construct a completed central deformation of the original compact trace current on which the full source has one common annular neighborhood, and then control the finite residue current (10) together with its full exceptional coefficient. The finite jet capacity and the $O(D)$ local marked-root count survive both the coupled physical source and mixed-square capture; they do not by themselves construct that completed cycle or its norm.
