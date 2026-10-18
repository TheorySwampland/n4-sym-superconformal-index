# Growing character tail at generic parameters

The complete Ward character trace has the scalar partition asymptotic uniformly for tails of size $b\leq d^\alpha$, for every fixed $\alpha<1/2$ and every fixed strict pair of tangential radii. The proof combines the positive scalar bath with a finite native Macdonald insertion bound. It retains the whole spectral sum and gives character-tail base $B=1$. This new derivation awaits independent review and depends on the raw power-sum multiplication estimate in [ward-macdonald-skew.md, equation (6)](ward-macdonald-skew.md#endpoint-restriction), through [ward-thermal-skew-insertion.md](ward-thermal-skew-insertion.md). Its scope does not include arbitrary tails of linear size.

## Statement

Let $\mathsf R_\xi(q,u)$ be the full modified Macdonald Ward ratio, and put

$$
X_\mu(\xi;q,u)
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu\mathsf R_\xi),
\qquad
\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu,
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
\tag{1}
$$

Write $f^\mu=\dim\mu$, let $p(d)$ be the partition number, and use the joint Taylor coefficient norm at $|\xi|=\rho$, $|q|=Q$, $|u|=U$. Fix $0<\rho,Q,U<1$ and $0\leq\alpha<1/2$. Then there are $c>0$ and $d_0$ such that, simultaneously for every $d\geq d_0$ and every valid partition

$$
\mu=(d-b,\tau),\qquad \tau\vdash b,\qquad b\leq d^\alpha,
$$

one has

$$
\boxed{
\bigl\|X_\mu-R_\infty\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu\bigr\|_{\rho,Q,U}
\leq f^\tau p(d)e^{-c\sqrt d}.
}
\tag{2}
$$

Consequently, after increasing a fixed prefactor to include the finitely many degrees below $d_0$,

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\leq A_\alpha(\rho,Q,U)\,p(d)f^\mu,
\qquad b\leq d^\alpha.
}
\tag{3}
$$

The tail base is one, independent of the tangential radii. The prefactor and onset may diverge when those radii tend to one. The same conclusion on either zero-parameter axis is proved separately in [ward-hall-growing-tail.md](ward-hall-growing-tail.md).

## Exact paired kernel

Use a thermal degree fugacity $h$, and put

$$
\mathcal Z(h)=(h;h)_\infty^{-1},\qquad
\Pi_h(A,B)=\operatorname{Exp}\!\left[\frac{AB}{1-h}\right].
$$

The paired trace is $\mathcal A_h=\operatorname{Tr}(h^D\Gamma_+(A)\mathsf R_\xi\Gamma_-(B))$, with translation on the left and Cauchy multiplication on the right. In the direct vertex convention, its two finite Haar source alphabets are $-A/(1-h)$ and $(1-q)(1-u)B/(1-h)$. Apply the simultaneous involution $p_m[A]\mapsto-p_m[A]$, $p_m[B]\mapsto-p_m[B]$ to the paired symbol. It preserves $AB$, $\Pi_h$, and every character test $s_\tau[hAB-1]$. Below, $\widehat{\mathcal A}_h$ denotes this transformed symbol, whose finite sources are

$$
\operatorname{Exp}\!\left[\frac{AZ}{1-h}\right]
\operatorname{Exp}\!\left[-\frac{(1-q)(1-u)BZ^{-1}}{1-h}\right].
\tag{4}
$$

The exact Gaussian Ward identity gives Haar activity

$$
v=\frac{q+u-qu-h}{1-h}
=\frac{u-h}{1-h}+\frac{q(1-u)}{1-h}.
\tag{5}
$$

All operations are plethystic. Combining the first summand with Haar measure gives the ordinary finite Macdonald pairing at parameters $(h,u)$; expanding the second by native Cauchy gives the positive bath described in [ward-scalar-pressure-gap.md](ward-scalar-pressure-gap.md). Define

$$
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},\qquad
D_{N,\lambda}
=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}.
\tag{6}
$$

For native Macdonald functions, the degree-$(r,r)$ source is exactly

$$
K_{N,r}(A,B)
=\sum_{\substack{\kappa\subseteq\lambda,\ |\lambda/\kappa|=r\\\ell(\lambda)\leq N}}
q^{|\kappa|}D_{N,\lambda}
Q_{\lambda/\kappa}\!\left[\frac A{1-u}\right]
P_{\lambda/\kappa}[-(1-q)B].
\tag{7}
$$

Write $K_N=\sum_{r\geq0}K_{N,r}$. The full paired kernel and its error are

$$
\boxed{
\widehat{\mathcal A}_h
=\Pi_h R_\infty\sum_{N\geq0}\xi^N W_NK_N,
\qquad
\widehat{\mathcal A}_h-R_\infty\mathcal Z\Pi_h
=\Pi_h\mathcal B_h,
\qquad
\mathcal B_h=R_\infty\sum_{N\geq1}\xi^NW_NK_N.
}
\tag{8}
$$

Indeed, at $N=0$ only $r=0$, $\kappa=\lambda=\varnothing$ occurs, and $W_0=\mathcal Z$. There is no additional $(q;q)_N$ denominator in (8). At zero source degree, (8) is exactly the scalar identity in the linked pressure note.

## Retained insertion estimate

For a paired homogeneous source, use its Schur coefficient norm weighted by $f^\beta f^\gamma$. The native insertion lemma proves, with $n=|\kappa|$ and $\delta=1-H$,

$$
W_NK_{N,r}
=\sum_{\ell(\kappa)\leq N}q^nW_ND_{N,\kappa}\,\mathcal J_{N,\kappa,r},
$$

$$
\|\mathcal J_{N,\kappa,r}\|_{\mathrm{dim}\otimes\mathrm{dim};Q,H,U}
\leq(8C_U^2)^r(r!)^4(n+r+1)^r\delta^{-3r}.
\tag{9}
$$

Here $C_U<\infty$ is the fixed raw power-sum multiplication constant at ordinary parameter radii $(1,U)$. The insertion has degree $r$, whereas $W_ND_{N,\kappa}$ retains the entire bath degree $n$. The latter product has nonnegative joint $(h,u)$ coefficients after telescoping. In particular, its coefficient norm equals its positive evaluation; it is never separated into absolute hook factors.

Choose once and for all $Q<Q_+<1$ and put $a=\log(Q_+/Q)>0$. For $r\geq1$,

$$
(n+r+1)^r(Q/Q_+)^n
\leq[r(2+a^{-1})]^r.
$$

With $L=8C_U^2(2+a^{-1})$, equation (9) therefore implies

$$
Q^n\|\mathcal J_{N,\kappa,r}\|
\leq Q_+^n L^r(r!)^4r^r\delta^{-3r}
\leq e^L Q_+^n(r!)^5r^r\delta^{-3r}.
\tag{10}
$$

The last inequality follows from $L^r/r!\leq e^L$. For $r=0$ the insertion is one, and the same bound holds with $0^0=1$. Thus the source-degree factor can be chosen universal, with all dependence on $Q,Q_+,U$ in a prefactor.

The scalar pressure lemma bounds precisely the retained positive bath:

$$
\begin{aligned}
\mathcal S(\rho,Q_+,U,H)
&=\sum_{N\geq1}\rho^N
\sum_{\ell(\kappa)\leq N}Q_+^{|\kappa|}
(W_ND_{N,\kappa})(H,U)\\
&\leq\rho G(\rho,Q_+,U)
\frac{(Q_+U;H)_\infty}{(Q_+;H)_\infty(U;H)_\infty},
\end{aligned}
\tag{11}
$$

where $G(\rho,Q_+,U)=\prod_{i,j\geq0}(1-\rho Q_+^iU^j)^{-1}<\infty$. For $H=e^{-\varepsilon}$ this gives

$$
\mathcal S\leq C_{\rho,Q_+,U}
\exp(A_+/\varepsilon),\qquad
A_+=\operatorname{Li}_2(Q_+)+\operatorname{Li}_2(U)-\operatorname{Li}_2(Q_+U)
<A_0=\frac{\pi^2}{6}.
\tag{12}
$$

The strict gap is
$A_0-A_+=\sum_{m\geq1}(1-Q_+^m)(1-U^m)/m^2>0$.
Also $\|R_\infty\|_{\rho,Q,U}=(-\rho;Q)_\infty(-\rho U;U)_\infty<\infty$. Summing (10) with the full bath weights in (11), and then retaining this complete prefactor, proves

$$
\boxed{
\|\mathcal B_{h,r}\|_{\mathrm{dim}\otimes\mathrm{dim};H,\rho,Q,U}
\leq C_* (r!)^5r^r\delta^{-3r}\exp(A_+/\varepsilon).
}
\tag{13}
$$

$C_*$ depends only on the fixed strict radii and $Q_+$. This is a bound on the completed marked trace after the bath and grand-rank sums.

For $\eta\vdash r$, the Hall pairing of $s_\beta[A]s_\gamma[B]$ with $s_\eta[AB]$ is its Kronecker multiplicity, bounded by $f^\eta f^\beta f^\gamma$. Hence (13) also bounds the contraction against $s_\eta[AB]$, with an additional factor $f^\eta$.

## Whole character source

The extended character source from [ward-schur-quotient-source.md](ward-schur-quotient-source.md) is

$$
f_{\tau,h}[V]=s_\tau[hV-1],\qquad
\mathcal X_\tau^{\mathrm{ext}}(h)
=\langle\widehat{\mathcal A}_h,f_{\tau,h}[AB]\rangle.
\tag{14}
$$

Its coefficient of $h^d$ equals $X_{(d-b,\tau)}$ whenever $d\geq b+\tau_1$, precisely the required valid-row condition. The simultaneous source involution used in (4) does not change (14).

Move $\Pi_h$ to the finite test symbol by the heat operator

$$
\mathcal D_h
=\sum_{m=1}^b\frac{m}{1-h^m}
\left(p_m\partial_{p_m}^2+\partial_{p_m}\right).
$$

The single-heat estimate proved in the quotient-source appendix is

$$
\sum_{r=0}^b\delta^{-r}
\bigl\|[e^{\mathcal D_h}f_{\tau,h}]_r\bigr\|_H^{\mathrm{dim}}
\leq\mathcal P_2(1/2)\,2^b f^\tau\delta^{-b},
\qquad
\mathcal P_2(x)=\prod_{m\geq2}(1-x^m)^{-1}.
\tag{15}
$$

Combining (8), (13), and (15), using $(r!)^5r^r\leq(b!)^5b^b$ and $\delta^{-2r}\leq\delta^{-2b}$, yields

$$
\boxed{
\left\|
\mathcal X_\tau^{\mathrm{ext}}
-R_\infty\mathcal Z(h)\langle\Pi_h,f_{\tau,h}[AB]\rangle
\right\|_{H,\rho,Q,U}
\leq C_*'f^\tau G_b\delta^{-3b}\exp(A_+/\varepsilon),
\quad
G_b=2^b(b!)^5b^b,
\quad G_0=1.
}
\tag{16}
$$

The comparison term is exactly the trace obtained by replacing $\mathsf R_\xi$ with $R_\infty I$. Its degree-$d$ coefficient is $R_\infty\operatorname{Tr}_{\Lambda_d}\mathsf K_{(d-b,\tau)}$. All cancellations inside the Bernstein source and the full Ward ratio remain present before this estimate.

## Coefficient extraction

Choose $\varepsilon=\sqrt{A_0/d}$ and $H=e^{-\varepsilon}$. For large $d$, $\delta\geq\varepsilon/2$, while $\log G_b=O(b\log(b+2))$ with a universal constant. The coefficient bound from (16), together with the Hardy–Ramanujan asymptotic for $p(d)$, gives

$$
\boxed{
\frac{
\|X_\mu-R_\infty\operatorname{Tr}\mathsf K_\mu\|_{\rho,Q,U}
}{f^\tau p(d)}
\leq C_*''d\,
\exp\!\left[
-\frac{A_0-A_+}{\sqrt{A_0}}\sqrt d
+C b\log(b+d+2)
\right].
}
\tag{17}
$$

For every fixed $\alpha<1/2$, the positive term is $o(\sqrt d)$ uniformly over $b\leq d^\alpha$ and all tail shapes $\tau$. This proves (2). More quantitatively, (17) permits a sufficiently small fixed multiple, depending on the radii, of $\sqrt d/\log(d+2)$.

Finally, $|\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu|\leq p(d)f^\mu$, and $f^\tau\leq f^\mu$ by extending standard tableaux after adding the first row. These inequalities and the finite norm of $R_\infty$ prove (3) in all large degrees. Holomorphy and finite coefficient norm in each fixed degree follow from the full Ward regularity theorem, so the finitely many remaining valid partitions are absorbed into $A_\alpha$.

The proof gives no uniform estimate when $b$ is a fixed positive fraction of $d$. At that scale, the source cost in (17) exceeds the pressure gap. The general linear-tail confinement problem remains open.
