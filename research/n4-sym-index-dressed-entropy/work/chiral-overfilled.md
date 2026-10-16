# Overfilled chiral completion

Date: 2026-10-17. A mixed chiral \(U(n)\) completion vanishes exactly when its rank exceeds the degree of its shift polynomial. The zero persists after the full periodic plus semilinear modular insertion. The proof uses a polynomial annihilator followed by a Ward-identity induction; it does not introduce a negative-rank magnetic integral or assume a nonzero denominator. The actual electric cycle and its strict tail margin are specified below. These new derivations await independent review.

## Statement

Let \(p\) fundamental and \(q\) antifundamental flavors have masses \(\mu_a,\nu_b\), and put

\[
f=p+q,\qquad M=K+\frac f2\in\mathbb Z,\qquad
M>\max(p,q),\qquad n>M.
\tag{1}
\]

Write \(z_i=e^{2\pi x_i}\) and

\[
W_{\eta,L}(x)=
e^{-\pi iK\sum_i x_i^2-\pi iL\sum_i x_i}
D_n(x)^2
\prod_{i,a}\Gamma_h(x_i+\mu_a;i,i)
\prod_{i,b}\Gamma_h(\nu_b-x_i;i,i),
\qquad
D_n(x)=\prod_{i<j}2\sinh\pi(x_i-x_j).
\tag{2}
\]

The oriented flavor notation is
\(\sigma_e=+1,m_e=\mu_e\) for a fundamental and
\(\sigma_e=-1,m_e=\nu_e\) for an antifundamental, with
\(\eta_e=\sigma_e m_e\).

Let \(F\) be symmetric, periodic under each \(x_i\mapsto x_i+i\), and holomorphic on a spare bounded real strip containing the completed product cycle. It can include a periodic exponential, external vector polynomials, and other analytic periodic insertions. Let

\[
R_b(x,\eta)=\sum_i x_i\,b(z_i;p_\bullet,\eta),
\qquad p_j=\sum_i z_i^j,\quad p_0=n,
\tag{3}
\]

where \(b\) is a common holomorphic Laurent kernel. The physical one-body and pair Fourier source is of this form. Assume its normally convergent Fourier approximants share a strict integrable tail margin for \(e^{tR_b}\), on a complex neighborhood of \(0\le t\le1\). Then

\[
\boxed{
\frac1{n!}\int_{\Gamma^n}W_{\eta,L}(x)\,
e^{R_b(x,\eta)}F(x,\eta)\,d^nx=0.
}
\tag{4}
\]

The statement is pointwise in the FI parameter \(L\) throughout the connected convergence domain. It survives independent mass continuation along the specified pole-safe cycle, including coincident masses. No estimate of a magnetic virtual alphabet is required.

For the mixed heavy/light application,

\[
M=N-3h_{\rm far},\qquad f=3h_{\rm wall},\qquad
K=M-\frac f2,\qquad n=N-h_{\rm tot}-r.
\tag{5}
\]

Thus the completed contribution is zero whenever
\(h_{\rm tot}+r<3h_{\rm far}\), subject to the cycle and source conditions. This is a statement about the completion. It does not set the original compact integral to zero or remove its exterior terms.

## Periodic annihilator

First take an open initial mass domain
\[
0<\operatorname{Im}\mu_a,\operatorname{Im}\nu_b<1,
\qquad
\operatorname{Re}\mu_a,\operatorname{Re}\nu_b>0,
\tag{6}
\]
with real parts strictly inside a fixed contour width \(A\). Use a contour running from the upper vertical tail at \(\operatorname{Re}x=-A\), through the real segment \([-A,A]\), to the lower vertical tail at \(\operatorname{Re}x=A\). For \(L\) in an initial convergence neighborhood, the Gaussian and the chiral factors have strict decay on both tails. All Laurent polynomials are bounded on this contour.

Remove \(D_n^2\) from (2) and denote the one-body weight by \(w(x)\). Define

\[
\alpha_a=e^{-2\pi\mu_a},\quad
\gamma_b=e^{2\pi\nu_b},\quad
P_+(z)=\prod_a(z-\alpha_a),\quad
P_-(z)=\prod_b(z-\gamma_b),
\]
\[
C=(-1)^{M-p}e^{\pi(L+\sum_a\mu_a+\sum_b\nu_b)}.
\tag{7}
\]

The exact gamma recurrence gives

\[
\frac{w(x+i)}{w(x)}
=Cz^{M-p}\frac{P_+(z)}{P_-(z)}.
\tag{8}
\]

In shifting the contour upward by \(i\), the only gamma poles in the intervening strip are the first antifundamental poles \(x=\nu_b\). The factor \(P_-(e^{2\pi x})\) cancels them, including their full multiplicity when masses coincide. Fundamental poles lie below the strip; higher antifundamental poles lie above it. The end contributions vanish by the strict tail margin. Therefore the one-body functional
\(\ell(g)=\int_\Gamma w(x)g(e^{2\pi x})\,dx\) obeys

\[
\boxed{\ell(Qg)=0,\qquad
Q(z)=Cz^{M-p}P_+(z)-P_-(z).}
\tag{9}
\]

Here \(g\) can be any holomorphic periodic test on the spare strip, with the other variables held fixed. Equation (1) implies
\(\deg Q=M\) and \(Q(0)\ne0\). This proof neither locates the roots of \(Q\) nor requires them to be simple or contained in a chosen test annulus.

Let \(\Delta(z)=\prod_{i<j}(z_i-z_j)\). Reduce this polynomial modulo \(Q(z_i)\) separately in each variable. Since the same reduction is used in every variable, the remainder is alternating and has degree less than \(M\) in every variable. An alternating polynomial in \(n>M\) variables with those degree bounds vanishes: its antisymmetrized monomials would require \(n\) distinct integers from \(\{0,\ldots,M-1\}\). Hence

\[
\Delta(z)=\sum_{i=1}^nQ(z_i)R_i(z)
\tag{10}
\]

for polynomials \(R_i\). Since
\[
D_n(x)^2=\Delta(z)^2\prod_i z_i^{-(n-1)},
\]
multiply (10) by
\(\Delta(z)F(z)\prod_i z_i^{-(n-1)}\).
Applying (9) in coordinate \(i\), followed by Fubini on the absolutely convergent product cycle, gives

\[
\boxed{
\mathcal I_{\eta,L}[F]
:=
\frac1{n!}\int_{\Gamma^n}W_{\eta,L}F=0
\quad\text{for every holomorphic periodic }F.
}
\tag{11}
\]

This includes periodic insertions in every minor of rank greater than \(M\), at fixed \(K,p,q,L\). The vanishing is an identity of holomorphic mass and FI functions, so every mass derivative of (11) also vanishes. Holomorphic continuation extends it from (6) along any specified pole-safe deformation with the same tail property.

## Untraced Ward identity

Set

\[
C_0=-2\pi iK,\qquad
H_e(z)=-\pi i\sigma_e\frac{z+a_e}{z-a_e},
\qquad a_e=e^{-2\pi\eta_e},\qquad
\delta_e=\eta_e-\sigma_e i.
\]
\[
\boxed{
\mathcal A d
=C_0d+\sum_eH_e(z)\bigl[d(z)-d(a_e)\bigr].
}
\tag{12}
\]

Each apparent flavor pole is removable. In particular, coincident \(a_e\) introduce no mass-difference denominators. The triangular Laurent calculation in [wall-mass-system.md](wall-mass-system.md) applies with \(N\) replaced by \(M\): after division by \(-2\pi i\), the diagonal entries are \(K\) on constants, \(M-q\) on positive powers, and \(M-p\) on negative powers.

For completeness, let
\[
A_{\rm fl}=\max_e\max(|a_e|,|a_e|^{-1}),\qquad
\rho=A_{\rm fl}/R<1,\qquad
\lambda_0=\min(K,M-p,M-q).
\]
On the Wiener norm \(\|d\|_R=\sum_j|d_j|R^{|j|}\), the off-diagonal norm is at most \(f\rho/(1-\rho)\). Thus
\[
\frac{f\rho}{(1-\rho)\lambda_0}\le\frac12
\quad\Longrightarrow\quad
\|\mathcal A^{-1}\|_R\le\frac1{\pi\lambda_0}.
\tag{13}
\]
The inverse is holomorphic in independent masses on any product neighborhood satisfying this strict bound. For the small flavor fraction in (5), fixed multiplicative annular margins suffice.

The zero theorem needs less than this norm estimate. On a finite Laurent polynomial, \(\mathcal A^{-1}\) is itself a finite Laurent polynomial: the positive and negative degree filtrations are invariant triangular finite-dimensional spaces, and all three diagonal entries are nonzero by (1). This finite inverse exists without the annular inequality (13), and its coefficients are holomorphic functions of the nonzero flavor letters. The proof first uses only this finite inverse, then passes to the source's Fourier limit using its actual contour majorant. No infinite-dimensional inverse bound is an additional hypothesis of (4).

Solve \(\mathcal A d_b=b\) and put
\[
v_i=d_b(z_i;p_\bullet,\eta),\qquad u_e=-d_b(a_e;p_\bullet,\eta).
\tag{14}
\]
There is no trace subtraction. The exact logarithmic gamma derivative gives
\[
\partial_{x_i}\log W
=\left(C_0+\sum_eH_e(z_i)\right)x_i
+\sum_e\delta_eH_e(z_i)+V_i-\pi iL,
\qquad V_i=\partial_{x_i}\log D_n^2,
\]
\[
\partial_{\eta_e}\log W
=\sum_iH_e(z_i)(x_i+\delta_e).
\tag{15}
\]
Consequently the coefficient of \(x_i\) in
\(v\cdot\nabla_x\log W+\sum_eu_e\partial_{\eta_e}\log W\)
is exactly \(b(z_i)\). Define
\[
\mathcal P_b
=\sum_e\delta_e\sum_iH_e(z_i)
       \bigl[d_b(z_i)-d_b(a_e)\bigr]
+\sum_i d_b(z_i)V_i
-\pi iL\sum_i d_b(z_i),
\]
\[
S_b=\operatorname{div}_xv+\sum_e\partial_{\eta_e}u_e+\mathcal P_b,
\qquad
\mathcal D_b=v\cdot\nabla_x+\sum_eu_e\partial_{\eta_e}.
\tag{16}
\]

Both the flavor-pole terms and the Vandermonde collision terms are holomorphic. For the latter, pair the terms as
\((d_b(z_i)-d_b(z_j))(z_i+z_j)/(z_i-z_j)\).
All coefficients are periodic; their dependence on the independent power sums is holomorphic. The FI term in (16) is retained.

Holomorphic integration by parts on the completed product cycle gives

\[
\boxed{
\mathcal I_{\eta,L}[R_bG]
=\sum_e\partial_{\eta_e}\mathcal I_{\eta,L}[u_eG]
-\mathcal I_{\eta,L}[\mathcal D_bG+S_bG].
}
\tag{17}
\]

The identity holds also when \(G\) is polynomial in the nonperiodic \(x_i\), with analytic periodic coefficients. Such polynomial growth does not spoil strict exponential tail decay. Parameter derivatives can be taken with the local contour fixed; contour variations within the pole-safe homology class add no boundary contribution.

## Induction on semilinear degree

For any second common kernel \(c\), the chain rule gives

\[
\mathcal D_b R_c
=\sum_i d_b(z_i)c(z_i)+R_{\mathscr D_b c},
\tag{18}
\]
where, writing \(\mathcal E_n[g]=ng_0+\sum_{j\ne0}g_jp_j\),
\[
\mathscr D_b c
=2\pi z d_b(z)\partial_zc
+\sum_{j\ne0}\mathcal V_j(b)\partial_{p_j}c
+\sum_eu_e\partial_{\eta_e}c,
\qquad
\mathcal V_j(b)=2\pi j\,\mathcal E_n[z^jd_b].
\tag{19}
\]

The first term on the right of (18) is periodic. The second is again a covariant semilinear factor. For finite Laurent kernels, all expressions in this construction remain finite Laurent expressions with holomorphic mass coefficients; no convergence issue arises at a fixed induction order.

Let \(\mathscr P_k\) be the linear span of expressions
\[
F\prod_{j=1}^{k'}R_{b_j},\qquad 0\le k'\le k,
\tag{20}
\]
with periodic holomorphic \(F\) and finite Laurent kernels \(b_j\) holomorphic in the power sums and masses. Equation (11) is \(\mathcal I[\mathscr P_0]=0\).

Assume \(\mathcal I[\mathscr P_{k-1}]=0\) as a holomorphic mass identity. Apply (17) to \(R_{b_1}G\), where
\(G=F\prod_{j=2}^kR_{b_j}\).
The integrals inside the mass derivatives belong to \(\mathscr P_{k-1}\). So do \(S_{b_1}G\) and every term in \(\mathcal D_{b_1}G\), by (18). Each term therefore vanishes. Induction proves

\[
\boxed{
\mathcal I_{\eta,L}\!\left[
F\prod_{j=1}^kR_{b_j}\right]=0
\qquad(k\ge0).
}
\tag{21}
\]

In particular all Taylor coefficients at \(t=0\) of
\(\mathcal I[e^{tR_b}F]\) vanish. The strict tail margin makes this integral holomorphic in \(t\) on a connected neighborhood of \([0,1]\). Its Taylor series vanishes near zero, and the identity theorem proves (4) for finite Fourier sources. For a normally convergent source, use Fourier truncations with the common strict majorant and pass to the limit. Periodic analytic \(F\), including its full exponential, is kept throughout this argument.

This proof requires no global characteristic flow and no bounded functional norm on a magnetic alphabet. On the actual \(O(n)\) electric moment ball, scalar Ward coefficients may be of order \(n^2\epsilon\); their size is irrelevant to the exact induction. Smallness is needed only for the source's analytic domain and strict tail margin, not to divide by a small completed integral.

## Physical completed cycle

The mixed physical cycle used in [wall-mixed-boundary.md](wall-mixed-boundary.md) provides the needed continuation explicitly. Let
\[
m_e=-a_e^{\rm phys}
+i\left(\frac23+\frac{a_e^{\rm phys}}{\sqrt3}\right),
\qquad
|a_e^{\rm phys}|\le a_{\max}
\le(1-\delta)A_{\rm cut}.
\tag{22}
\]
Here the real displacement \(a_e^{\rm phys}\) is distinct from the flavor letter \(a_e\) in (12). Each physical outlier supplies three equal masses with the appropriate sign \(\sigma_e\); independent small complex perturbations are allowed first.

Use the central segment
\[
X=x-\frac{ix}{\sqrt3},\qquad |x|\le A_{\rm cut},
\tag{23}
\]
and the two tails
\[
X=\pm\left[A_{\rm cut}
-i\left(\frac{A_{\rm cut}}{\sqrt3}+t\right)\right],
\qquad t\ge0.
\tag{24}
\]

Every fundamental pole lies on
\(\operatorname{Im}X+\operatorname{Re}X/\sqrt3=-(j+2/3)\);
every antifundamental pole lies on the corresponding positive line.
Their real parts have modulus at most \(a_{\max}\).
The central segment is on the zero line, while the tails are horizontally outside every pole family. Thus a fixed small complex mass neighborhood remains pole-safe. Start with small negative \(a_e^{\rm phys}\), where (6) holds, and continue each displacement to its target along the real interval while keeping (23)–(24) fixed. At the starting masses the real-middle contour used in the annihilator proof deforms to this one without crossing a pole.

For
\[
L=e^{i\pi/6}\ell,\qquad
|\ell|\le q_0 M A_{\rm cut},
\tag{25}
\]
the FI modulus is one at the endpoints of (23), and its possible growth on a tail is at most
\(\exp[\pi|\ell|\cos(\pi/6)t]\).
The Gaussian supplies
\[
\exp\left[
-\frac{2\pi K A_{\rm cut}^2}{\sqrt3}
-2\pi K A_{\rm cut}t\right].
\tag{26}
\]
The gamma recurrence on this fixed pole-safe contour gives the sufficient bound
\(\exp[Cf(1+A_{\rm cut}^2)+Cf(A_{\rm cut}+1)t]\).
The Vandermonde is bounded in tail height because all real parts remain in the fixed strip.

Choose \(f/M\) and \(q_0\) sufficiently small. If the source has
\(\sup_i|b(z_i;p_\bullet,\eta)|\le C N\epsilon\)
on the actual electric alphabet and
\(N\epsilon\ll M A_{\rm cut}\),
then (26) leaves a strict negative tail slope for a complex neighborhood of \(0\le t\le1\). This remains true for the Fourier approximants. The moment bound used here is only
\[
|p_j|\le n\exp(2\pi A_{\rm cut}|j|),
\tag{27}
\]
with fixed enlarged radii for Fourier approximation. Estimate (13) is available on suitable spare annuli, but is unnecessary for the zero argument.

For the exact modular source the required spare pair radius is
\(\exp[4\pi A_{\rm cut}+O(1)]\).
Whenever the physical cutoff leaves this radius inside the central modular Fourier domain, the coefficient estimates of [wall-continuation.md](wall-continuation.md) give
\(\epsilon\le C\beta^{-P}e^{-c/\beta}\), while
\(A_{\rm cut}=O(\beta^{-1})\).
The same spare annular margins contain the flavor letters because \(a_{\max}<(1-\delta)A_{\rm cut}\). These are exactly the source-domain and tail conditions required in the mixed compact analysis; no stronger root-annulus hypothesis is added by the overfilled case.

Consequently (4) applies throughout the low-FI window (25). Purely imaginary FI shifts of minors leave the tail slope unchanged: their additional exponential depends only on the bounded real part of \(X\). Further FI or mass values are covered only by analytic continuation of the specified convergent completion. An affine trace conclusion additionally requires its own valid FI projection; a compact comparison still requires its exterior hierarchy.
