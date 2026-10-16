# Finite squashed loop transport

Date: 2026-10-17. Adding a canceling fundamental/antifundamental pair to scalar hyperbolic duality gives an exact elementary-loop identity. Several pairs give an explicit subset formula, including its contact terms and inherited contours. The subset expression has a determinant form that is regular when auxiliary roots collide. It yields finite polynomial transport, a stable normal-ordering formula, and vanishing of every completed finite Laurent insertion above the duality rank bound.

These are statements about finite insertions on the specified completed continuation cycle. A further estimate of exterior continuation cycles is needed to turn the compact magnetic estimate below into the full actual compact light-core source bound. An infinite analytic source must not be completed coefficient by coefficient.

## Scalar identity and convention

Use the notation of [squashed-wall.md](squashed-wall.md):
\[
\omega_1=ib,\quad \omega_2=i/b,\quad
\omega=(\omega_1+\omega_2)/2,\quad
\Gamma_b(z)=\Gamma_h(z;\omega_1,\omega_2),
\]
\[
f=p+q,\quad \chi=p-q,\quad
M=K+f/2\in\mathbb Z,\quad H=M-n,\quad
K>|\chi|/2.
\tag{1}
\]
The original electric integral \(Z_e^L\) has rank \(n\), Gaussian \(e^{-\pi iK\sum x^2-\pi iL\sum x}\), fundamental masses \(\mu_a\), antifundamental masses \(\nu_c\), and vector factor \(\Delta_b\Delta_{1/b}\). Write
\[
S=S_++S_-,\quad D_m=S_+-S_-,
\quad S_+=\sum_a\mu_a,\quad S_-=\sum_c\nu_c,
\quad T_+=\sum_a\mu_a^2,\quad T_-=\sum_c\nu_c^2.
\]
For \(H\ge0\), scalar BCC duality is
\[
Z_e^L[1]=\mathcal B(L)\,\widetilde Z_H^L[1],
\qquad
\mathcal B(L)=\zeta_b^\Xi e^{\pi iA_\omega(L)/2}
\prod_{a,c}\Gamma_b(\mu_a+\nu_c),
\tag{2}
\]
where \(\zeta_b=e^{\pi i(b^2+b^{-2})/24}\),
\(\Xi=K^2-\chi^2/4+2\), and
\[
\begin{aligned}
A_\omega(L)={}&
-(K+\chi/2)T_+-(K-\chi/2)T_-
+\tfrac12S^2+(2n-f)\omega S\\
&+\left[n^2+H^2-fn+\tfrac14(f^2+\chi^2)\right]\omega^2
+\tfrac12L^2+L(D_m-\chi\omega).
\end{aligned}
\tag{3}
\]
The magnetic integrand, including its original \(1/H!\), is
\[
e^{\pi iK\sum y_j^2-\pi i(\chi\omega-L)\sum y_j}
\Delta_b(y)\Delta_{1/b}(y)
\prod_{j,a}\Gamma_b(\omega-\mu_a-y_j)
\prod_{j,c}\Gamma_b(\omega-\nu_c+y_j).
\]
The cycles in (2) are continued together with the parameters. This is the scalar identity derived from [Benini–Closset–Cremonesi, equation (5.18)](https://arxiv.org/pdf/1108.5373), not an assumed loop-duality statement.

## One elementary generator

Put
\[
z_i=e^{2\pi b x_i},\quad v_j=e^{2\pi b y_j},\quad
\alpha=e^{\pi ib^2},\quad q_0=\alpha^{-2},\quad
m_+=K+\chi/2=M-q,
\]
\[
E(t;x)=\prod_{i=1}^n(1-tz_i),\quad
Q(t;y)=\prod_{j=1}^H(1+tv_j),
\]
\[
P_\mu(t)=\prod_a(1-te^{-2\pi b\mu_a}),\quad
P_\nu(t)=\prod_c(1-te^{2\pi b\nu_c}),\quad
\kappa_b(L)=
e^{\pi i(H-K)}
\alpha^{H+\chi/2-1}e^{-\pi b(L+S)}.
\tag{4}
\]
Fractional powers of \(\alpha\) in this note mean the displayed exponential \(e^{\pi ib^2(\cdot)}\), with no new logarithm branch.

There is an exact meromorphic identity
\[
\boxed{
\begin{aligned}
Z_e^L[E(t)]
=\mathcal B(L)\bigg\{&
P_\mu(t)\,
\widetilde Z_H^{L,\mathcal C_1}
\!\left[Q(\alpha^{-1}t)^{-1}\right]\\
&+\kappa_b(L)t^{m_+}P_\nu(t)\,
\widetilde Z_H^{L,\mathcal C_0}
\!\left[Q(\alpha t)^{-1}\right]\bigg\}.
\end{aligned}
}
\tag{5}
\]
The contours \(\mathcal C_0,\mathcal C_1\) are the two contours inherited from the pinch described below. They need not be the same fixed magnetic ray. Replacing them by a common contour requires keeping their residue differences.

To prove (5), add one fundamental mass \(u+\omega_1\), one antifundamental mass \(2\omega-u+\varepsilon\), and take the enlarged FI parameter \(L+\omega_1\). At \(\varepsilon=0\),
\[
\Gamma_b(x+u+\omega_1)\Gamma_b(2\omega-u-x)
=2\sin\frac{\pi(x+u)}{\omega_2}
=i e^{-\pi b(x+u)}(1-tz),
\quad t=e^{2\pi bu}.
\tag{6}
\]
The enlarged electric integral is therefore \(i^nt^{-n/2}Z_e^L[E(t)]\). The magnetic rank is \(H+1\). With \(a=\omega-u\), its two new gamma factors and new diagonal meson are
\[
\Gamma_b(a-\omega_1-y)\Gamma_b(y-a-\varepsilon),
\qquad
\Gamma_b(2\omega+\omega_1+\varepsilon)
=\Gamma_b(-\omega_1-\varepsilon)^{-1}.
\]
At generic periods, the meson has a simple zero. The only pinches are at \(y=a\) and \(y=a-\omega_1\). Their meson-times-residue coefficients are both the ordinary canceling-pair coefficient, namely one in the BCC contour convention. One obtains this directly from the recurrence at the poles \(0,-\omega_1\). Two eigenvalues occupying both sites give zero because their separation is \(\omega_1\) and the opposite-period vector factor vanishes. The Weyl factor \(1/(H+1)!\) consequently reduces to \(1/H!\).

For a remaining variable, write \(v=y-a\). Its new pair times the cross vector factor reduces to
\[
-\frac1{2\sin[\pi(v+\omega_1)/\omega_2]}
\quad\text{at }y_{\rm fixed}=a,
\qquad
\frac1{2\sin(\pi v/\omega_2)}
\quad\text{at }y_{\rm fixed}=a-\omega_1.
\tag{7}
\]
The old mesons cancel the old gamma evaluations of the fixed variable. They leave \(\prod_c2\sin[\pi(u+\nu_c)/\omega_2]\) at the first site and \(\prod_a2\sin[\pi(u-\mu_a)/\omega_2]\) at the second. The shift \(L\mapsto L+\omega_1\) cancels the monomials of the remaining variables in (7). Substitution in (3), followed by \(2\omega\omega_1=\omega_1^2-1\), gives respectively the coefficients \(\kappa_b t^{m_+}P_\nu(t)\) and \(P_\mu(t)\). This proves (5), including its phase.

Let \(h_r(v)\) be complete symmetric polynomials, with \(h_0=1\), \(h_r=0\) for \(r<0\), and put \(U_a=e^{-2\pi b\mu_a}\), \(V_c=e^{2\pi b\nu_c}\). Finite coefficient extraction gives
\[
Z_e^L[e_r(z)]=\mathcal B(L)\,\widetilde Z_H^L[\Phi_r(v)],
\]
\[
\boxed{
\Phi_r=
\sum_{j=0}^{p}\alpha^{j-r}e_j(U)h_{r-j}(v)
+(-1)^{m_+}\kappa_b
\sum_{j=0}^{q}\alpha^{r-m_+-j}e_j(V)h_{r-m_+-j}(v).
}
\tag{8}
\]
For \(r>n\), the expectation on the right is zero. Formula (8) is a finite polynomial identity; it is not a claim that the assignment \(e_r\mapsto\Phi_r\) is multiplicative.

Here coefficient extraction does not require a convergent infinite magnetic generating series. In an absolute-convergence chamber, send \(u=u_0-Re^{i\theta}\) to infinity along a magnetic Gaussian-decay ray. Choose the fixed offset \(u_0\) so the two rational denominators are separated from zero on that ray. Finite geometric expansion through any prescribed degree has an integrable remainder bounded by \(C_d|t|^{d+1}(\sum_j|v_j|)^{d+1}\). The local inherited detours move to \(y=Re^{i\theta}+O(1)\) and contribute \(O(e^{-cR^2+CR})\), smaller than every fixed power of \(|t|\). Matching finite asymptotic coefficients with the electric polynomial proves (8). Meromorphic continuation then gives the general finite identity.

## Several generators

For \(r\) distinct generic source parameters \(t_a=e^{2\pi bu_a}\), add \(r\) pairs as above and use FI \(L+r\omega_1\). The magnetic rank first becomes \(H+r\), then exactly one variable per auxiliary family is pinched. Let \(S\subseteq[r]\) select the unshifted node \(y_a=\omega-u_a\); the complement selects \(y_a=\omega-u_a-\omega_1\). Write \(k=|S|\). The result is
\[
\boxed{
\begin{aligned}
Z_e^L\!\left[\prod_{a=1}^rE(t_a)\right]
={}&\mathcal B(L)\sum_{S\subseteq[r]}
\kappa_b^k q_0^{k(k-1)/2}
\prod_{a\in S}t_a^{m_+}P_\nu(t_a)
\prod_{a\notin S}P_\mu(t_a)\\
&\times
\prod_{\substack{a\in S\\c\notin S}}
\frac{t_a-q_0t_c}{t_a-t_c}\,
\widetilde Z_H^{L,\mathcal C_S}
\!\left[
\prod_{a\in S}Q(\alpha t_a)^{-1}
\prod_{a\notin S}Q(\alpha^{-1}t_a)^{-1}
\right].
\end{aligned}
}
\tag{9}
\]
Every \(\mathcal C_S\) remains an inherited cycle.

For completeness, the interaction between two auxiliary families can be calculated before any coefficient extraction. If their binary node labels are \(\epsilon_a,\epsilon_c\in\{0,1\}\), the auxiliary gamma factors, cross mesons, and fixed-node vector factor give
\[
\frac{\sin[\pi(u_c-u_a+(\epsilon_a-\epsilon_c)\omega_1)/\omega_2]}
{\sin[\pi(u_c-u_a)/\omega_2]}.
\tag{10}
\]
The contact and fixed-node FI terms contribute
\(e^{\pi i\omega_1^2(2-\epsilon_a-\epsilon_c)}\).
For opposite choices, their product yields the quotient in (9); for \(k\) selected nodes the remaining scalar is \(q_0^{k(k-1)/2}\). This also proves the coefficient of every compounded column, rather than only the one-generator case.

An additional set of generators in \(e^{2\pi x/b}\) uses the same formula with \(b\) replaced by \(b^{-1}\). The mixed-period auxiliary gamma interaction is a sign \((-1)^{\epsilon_a+\epsilon_c}\); its contact interaction is the same sign because \(\omega_1\omega_2=-1\). They cancel. Thus the two sets of subset coefficients multiply, with one inherited cycle for each pair of subsets. This supplies arbitrary finite products from both alphabets.

The apparent source-root poles at \(t_a=t_c\) in (9) cancel in the full sum. One may first work with distinct auxiliary parameters and then continue the whole identity. Sending all auxiliary roots out along suitable decay rays as above gives finite coefficient identities for every product of elementary symmetric polynomials. Since those products span the symmetric polynomial ring, no separate arbitrary-loop theorem is needed.

## Determinant form on a common region

On a magnetic region common to the inherited contours, define
\[
A(t)=\frac{\kappa_b t^{m_+}P_\nu(t)}{Q(\alpha t)},
\qquad
B(t)=\frac{P_\mu(t)}{Q(\alpha^{-1}t)}.
\]
The subset integrand in (9), without the original magnetic density, is exactly
\[
\boxed{
\frac{\det[t_i^{j-1}(B(t_i)+q_0^{r-j}A(t_i))]_{i,j=1}^r}
{\det[t_i^{j-1}]_{i,j=1}^r}.
}
\tag{11}
\]
This follows by expanding the numerator in its rows. The Vandermonde of the selected rows scaled by \(q_0^{-1}\) gives
\(q_0^{k(k-1)/2}\prod_{a\in S,c\notin S}(t_a-q_0t_c)/(t_a-t_c)\).

Put \(p(t)=\prod_i(t-t_i)\), and let \(C_p\) be multiplication by \(t\) on the polynomial quotient \(\mathbb C[t]/(p)\), in the basis \(1,t,\ldots,t^{r-1}\). If \(B\) is nonzero on the spectrum, (11) is
\[
\boxed{
\left(\prod_iB(t_i)\right)\det[I+c(C_p)D],
\qquad
c=A/B,\quad D=\operatorname{diag}(q_0^{r-1},\ldots,1).
}
\tag{12}
\]
The unconditional form is \(\det[B(C_p)+A(C_p)D]\). Both extend through root collisions by polynomial functional calculus. In particular, no reciprocal Vandermonde or separation between individual source roots enters a norm estimate.

## Stable positive and negative power

Reflecting \(x\mapsto-x\), \(y\mapsto-y\), \(L\mapsto-L\), and \(\mu\leftrightarrow\nu\) gives negative-power generators
\(E_-(s)=\prod_i(1-se^{-2\pi b x_i})\), with threshold
\(m_-=M-p\). Their leading flavor polynomial is
\(\prod_c(1-se^{-2\pi b\nu_c})\), and their leading magnetic denominator is
\(\prod_j(1+\alpha^{-1}s e^{-2\pi b y_j})\).

For one positive and one negative generator in this same alphabet, let \(x=ts\). The four auxiliary-node cross factors, including contact terms, are
\[
K_{11}(t,s)=\frac{1-q_0ts}{1-ts},\qquad
K_{10}=K_{01}=1,\qquad
K_{00}(t,s)=\frac{1-q_0^{-1}ts}{1-ts}.
\tag{13}
\]
Here label \(1\) means the leading node. For example, the leading frozen nodes are
\(y_+=\omega-u-\omega_1\), \(y_-=u'-\omega+\omega_1\).
The gamma and vector cross factor is
\(\alpha(1-q_0ts)/(1-ts)\), while its contact and fixed-node FI factor is \(\alpha^{-1}\).

Every factor in (13) is Taylor analytic at \(ts=0\). Same-sign interactions have homogeneous degree zero. Consequently, below total positive degree \(m_+\) and total negative degree \(m_-\), only the all-leading subset can contribute. Its complete mixed kernel is
\[
\prod_{a,c}\frac{1-q_0t_as_c}{1-t_as_c}
=\exp\!\left[
\sum_{k\ge1}\frac{1-q_0^k}{k}p_k(t)p_k(s)
\right].
\tag{14}
\]

This gives an exact finite normal-ordering rule. Introduce formal independent power-sum variables \(p_{+k},p_{-k}\), with respective weights \(k\), and set
\[
\mathcal V_{+k}
=\sum_a e^{-2\pi bk\mu_a}
-(-\alpha^{-1})^k\sum_j e^{2\pi bk y_j},
\]
\[
\mathcal V_{-k}
=\sum_c e^{-2\pi bk\nu_c}
-(-\alpha^{-1})^k\sum_j e^{-2\pi bk y_j},
\qquad
\mathcal N_b=
\exp\!\left[
\sum_{k\ge1}k(1-q_0^k)
\partial_{p_{+k}}\partial_{p_{-k}}
\right].
\tag{15}
\]
For a polynomial \(F\) of positive degree \(d_+<m_+\) and negative degree \(d_-<m_-\),
\[
\boxed{
Z_e^L[F(p_+(z),p_-(z))]
=\mathcal B(L)\,
\widetilde Z_H^L[
(\mathcal N_bF)(\mathcal V_+,\mathcal V_-)].
}
\tag{16}
\]
The exponential in (15) terminates on every such \(F\). In particular the contraction is \(k(1-e^{-2\pi ib^2k})\), and vanishes at equal periods. At generic periods it must be retained; merely substituting a virtual alphabet would give an incorrect Laurent insertion map.

The rule applies simultaneously to both alphabets. Put \(\gamma_1=b\), \(\gamma_2=b^{-1}\), and use the corresponding \(\alpha_j=e^{\pi i\gamma_j^2}\) and virtual variables in (15). Replace \(\mathcal N_b\) by
\[
\exp\!\left[
\sum_{j=1}^2\sum_{k\ge1}
k(1-e^{-2\pi i\gamma_j^2k})
\partial_{p_{j,+k}}\partial_{p_{j,-k}}
\right].
\]
The degree conditions are separate for each signed alphabet:
\(d_{j,+}<M-q\), \(d_{j,-}<M-p\).
There are no mixed-period contractions. For opposite signs and different period shifts, the auxiliary gamma/vector cross factor and contact factor are both \(-1\) when the two node labels agree, and both \(+1\) otherwise; their product is always one. Equivalently, this follows from
\(\Gamma_b(z+\omega_1+\omega_2)\Gamma_b(z)/
[\Gamma_b(z+\omega_1)\Gamma_b(z+\omega_2)]=-1\).
The resulting finite normal-order map is independent of \(L\), so it also commutes with finite FI projection on the prescribed Abel or continued contours.

For finite source variables \(u_k,v_k\), the same statement is equivalently the indicated finite-degree part of
\[
\exp\!\left[\sum_{k\ge1}k(1-q_0^k)u_kv_k\right]
\exp\!\left[
\sum_{k\ge1}(u_k\mathcal V_{+k}+v_k\mathcal V_{-k})
\right].
\tag{17}
\]
On a fixed magnetic annulus, with a spare radius to absorb the factor \(k\), its coefficientwise absolute majorant is
\(\exp[C F^2+C(f+H)F]\), where \(F\) is the corresponding weighted source norm. This is a finite-degree estimate, not an infinite completed-source assertion.

The omitted degrees are a substantive issue: a naive electric truncation error bounded by \(e^{CnF}\) times a degree-\(M\) decay can become \(e^{C\epsilon n^2-cM}\) after Gaussian source averaging. Thus (16) alone does not prove the analytic-source theorem. The nonleading subsets or another compact-contour estimate must control that tail.

## Determinant power and overfilled vanishing

Let
\[
D_b(x)=e^{2\pi b\sum_i x_i},\qquad
D_{1/b}(x)=e^{2\pi b^{-1}\sum_i x_i},\qquad
\Lambda=kb+l/b,\quad k,l\in\mathbb Z.
\]
The Laurent shifts are exact:
\[
Z_e^L[D_b^kD_{1/b}^lF]
=Z_e^{L+2i\Lambda}[F],
\qquad
\widetilde Z_H^{L+2i\Lambda}[G]
=\widetilde Z_H^L[D_b(y)^{-k}D_{1/b}(y)^{-l}G].
\]
The contact change computed from (3) is
\[
\boxed{
\frac{\mathcal B(L+2i\Lambda)}{\mathcal B(L)}
=e^{-\pi\Lambda(L+D_m-\chi\omega)-\pi i\Lambda^2}.
}
\tag{18}
\]
When using (9), its coefficients must also be evaluated at the shifted \(L\). Every separately symmetric Laurent polynomial becomes polynomial after multiplying by sufficiently positive determinant powers. Equations (9) and (18) thus specify arbitrary finite Laurent transport in both alphabets.

There is also an exact vanishing theorem:
\[
\boxed{
H<0\quad\Longrightarrow\quad
Z_e^L[F]=0
\quad\text{for every finite separately symmetric Laurent polynomial }
F(z,w).
}
\tag{19}
\]
This concerns the completed prescribed cycle, not the actual compact contour.

To prove it, represent a polynomial insertion by \(d\) characteristic generators and let \(D=\max(d,-H)\). Add \(d\) shifted pairs and \(D-d\) unshifted canceling pairs, with independent regulators \(\varepsilon_a\). The enlarged magnetic rank is \(R=H+D\), and \(0\le R<D\). Each diagonal meson has a simple zero \(\varepsilon_a g_a(\varepsilon_a)\), with \(g_a(0)\ne0\), at generic parameters.

The magnetic moment matrix has a local decomposition
\[
\mathsf M(\varepsilon)=\mathsf M_{\rm reg}(\varepsilon)
+\sum_{a=1}^D\varepsilon_a^{-1}
u_a(\varepsilon)v_a(\varepsilon)^T
\tag{20}
\]
with holomorphic factors. An unshifted pair has one pinch site. For a pair shifted by \(\omega_1\), its two residue matrices have proportional column vectors, since their opposite-period Weyl factors differ by the constant
\(e^{-2\pi i\rho_k^{(R)}}=(-1)^{R-1}\).
A shift by \(\omega_2\) instead gives proportional row vectors. Hence the whole singular update from one auxiliary family is rank one.

After extracting these local pinches, the remainder is jointly holomorphic in a small regulator polydisk. Added pairs preserve \(\chi\), so the strict chiral Gaussian coefficients \(K\pm\chi/2\) retain a common decay bound on the tails; the finite contour pieces avoid the remaining divisors. Andréief and rank-one determinant multilinearity therefore give
\[
\widetilde Z_R(\varepsilon)
=\sum_{\substack{S\subseteq[D]\\|S|\le R}}
\frac{F_S(\varepsilon)}{\prod_{a\in S}\varepsilon_a},
\qquad F_S\text{ holomorphic}.
\tag{21}
\]
Multiplication by all \(D\) meson zeros makes the result
\(O(\|\varepsilon\|_\infty^{D-R})=O(\|\varepsilon\|_\infty^{-H})\).
The limit vanishes independently of the regulator rates. Generic auxiliary masses keep cross mesons finite. Finite coefficient extraction proves polynomial vanishing; (18) proves Laurent vanishing. Meromorphic continuation covers coincident periods and masses.

## Finite polynomial norm on a compact magnetic region

The determinant (12) has a uniform bound through all source-root collisions. Give \(\mathbb C[t]/(p)\) the coefficient norm
\[
\left\|\sum_{j<r}u_jt^j\right\|_R
=\sum_{j<r}|u_j|R^j,
\qquad r_0=\max_i|t_i|\le R/2.
\]
For \(|z|=2R\), the exact resolvent formula is
\[
(z-C_p)^{-1}u(t)
=\frac{u(t)-u(z)p(t)/p(z)}{z-t}.
\]
The factors \(2^{r-1}\) from \(u(z)\) and \(2^{-r}\) from \(p(t)/p(z)\) cancel. Since division by \(z-t\) costs at most \(R^{-1}\), Cauchy's formula yields
\[
\boxed{
\|c(C_p)D\|_R
\le
6e^{\,2rr_0/R+(r-1)(\log|q_0|)_+}
\sup_{|z|=2R}|c(z)|.
}
\tag{22}
\]
This estimate uses no separation between roots and no inverse of an unspecified minor.

For a positive-frequency field \(f_+(z)=\sum_{j\ge1}f_jz^j\), let
\(F=\sum_{j\ge1}|f_j|e^{hj}\), and truncate \(e^{f_+}\) at degree \(d\):
\(g_d(z)=\sum_{j=0}^d[e^{f_+}]_jz^j\).
If \(F\le hd/8\), then
\[
\sup_{|z|\le e^{h/2}}
|g_d(z)e^{-f_+(z)}-1|
\le C e^{2F-hd/2}.
\tag{23}
\]
For sufficiently large \(hd\), Rouché's theorem shows that \(g_d\) has no zeros in this disk. Writing its actual degree as \(r\le d\) and \(g_d(z)=\prod_i(1-t_i z)\), all reciprocal roots satisfy \(r_0\le e^{-h/2}\).

Choose \(R=e^{-h/4}\). Suppose \(\Lambda_0\) bounds the moduli of the flavor exponentials and the magnetic alphabet, including the fixed \(\alpha^{\pm1}\) factors, on a common compact magnetic region, and \(2R\Lambda_0\le1/2\). From (22),
\[
\begin{aligned}
\log\|c(C_p)D\|_R
\le{}&
-\left(\frac h4-\log2\right)m_+
+C\delta_b r+Cr e^{-h/4}\\
&+\log|\kappa_b(L)|
+C(f+H)e^{-h/4}\Lambda_0,
\end{aligned}
\tag{24}
\]
where \(\delta_b=|\operatorname{Im}b^2|\). For \(r=O(M)\), \(m_+\ge c_0M\), and width dominating the displayed mass and FI terms, this is at most \(-cMh\). Thus
\(|\det(I+c(C_p)D)|\le(1+\|c(C_p)D\|)^r\)
has an exponentially small correction.

The principal factor is exactly
\[
\prod_iB(t_i)
=
\frac{\prod_a g_d(e^{-2\pi b\mu_a})}
{\prod_{j=1}^H g_d(-\alpha^{-1}e^{2\pi b y_j})}.
\tag{25}
\]
Its logarithmic modulus is bounded by
\((p+H)[F+Ce^{2F-hd/2}]\).
Hence the finite-degree determinant preserves the analytic field norm on the common compact magnetic region. It does not replace that norm by the sum of absolute source-root moduli. Negative frequencies and the second alphabet have analogous one-sided bounds; their mixed leading contraction is (14).

## Remaining contour step

Equations (11)–(25) group subset integrands on a common region where the artificial characteristic poles lie outside. The full inherited contours \(\mathcal C_S\) in (9) can still differ outside that region. Their exterior pieces, the actual electric completion error, and the finite source truncation error must be bounded together before claiming the required actual compact light-core MGF. The scalar duality alone does not identify those cycles, and the determinant calculation does not erase them.

An unrestricted completed analytic bound would be false. Already at pure rank and level one, take \(b^2=1+i\delta\), \(\delta>0\), and
\[
g_d(z)=(1-Tz/d)^d.
\]
For fixed \(T>0\) and fixed annulus width \(h\), its logarithm has norm
\(-d\log(1-Te^h/d)\le2Te^h\) when \(d\ge2Te^h\). Yet its normalized completed Gaussian value is
\[
\sum_{m=0}^d\binom dm(T/d)^m e^{\pi\delta m^2}
\ge (T/d)^d e^{\pi\delta d^2}.
\tag{26}
\]
The signs cancel because the pure moment is
\(e^{-\pi ib^2m^2}=(-1)^m e^{\pi\delta m^2}\).
Thus bounded annular logarithmic norm does not control arbitrary completed polynomial degrees. The degree restriction and the explicit compact/exterior accounting in the preceding sections are essential.
