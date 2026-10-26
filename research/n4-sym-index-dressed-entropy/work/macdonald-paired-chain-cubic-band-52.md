# Paired-chain cancellation and cubic source band

Date: 2026-10-27. Batch 52, starting from `8e830f4`. Pairing the equal-parity theta factors of the actual full-chain current before taking absolute values removes the source-window limitation of the batch-51 estimate for finitely many normal jets. Joint nome and source windows of size \(O(N^3)\), together with \(O(N)\) normal jets, have norm \(\exp(O(N^{3/2}+N\log N))\). A compact-circle perturbation then extends the bound to the actual fully backward chain, whose carrier has a cubic source band. The original finite filters and the complete special-unitary quotient remain inside both currents.

The estimate uses a smaller, polynomial normal radius when the window grows. It does not assert the same bound for the entire untruncated germ on the old \(c/N^2\) disk. It does control the finite normal projection on that disk. Nor does a scalar-weight estimate below reconstruct the original filter after monomial-dependent Ward inverses have acted on it.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The input is the actual [full-chain current](macdonald-full-chain-current-bound-51.md); its inherited common rotation cycle has already been evaluated exactly. No numerical calculation or old check is rerun.

## Actual coefficient and theorem

Let \(N=2m\), \(\tau=pt=-s\), \(s=(1-h)^{1/2}\), \(q=-sz\), and \(\theta(a)=\theta(a;q)\). For the ordered forward chain containing all labels, write

\[
G_N=c^NC_N
=-Q^2p^{N^2}\tau^{-E_N}
\frac{\prod_{d=0}^{N-1}\theta(p\tau^d)}
{\theta(\tau^N)\prod_{d=1}^{N}\theta(p\tau^{-d})},
\qquad E_N=\frac{3N^2-N}{2},\quad Q=(q;q)_\infty.
\tag{1}
\]

The actual unitary captured current is \(\varepsilon G_NF_{\rm chain}/N!\), with its inherited incidence \(\varepsilon\). Put

\[
R_N^U=hG_N,\qquad R_N^{SU}=hG_Nc^{-1},
\qquad c=\frac{Q^2\theta(p)}{\theta(\tau/p)\theta(\tau)}.
\tag{2}
\]

For nonnegative integer windows \(P,D,J\), define

\[
\mathcal N_{P,D,J}(H)
=\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|[h^jp^az^b]H\right|,
\qquad M=N+\sqrt{P+D+1}.
\tag{3}
\]

The continued Laurent/source coefficient convention is the one in the batch-51 theorem. For fixed \(A\), there is a constant \(C_A\) such that, for all sufficiently large even \(N\),

\[
\boxed{
\mathcal N_{P,D,J}(R_N^G)
\le \exp\!\left(C_A M+C_A(N+J)\log(NM+2)\right),
\qquad G=U,SU,\quad J\le AN.
}
\tag{4}
\]

In particular, if \(P,D\le AN^3\), the logarithm in (4) is \(O_A(N^{3/2}+N\log N)\). More generally the bound remains subquadratic whenever \(P+D=o(N^4)\), with polynomial windows and \(J=O(N)\).

## Uniform theta derivative

Fix constants \(\gamma\gg\beta\gg\eta>0\). Use the common coefficient contours and normal disk

\[
|p|=e^{-\beta/M},\qquad |z|=e^{-\gamma/M},
\qquad |h|\le r_{N,M}:=\frac{\eta}{NM}.
\tag{5}
\]

Let \(\nu=\log s\). Uniformly on this disk, \(|\nu|\le C\eta/(NM)\). If \(a=p\epsilon e^{u\nu}\), with \(\epsilon\in\{1,-1\}\) and \(-N\le u\le N\), then

\[
|a|\le e^{-b/M},\qquad
|a^{\pm1}q^n|\le e^{-b'n/M},\quad n\ge1,
\tag{6}
\]

for fixed \(b,b'>0\). Thus the full theta function is nonzero on every path used below, and its logarithmic derivative satisfies

\[
\left|a\partial_a\log\theta(a;q)\right|
\le CM+C\sum_{n\ge1}\frac{e^{-b'n/M}}{1-e^{-b'n/M}}
\le CM\log(M+2).
\tag{7}
\]

For the last inequality, the terms \(n\le M\) are bounded by \(CM/n\), and the remaining geometric tail by \(CM\). Equation (7) follows directly from the convergent Euler product, so the entire source is included. A logarithm along each nonvanishing path is sufficient; no global branch is assumed.

## Pair before taking absolute values

In (1), pair numerator index \(d\) with denominator index \(e(d)\), where

\[
e(0)=N,\qquad e(d)=d\quad(1\le d<N).
\tag{8}
\]

Because \(N\) is even, each pair has the same sign at \(h=0\). Join its denominator argument \(p(-1)^d e^{-e(d)\nu}\) to its numerator argument \(p(-1)^d e^{d\nu}\) along the logarithmic segment. All its exponents lie between \(-N\) and \(N\), and

\[
\sum_{d=0}^{N-1}(d+e(d))=N^2.
\]

Integrating (7) along these paths proves the common-contour bound

\[
\boxed{
\left|
\frac{\prod_{d=0}^{N-1}\theta(p\tau^d)}
{\prod_{d=1}^{N}\theta(p\tau^{-d})}
\right|
\le \exp\!\left(CN^2|\nu|M\log(M+2)\right)
\le \exp\!\left(CN\log(M+2)\right).
}
\tag{9}
\]

The ratio equals one at \(h=0\); (9) measures its actual displacement from that cancellation. Bounding the \(O(N)\) numerator and denominator Euler products independently would instead lose an \(O(NM)\) exponent.

The remaining theta factor also admits its complete cancellation. Write

\[
\mathcal E(a;q)=\prod_{n\ge1}(1-aq^n)(1-a^{-1}q^n),
\qquad \mathcal E(1;q)=Q^2.
\]

Along \(a=e^{tN\nu}\), \(0\le t\le1\), the source-positive version of (7) applies. Since \(\tau^N=s^N\),

\[
\left|\frac{Q^2}{\mathcal E(s^N;q)}\right|
\le \exp\!\left(CN|\nu|M\log(M+2)\right)
\le(M+2)^C.
\tag{10}
\]

Also,

\[
\left|\frac{h}{1-s^N}\right|\le\frac CN,
\qquad |\tau^{-E_N}|\le\exp(CN^2|\nu|)\le e^C,
\tag{11}
\]

because \(M\ge N\). The quotient in (11) is holomorphic on the disk in (5) for large \(N\). Equations (9)--(11) prove

\[
\boxed{
\sup_{(5)}|R_N^U|
\le\exp\!\left(CN\log(M+2)\right).
}
\tag{12}
\]

This is a bound on the complete actual scalar current, not on a truncated source logarithm.

## Complete abelian quotient and extraction

Use the exact inverse

\[
c^{-1}=-\frac{\tau}{p}
\frac{\theta(p/\tau)\theta(\tau)}{Q^2\theta(p)}.
\tag{13}
\]

It contains a fixed number of Euler products. On (5), their source-positive parts cost at most \(\exp(CM)\), using
\(\log\prod_{n\ge1}(1-e^{-bn/M})^{-1}\le CM\).
Its zero-source inverse factor \((1-p)^{-1}\) costs \(O(M)\). Therefore

\[
\boxed{
\sup_{(5)}|R_N^{SU}|
\le\exp\!\left(CM+CN\log(M+2)\right).
}
\tag{14}
\]

All these coefficient contours lie in the common convergence chamber of the continued Laurent/source series: the zero-source inverse arguments have modulus less than one, and so do both source-positive inverse arguments by (6). There is no separate source-pole evaluation.

Extracting \(|a|\le P\), \(b\le D\) costs at most

\[
\exp\!\left(\frac{\beta P+\gamma D}{M}\right)\le e^{CM}.
\tag{15}
\]

The number of coefficients contributes only a power of \(M+2\). Normal extraction through order \(J\) costs at most
\((J+1)(NM/\eta)^J\). Applying these estimates to the whole product in (12) or (14) proves (4), with every derivative of the abelian quotient retained.

For a fixed normal polynomial \(\operatorname{pr}_{\le J}R_N^G\), (4) also bounds its coefficient Wiener norm on the old disk \(|h|\le c_0/N^2\), since that radius is less than one for large \(N\). This finite-projection consequence does not extend (12)--(14) to the entire germ on that larger disk.

## Original filter and scalar translation

The unchanged normalized first-mode variable on the full chain is

\[
x_N=-\frac{s^{1-N}(1-s^N)^2}{N^2(1+s)^2},
\qquad |x_N|\le\delta_{N,M}:=\frac{C}{N^2M^2}
\quad\text{on (5)}.
\tag{16}
\]

For the original integers \(K,J_0\), let \(L=K-J_0\ge1\). The exact central and diffuse polynomials satisfy

\[
|x_N^r C_K(1-x_N)|\le\delta_{N,M}^r A_{N,M},
\qquad
|x_N^r D_K(1-x_N)|\le\delta_{N,M}^r(1+A_{N,M}),
\]

\[
A_{N,M}=2^K(1+\delta_{N,M})^K\delta_{N,M}^L,
\qquad
\log A_{N,M}\le-2L\log(NM)+O(K+L).
\tag{17}
\]

For \(K=O(N^2)\), \(L\asymp N^2\), the diffuse multiplier is bounded and the central one is smaller. Apply the same joint Cauchy extraction to the full filtered expression. This proves (4) for these literal filtered currents and nonnegative normalized marks \(r=O(N^2)\). The adjoint mark \((x_N-N^{-2})^r\) obeys the corresponding bound with \(\delta_{N,M}\) replaced by \(N^{-2}+\delta_{N,M}\). No filter coefficientwise absolute value was taken before its chain evaluation.

A specified scalar translation can also be retained jointly. Suppose a multiplier is a monomial \(p^a q^b s^c\) times at most \(AN\) inverse factors \((1-q^{K_i})^{-1}\), with nonzero integral \(K_i\). Rewrite a negative \(K_i\) as
\(-q^{|K_i|}/(1-q^{|K_i|})\) and include that monomial shift. If the total absolute translation budget is \(B\), choose

\[
M=N+\sqrt{P+D+B+1}.
\tag{18}
\]

On the common contours, each inverse costs at most \(CM\), the \(p,q\) translations cost at most \(e^{CB/M}\), and the normal monomial costs at most \(e^{CB/(NM)}\). Thus the same bound holds, with (18), for every such specified scalar-weighted chain current. In particular a retained translation budget \(B=O(N^3)\) has subquadratic cost. This is a direct estimate on the complete product and does not truncate the bath to an unshifted window.

This last statement does not sum monomial-dependent Ward weights over the original filter. Those weights act differently on its charge sectors, so the exact small value (16) cannot be inserted after that operation without an additional identity. The present result removes the cubic-window estimate itself as an obstruction for these actual chain jets. General neutral forests, the signed Ward-filter assembly, and inherited external periods require their own argument.

## Backward winding chain

There is an actual additional family whose large source bandwidth can be treated without replacing its filter by the forward-chain value. Take

\[
Z_j=(q/\tau)^jX=z^jX,\qquad 0\le j<N.
\tag{19}
\]

These are successive ordinary backward second-color poles. A defining chamber is

\[
0<|\tau|<|p|<1,
\qquad |\tau|^{N/(N-1)}<|q|<|\tau|,
\tag{20}
\]

with generic phases and no nonadjacent resonance. Every specified ratio \((q/\tau)^j\), \(1\le j<N\), lies in the fundamental annulus between \(|q|\) and \(1\). After the full flag has been captured, only the common rotation circle remains. Its unit winding evaluates any rotation-invariant insertion exactly, as for the forward chain.

For the complete paired weight, \(w(qv)=w(v)=w(v^{-1})\). Hence every nonadjacent internal factor satisfies

\[
w((q/\tau)^d)=w(\tau^d),
\]

whereas the adjacent logarithmic residue is

\[
\operatorname{Res}_{v=q/\tau}w(v)\frac{dv}{v}
=-\operatorname{Res}_{v=\tau}w(v)\frac{dv}{v}.
\]

The negative sign is the logarithmic Jacobian of inversion; nome translation has Jacobian one. The complete scalar internal coefficient is therefore exactly

\[
\boxed{G_N^{\rm back}=(-1)^{N-1}G_N.}
\tag{21}
\]

This is an identity of actual meromorphic residue currents continued from (20). No remaining external period or source-wall substitution is used.

The normalized carrier in this family is

\[
x_N^{\rm back}(z)
=\frac1{N^2}\sum_{i,j=0}^{N-1}z^{i-j}.
\tag{22}
\]

It is independent of \(h\). For \(z=e^{-\gamma/M}e^{i\phi}\), compare it with

\[
x_0(\phi)=\frac1{N^2}\left|\sum_{j=0}^{N-1}e^{ij\phi}\right|^2
\in[0,1].
\]

Since \(|i-j|\le N-1\),

\[
|x_N^{\rm back}(z)-x_0(\phi)|
\le \frac1{N^2}\sum_{i,j}|e^{-\gamma(i-j)/M}-1|
\le C\frac NM e^{\gamma N/M}.
\tag{23}
\]

Choose now \(M=N^{3/2}+\sqrt{P+D+1}\), so the right side is \(\delta\le CN/M\). Because both original filters are complementary tails of the same binomial expansion, each obeys

\[
\begin{aligned}
|C_K(1-x_N^{\rm back})|,
\ |D_K(1-x_N^{\rm back})|
&\le (|x_N^{\rm back}|+|1-x_N^{\rm back}|)^K\\
&\le (1+2\delta)^K
\le e^{2K\delta}.
\end{aligned}
\tag{24}
\]

Also \(|(x_N^{\rm back})^r|\le e^{r\delta}\). Thus the unchanged finite filter and mark cost at most
\(\exp(C(K+r)N/M)\). The estimate follows from the whole polynomial evaluated on the actual chain, with its original threshold; it does not use the raw absolute norm of its coefficients.

Combining (21), (24), and the common-contour estimates (12)--(15), then taking normal coefficients on \(|h|\le\eta/(NM)\), proves

\[
\boxed{
\mathcal N_{P,D,J}\!\left(
hG_N^{\rm back}c^{-\epsilon_G}
(x_N^{\rm back})^r B_K(1-x_N^{\rm back})
\right)
\le \exp\!\left(C_A N^{3/2}+C_A N\log N\right),
}
\tag{25}
\]

where \(B_K=C_K\) or \(D_K\), \(\epsilon_U=0\), \(\epsilon_{SU}=1\),
\(P,D\le AN^3\), \(J\le AN\), and \(K,r\le AN^2\). The actual incidence and \(1/N!\) may then be included. The adjoint mark changes the elementary factor to \((1+\delta+N^{-2})^r\) and obeys the same bound.

The carrier in (25) has Laurent source bandwidth at most \((N-1)(K+r)=O(N^3)\), including negative powers. The coefficient norm in (3) selects its indicated output band; the common contour treats the entire Laurent carrier before extraction. Negative intermediate powers are not discarded. This directly addresses the long-winding carrier exhibited in the earlier [wall-first obstruction](macdonald-capture-bath-boundary-50.md#wall-first-obstruction), while retaining the full source coordinate.

Unlike the forward-chain carrier, (22) does not vanish at the normal wall. Its central polar part is generally nonzero. For even \(N=2m\), its scalar coefficient is

\[
[h^{-1}]G_N^{\rm back}=\frac{(-1)^m}{m}p^{N^2},
\tag{26}
\]

multiplied by the unchanged Laurent polynomial in (25), and by the complete wall abelian inverse in the special-unitary case. The estimate is a norm bound on that actual contribution, not a claim that it vanishes or determines the full physical current.
