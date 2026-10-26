# Full consecutive-chain current bound

Date: 2026-10-27. Batch 51, starting from `8488b1e`. An actual captured current with one forward second-color chain containing all \(N\) labels has a subquadratic joint nome/source coefficient bound on a normal disk of radius \(c_0/N^2\). The rank of this chain grows without restriction. The original central and diffuse filters, quadratic insertion degree, complete source, and full abelian quotient are retained. Its central polar part vanishes exactly; its unmarked diffuse polar part is explicit.

This bounds a specified family of actual residue currents. It does not identify their sum with the full physical current, control arbitrary capture forests, or estimate a filter after monomial-dependent Ward inverses have acted on it. A bounded external core is not included in the theorem.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The input is the actual internal residue formula from [the capture-bath calculation](macdonald-capture-bath-boundary-50.md#consecutive-second-color-chain). All arguments below are analytic; no numerical calculation or old check is rerun.

## Actual chain current

Set

\[
u=p^2,\qquad \tau=pt=-s,\qquad s=(1-h)^{1/2},\qquad q=-sz,
\qquad N=2m.
\tag{1}
\]

The square root is its germ at \(h=0\). Write
\(\theta(x)=\theta(x;q)\), \(Q=(q;q)_\infty\), and

\[
c=\frac{Q^2\theta(p)}{\theta(t)\theta(\tau)}.
\tag{2}
\]

Thus \(c\) is the complete abelian current on this terminating slice. The unitary gauge form has scalar \(c^N/N!\) and the paired bath of batch 50.

Take the ordinary successive residues defining the labeled forward chain

\[
Z_j=\tau^jX,\qquad 0\le j<N.
\tag{3}
\]

These are actual poles in a defining chamber with \(0<|q|\ll|\tau|^N<1\), generic \(p,\tau\), and no nonadjacent resonance. For example, use \(X=Z_0\) and the ratios \(Z_j/Z_0\) as coordinates; all specified pole radii lie in the annulus between \(|q|\) and \(1\). Successive contour deformations retain this flag among their signed residues. After all \(N-1\) captures there is no external center or residual bath. The surviving common rotation circle has unit winding and the rotation-invariant insertion is independent of \(X\).

Let \(C_N\) be the internal coefficient of this ordered flag, with the ordinary positive logarithmic residue convention of batch 50. Put

\[
G_N(h,p,z)=c^NC_N.
\tag{4}
\]

The corresponding captured unitary current with insertion \(F\) is

\[
\frac{\varepsilon}{N!}\,G_N
F(1,\tau,\ldots,\tau^{N-1}),
\qquad \varepsilon\in\{1,-1\},
\tag{5}
\]

where \(\varepsilon\) is the incidence of the chosen contour deformation. Its special-unitary counterpart is obtained by multiplying (5) by the complete \(c^{-1}(h,p,z)\) before any coefficient or normal extraction. Formula (5) is an actual inherited residue current, not a replacement of an external inherited period by a new compact torus.

The batch-50 formula and \(\theta(x)=-x\theta(x^{-1})\) give

\[
\boxed{
G_N=-Q^2p^{N^2}\tau^{-E_N}
\frac{\displaystyle\prod_{d=0}^{N-1}\theta(p\tau^d)}
{\displaystyle\theta(\tau^N)\prod_{d=1}^{N}\theta(p\tau^{-d})},
\qquad E_N=\frac{3N^2-N}{2}.
}
\tag{6}
\]

All source dependence in (6) is retained. In particular, \(q=-sz\) is not set to zero or replaced by an exterior source wall.

## Uniform coefficient theorem

Fix \(c_0>0\) and a window constant \(A>0\). Let

\[
\rho_N=\frac{c_0}{N^2},
\qquad
\|H(h)\|_{P,D}
=\sum_{a=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^a]H(h,p,z)\right|.
\tag{7}
\]

The coefficients use the continued physical \(z\)-series and its Laurent expansion in \(p\). Equivalently, expand the positive-source theta factors in \(z\), and expand each zero-source denominator \(1-p\tau^{-d}\) at \(p=0\). The common coefficient contours used below lie in this convergence chamber.

For \(G=U,SU\), define the regularized chain factors

\[
R_N^U=hG_N,
\qquad R_N^{SU}=hG_Nc^{-1}.
\tag{8}
\]

There is a constant \(B=B(c_0,A)\), independent of \(N,P,D\), such that for all sufficiently large even \(N\), and \(P,D\le AN^2\),

\[
\boxed{
\sup_{|h|\le\rho_N}
\|R_N^G(h)\|_{P,D}
\le
\exp\!\left(BN^{3/2}+BN\log(N+2)\right),
\qquad G=U,SU.
}
\tag{9}
\]

In particular this is \(\exp(o(N^2))\). Every \(R_N^G\) is holomorphic in \(h\) on this disk. For any \(J_h\le AN\), Cauchy's inequality also gives

\[
\boxed{
\sum_{j=0}^{J_h}\left\|[h^j]R_N^G\right\|_{P,D}
\le
\exp\!\left(B' N^{3/2}+B'N\log(N+2)\right).
}
\tag{10}
\]

The normal coefficient bound includes the cost \(\rho_N^{-J_h}\). It is not inferred from the wall value alone.

## Euler-product proof

Choose fixed \(\beta,\gamma>0\), with \(\beta\) sufficiently large in terms of \(c_0\), and use

\[
|p|=r_N=e^{-\beta/N},
\qquad |z|=v_N=e^{-\gamma/\sqrt N}.
\tag{11}
\]

Uniformly on \(|h|\le\rho_N\),

\[
|s^{\pm d}|\le e^{C/N}\quad(0\le d\le N),
\qquad
|q|\le e^{-\gamma/\sqrt N+C/N^2},
\qquad
|\tau^{-E_N}|\le e^C.
\tag{12}
\]

Hence all \(p\tau^{-d}\) in the denominator of (6) have modulus at most \(e^{-b/N}\), for a fixed \(b>0\). Their zero-source factors obey

\[
\prod_{d=1}^{N}|1-p\tau^{-d}|^{-1}
\le (C N)^N.
\tag{13}
\]

The zero-source numerator factors cost at most \(C^N\).

Because \(N=2m\), the remaining zero-source denominator is \(1-\tau^N=1-(1-h)^m\). Taylor's formula, uniformly on the indicated disk, gives

\[
1-(1-h)^m=mh\,(1+O(m|h|)),
\qquad
\left|\frac{h}{1-(1-h)^m}\right|\le\frac{C}{N}.
\tag{14}
\]

Its quotient by \(h\) has no zero on this disk for large \(N\).

For the positive-source factors use the exact product

\[
\theta(a;q)=(1-a)
\prod_{n\ge1}(1-aq^n)(1-a^{-1}q^n).
\tag{15}
\]

For every argument \(a=p\tau^{\pm d}\) occurring in (6), and also \(a=\tau^N\), both \(|a|\) and \(|a|^{-1}\) are at most \(e^{C_1/N}\). For all sufficiently large \(N\),

\[
|a^{\pm1}q^n|
\le e^{-\gamma n/(2\sqrt N)},
\qquad n\ge1.
\tag{16}
\]

For either numerator or denominator factors, use

\[
|1-x|\le1+|x|\le(1-|x|)^{-1},
\qquad |1-x|^{-1}\le(1-|x|)^{-1}.
\]

There are \(O(N)\) theta functions. Their entire source-positive product, together with \(Q^2\), is therefore bounded by a fixed multiple of

\[
\prod_{n\ge1}
\left(1-e^{-\gamma n/(2\sqrt N)}\right)^{-C_2N}.
\tag{17}
\]

For \(\epsilon>0\),

\[
\log\prod_{n\ge1}(1-e^{-\epsilon n})^{-1}
=\sum_{k\ge1}\frac1{k(e^{\epsilon k}-1)}
\le\frac{\pi^2}{6\epsilon}.
\tag{18}
\]

Thus (17) costs \(\exp(O(N^{3/2}))\). Equations (12)--(18) bound \(R_N^U\) on (11) by the right side of (9).

For the complete special-unitary quotient, inversion gives

\[
c^{-1}
=-\frac{\tau}{p}
\frac{\theta(p/\tau)\theta(\tau)}{Q^2\theta(p)}.
\tag{19}
\]

This adds only a fixed number of Euler products. Its zero-source denominator costs \(O(N)\), and its source-positive factors cost \(\exp(O(\sqrt N))\). It is holomorphic in \(h\) on the same contour family. This proves the same contour estimate for \(R_N^{SU}\), with every normal derivative of \(c^{-1}\) included.

The series of (6) and (19) converge normally on (11): their source-positive inverse arguments have modulus less than one by (16), and their zero-source inverse arguments do so by (13). Cauchy extraction of a coefficient with \(|\nu|\le P\), \(0\le a\le D\), costs at most

\[
r_N^{-P}v_N^{-D}
=\exp\left(\frac{\beta P}{N}+\frac{\gamma D}{\sqrt N}\right).
\tag{20}
\]

The finite number \((2P+1)(D+1)\) of coefficients adds only a polynomial. For quadratic \(P,D\), (20) has logarithm \(O(N^{3/2})\), proving (9). The same estimate is uniform in \(h\); applying the normal Cauchy formula gives (10). No separate source-pole residue or wall substitution is used.

## Literal filter and mark

For \(X_N=p_1(Z)p_{-1}(Z)\), the normalized chain value is exactly

\[
\boxed{
x_N(h)=\frac{X_N(1,\tau,\ldots,\tau^{N-1})}{N^2}
=-\frac{s^{1-N}(1-s^N)^2}{N^2(1+s)^2}.
}
\tag{21}
\]

Consequently \(x_N=O(h^2)\), uniformly in \(N\) on the disk in (7), and

\[
\sup_{|h|\le\rho_N}|x_N(h)|\le\delta_N,
\qquad \delta_N=C\rho_N^2=O(N^{-4}).
\tag{22}
\]

Keep the original integers \(K,J\), set \(L=K-J\ge1\), and use

\[
C_K(1-x)=\sum_{j=0}^{J}\binom Kj(1-x)^jx^{K-j},
\qquad D_K(1-x)=1-C_K(1-x).
\tag{23}
\]

For a nonnegative normalized mark \(r\), the exact finite insertion is \(x^rB_K(1-x)\), where \(B_K=C_K\) or \(D_K\). On (22),

\[
\begin{aligned}
|x_N^r C_K(1-x_N)|
&\le \delta_N^r A_N,\\
|x_N^r D_K(1-x_N)|
&\le \delta_N^r(1+A_N),\\
A_N&=2^K(1+\delta_N)^K\delta_N^L.
\end{aligned}
\tag{24}
\]

These are bounds on the unchanged, summed filter evaluated inside the actual chain current. In the quadratic regime \(K=O(N^2)\), \(L\asymp N^2\),

\[
\log A_N\le-4L\log N+O(K+L).
\tag{25}
\]

In particular the diffuse multiplier is bounded and the central one is superquadratically small on this disk. Since \(x_N\) depends only on \(h\), multiplying (9) and (10) by the appropriate estimates from (24), with the normal Cauchy step performed on the whole product, proves the same subquadratic coefficient bound for both literal filtered currents and all \(r=O(N^2)\). Equation (24) remains the precise estimate if a different threshold regime is desired; no threshold change is made.

## Exact polar coefficient

At \(h=0\), the \(p\)-theta quotient in (6) is one: its numerator and denominator each contain \(m\) copies of \(\theta(p)\) and \(m\) copies of \(\theta(-p)\). Moreover

\[
\frac{\theta(\tau^N;q)}{h}\longrightarrow mQ^2,
\qquad \tau^{-E_N}\longrightarrow(-1)^m.
\]

Thus

\[
\boxed{
[h^{-1}]G_N=\frac{(-1)^{m+1}}{m}p^{N^2}.
}
\tag{26}
\]

There are no more singular normal powers. The full source cancels in (26), while the full special-unitary polar coefficient is

\[
\boxed{
[h^{-1}](G_Nc^{-1})
=\frac{(-1)^{m+1}}{m}\frac{p^{N^2}}{c(0,p,z)}.
}
\tag{27}
\]

The quotient in (27) follows from multiplying the complete current by \(c^{-1}(h,p,z)\) first; all its higher normal jets are present in (9)--(10).

The insertion in the central sector vanishes to normal order \(2(r+L)\), while the diffuse insertion vanishes to order \(2r\). Therefore every central full-chain current and every positively marked diffuse full-chain current is normal-holomorphic. The only polar contribution in this family is the unmarked diffuse coefficient (26) or (27), with the actual incidence and \(1/N!\) from (5). For \(N=2m\), its contribution to \(\operatorname{pr}_{<m}(h^m\mathcal I)\) is confined to degree \(m-1\); this statement concerns this family, not the entire degree-\(m-1\) coefficient of the physical current.

Here the extra mark is explicitly \(x_N^r=(X_N/N^2)^r\). If an additional adjoint mark \(((X_N-1)/N^2)^r\) is requested, replace it by \((x_N-N^{-2})^r\) throughout. The coefficient bound still holds, with disk magnitude at most \((N^{-2}+\delta_N)^r\). Its diffuse polar coefficient is instead multiplied by \((-N^{-2})^r\); it is not claimed to vanish for positive \(r\). The complete adjoint source already has the required scalar subtraction through the single abelian quotient.

## Family scope and external boundary

Relabeling the chain, reversing its presentation, or changing the order of its ordinary captures changes only finite incidence and enumeration data. Any explicitly specified family with at most \(\exp(O(N\log N))\) unit-incidence flags preserves (9)--(10) after signed summation. For example, \(N!\) label orders and at most \((N-1)!\) capture orders give such an upper bound. This does not assert that this enumeration is a disjoint expansion of the original gauge period. Its full Ward reconstruction also has monomial-dependent scalar inverses; estimating those after applying them to the original filter is a separate problem.

For reference, a length-\(k\) forward chain coupled to one external center has the exact endpoint bath

\[
\boxed{
\prod_{j=0}^{k-1}w(\tau^jv)
=t^{-2k}
\frac{\theta(v)\theta(\tau^{k-1}v)}
{\theta(v/\tau)\theta(\tau^kv)}
\frac{\theta(p\tau^{k-1}v)}{\theta(pv/\tau)}
\frac{\theta(v/p)}{\theta(\tau^kv/p)}.
}
\tag{28}
\]

It follows by telescoping (10) of the batch-50 note. Only eight endpoint theta factors remain, independent of \(k\). At the wall it is \(p^{2k}\) for even \(k\), and \(p^{2k-2}w(v)\) for odd \(k\). Formula (28) retains all normal dependence, but it has external poles and an inherited center contour. The scalar proof above has no such remaining period. Extending its bound to a bounded external core requires a valid joint contour estimate or complete residue treatment for that period; endpoint counting alone does not provide it.
