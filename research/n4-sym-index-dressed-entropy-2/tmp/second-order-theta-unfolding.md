# Genus-two completion of the critical polygon

Date: 2026-10-28. Fifteenth analytic batch. Status: a new exact genus-two identity, a convergent nearby-flavour Bethe family, and an explicit second-order flavour correction, awaiting independent review. The completed first-order note is unchanged. No parameter scan or unchanged certificate was rerun; one new exact rational clearance calculation is recorded below.

The cyclic theta series from [the first-order construction](nearby-theta-unfolding.md) is an actual genus-two Riemann theta function. A single odd-theta scalar condition on its physical flavour shift makes the complete balanced Hirota expression vanish on the whole theta divisor. It therefore gives exact nearby Bethe solutions with all roots retained, not merely a formal solution modulo the square of the parameter.

The scalar condition has a nonzero derivative in the degeneration parameter at every regular matched critical point. It defines that parameter analytically as a function of physical flavour even when the original spectral zero is multiple. At a simple spectral zero its inverse gives the explicit order-two correction below, and the complete order-two residual is a scalar multiple of the same pencil residual $J$.

This closes the local analytic existence problem for the stated critical polygon. A uniform existence radius, the full normal density, all contacts, and the original transported current are separate questions. The full-index or four-charge pressure is not evaluated here.

## Exact genus-two theta function

Use the fixed original torus, standard subgroup, and nontrivial character of the first-order note. In its quotient coordinate,

\[
\eta=u_0\sigma-v_0,
\qquad \kappa=2\pi i u_0,
\qquad \beta=\alpha/\omega,
\qquad
q_j(z)=e^{j\kappa z}\theta_1(z+j\eta;\sigma).
\tag{1}
\]

The original Gaussian factor is restored when these are viewed as degree-$N$ sections on $E_\tau$. It cancels from every balanced ratio below.

For the raw parameter $\rho$, define the complete series

\[
\boxed{
Q(a,\rho;z)=\sum_{j\in\mathbb Z}
a^j\rho^{j(j-1)/2}q_j(z).}
\tag{2}
\]

Choose local logarithms $a=e^{2\pi iW}$ and $\rho=e^{2\pi i\tau_2}$, and put

\[
\Omega=\begin{pmatrix}\sigma&\eta\\\eta&\tau_2\end{pmatrix},
\qquad
Z=\begin{pmatrix}z\\W-\tau_2/2+u_0z\end{pmatrix},
\qquad
V=\begin{pmatrix}\beta\\u_0\beta\end{pmatrix}.
\tag{3}
\]

For sufficiently small $|\rho|$, $\operatorname{Im}\Omega$ is positive definite. Direct expansion in the second theta summation index gives

\[
\boxed{
Q(a,\rho;z)=c\,
\theta\begin{bmatrix}1/2&0\\1/2&0\end{bmatrix}(Z\mid\Omega),}
\tag{4}
\]

where $c\ne0$ is the fixed convention factor relating the characteristic notation to $\theta_1$. In particular, the physical shifts $z\mapsto z\pm\beta$ are exactly $Z\mapsto Z\pm V$. No independent direction or character carry is omitted from $V$.

The original-period condition can be checked directly in this representation. If $\ell=s+t\sigma$ is an original period in the quotient coordinate, character triviality on the original lattice gives

\[
u_0s+v_0t\in\mathbb Z.
\]

Thus

\[
(\ell,u_0\ell)
=(s,u_0s+v_0t)+\Omega(t,0),
\tag{5}
\]

which is an actual genus-two period. Its automorphy agrees with the common original line-bundle multiplier of all $q_j$. Every root of the original degree-$N$ section remains present.

The cyclic normalization of the first-order note gives the exact, all-orders relation

\[
Q(a_{\rm raw},\rho;z)=\mathcal Q(a,t;z),
\qquad
a_{\rm raw}=M_d^{-1/d}a,
\qquad \boxed{\rho=e^{\kappa\eta}t.}
\tag{6}
\]

The exact projective return is still $a\mapsto t^da$, and the parameter curve is $\mathbb C^*/t^{d\mathbb Z}$. At $t=0$ its node charts and their complete sections are those of the first-order construction.

## Smooth genus-two geometry

For all sufficiently small nonzero $\rho$, the principally polarized surface in (3) is indecomposable. This follows directly from its ten even theta constants. Six have nonzero leading terms equal to elliptic even theta constants at zero. The remaining four have, up to nonzero constants, leading terms

\[
\rho^{1/8}\vartheta_s(\eta/2;\sigma),
\tag{7}
\]

where $\vartheta_s$ runs over the four elliptic half-period theta functions. None vanishes: a zero of $\vartheta_s$ is a half-period, and $\vartheta_s(\eta/2)=0$ would imply $\eta\in\mathbb Z+\sigma\mathbb Z$. This is excluded by the nontrivial character.

The standard genus-two facts used here are that an indecomposable principally polarized abelian surface is the Jacobian of a smooth genus-two curve, its theta divisor is that curve up to translation, and the six odd theta characteristics correspond to the six Weierstrass points. The even-theta-null criterion and these geometric statements are given in [Le Fourn, Propositions 7.4–7.5 and 7.9](https://msp.org/ant/2019/13-1/ant-v13-n1-p04-s.pdf). The balanced identity needed below is proved explicitly from this geometry.

Let $\Theta$ be the odd theta divisor appearing in (4). Embed its genus-two curve $C$ by a Weierstrass base point, so $\Theta=C$ and the hyperelliptic involution $\iota$ acts by $Z\mapsto-Z$. Write $i(P)$ for this embedding.

Suppose that for one Weierstrass point $W$,

\[
\boxed{V=i(P)-i(W).}
\tag{8}
\]

Equivalently, one of the six odd theta functions vanishes at $V$. On $C$, the restrictions of the translated theta factors have degree two. Abel's theorem, or the injectivity of $\operatorname{Sym}^2C\to\operatorname{Jac}(C)$ away from the canonical fiber, gives their full divisors:

\[
\begin{aligned}
\operatorname{div}_C\theta(Z+V)&=[W]+[\iota P],\\
\operatorname{div}_C\theta(Z-V)&=[W]+[P],\\
\operatorname{div}_C\theta(Z+2V)&=2[\iota P],\\
\operatorname{div}_C\theta(Z-2V)&=2[P].
\end{aligned}
\tag{9}
\]

For example, $\theta(i(R)+V)=0$ says that $i(R)+i(P)=i(S)+i(W)$ for some $S$. The two possibilities are $R=W$ and the canonical pair $R=\iota P$. Since $2i(W)=0$, the double-shift divisor is $2[\iota P]$. The generic argument extends across coincident points with divisor multiplicities retained.

The balanced ratio

\[
\frac{\theta(Z+2V)\theta(Z-V)^2}
{\theta(Z-2V)\theta(Z+V)^2}
\tag{10}
\]

has trivial automorphy and zero divisor on $C$, hence is constant. Choose any other Weierstrass point where its factors are regular. Translation by that point makes the theta function odd, up to an exponential linear factor. The balanced shift sums cancel this factor, and oddness evaluates (10) to $-1$. Therefore

\[
\boxed{
\theta(Z+2V)\theta(Z-V)^2
+\theta(Z-2V)\theta(Z+V)^2=0
\quad\text{on }\Theta.}
\tag{11}
\]

Equation (11) is a complete theta-divisor identity, with all zeros and contacts in (9). Through (4), it is exactly the original cleared Bethe equation at every root of $Q$.

## Four scalar conditions at the degeneration

For an elliptic half-period characteristic $s=(a_s,b_s)$, choose the standard Jacobi normalization

\[
\vartheta_s(z)=c_s\theta\begin{bmatrix}a_s\\b_s\end{bmatrix}(z\mid\sigma),
\qquad
\epsilon_s=(-1)^{4a_sb_s},
\]
\[
b_s^*=\begin{cases}0,&\epsilon_s=-1,\\1/2,&\epsilon_s=1.\end{cases}
\tag{12}
\]

Here $c_s\ne0$ is the fixed convention factor, and $\vartheta_1,\vartheta_2,\vartheta_3,\vartheta_4$ are the usual $\theta_1,\theta_2,\theta_3,\theta_4$ with argument period one. The constant is retained in the scalar definition so that all Fourier coefficients use these same normalizations.

The genus-two characteristic

\[
\mathfrak s=
\begin{bmatrix}a_s&1/2\\b_s&b_s^*\end{bmatrix}
\tag{13}
\]

is odd. The four choices in (13) are the odd theta functions whose degeneration can vanish at a regular physical flavour. The other two odd functions have leading term proportional to $\theta_1(\beta)$, which is nonzero at such a flavour.

Normalize the scalar theta function by removing its nonzero fractional-power factor:

\[
\boxed{
\Phi_s(\beta,\rho)
=c_s\rho^{-1/8}\theta[\mathfrak s](V\mid\Omega)
=\sum_{n\ge0}\rho^{n(n+1)/2}f_{s,n}(\beta).}
\tag{14}
\]

Here

\[
h=e^{\kappa\beta/2+\pi i b_s^*},
\]
\[
\boxed{
f_{s,n}(\beta)=
h^{2n+1}\vartheta_s(\beta+(n+1/2)\eta)
+h^{-(2n+1)}\vartheta_s(\beta-(n+1/2)\eta).}
\tag{15}
\]

In particular,

\[
\Phi_s=f_0+\rho f_1+\rho^3f_2+\cdots.
\tag{16}
\]

There is no coefficient of $\rho^2$. The series (14), rather than the individual logarithms used to identify (4), makes $\Phi_s$ single-valued and holomorphic in $\rho$ near zero.

The exact scalar condition for (11) is

\[
\boxed{\Phi_s(\beta,\rho)=0.}
\tag{17}
\]

It is independent of the parameter $a$ of the complete root family.

## Exact four-factor spectral identity

The actual eigenvalue has an exact factorization that removes any additional low-order flavour hypothesis. Put $r=e^{\kappa\beta}$ and, temporarily, regard $r$ as an independent nonzero variable. In the complete normalization of the pencil theorem,

\[
\begin{aligned}
\lambda(r;\beta,\eta)={}&2E_1(2\beta)-4E_1(\beta)
-r^2\Phi(2\beta,\eta)-r^{-2}\Phi(2\beta,-\eta)\\
&+2r\Phi(\beta,\eta)+2r^{-1}\Phi(\beta,-\eta),
\end{aligned}
\tag{18}
\]

where $\Phi(v,\eta)=\theta_1'(0)\theta_1(v+\eta)/(\theta_1(v)\theta_1(\eta))$. Define

\[
L_s=\vartheta_s(\beta-\eta/2)
-\epsilon_s r\vartheta_s(\beta+\eta/2),
\quad
\epsilon_1=-1,\quad\epsilon_2=\epsilon_3=\epsilon_4=1.
\tag{19}
\]

Then

\[
\boxed{
\lambda(r;\beta,\eta)
=\frac{2\pi}{r^2\theta_1(2\beta)\theta_1(\eta)}
\prod_{s=1}^4L_s.}
\tag{20}
\]

The proof uses the complete degree-six identity. For the half-period $e_s$ associated with $\vartheta_s$, write

\[
\theta_1(z+e_s)=c_e e^{\ell_ez}\vartheta_s(z),
\qquad p=-\beta-\eta/2+e_s.
\tag{21}
\]

Set $A=\vartheta_s(\beta-\eta/2)$ and $B=\vartheta_s(\beta+\eta/2)$. Direct substitution gives

\[
w_\beta(p)=c_e^2e^{-\ell_e\beta}\vartheta_s(\eta/2)L_s,
\]
\[
w_{2\beta}(p)=c_e^2\epsilon_sL_s
\{A+\epsilon_s rB\}.
\tag{22}
\]

At a finite nonzero root of $L_s$, reflection gives the complete degree-two zero divisor $[p]+[p+\beta]$ for $w_\beta$. The point $p$ is fixed by the reflection of $w_{2\beta}$. Its degree-two multiplier at each half-period representative is $+1$, so its zero there is even, hence double, and gives the complete divisor $2[p]$. The two degree-six products in the Hirota defect consequently have the same zero divisor. Their ratio is one at $z=0$ by the exact endpoint values. Thus the defect vanishes identically and $r$ is a root of $r^2\lambda$.

For generic regular $\beta,\eta$, this gives the four roots of that quartic. Its leading coefficient from (18) is

\[
-\frac{\theta_1'(0)\theta_1(2\beta+\eta)}
{\theta_1(2\beta)\theta_1(\eta)}.
\tag{23}
\]

The leading coefficient of $\prod L_s$ is $-\prod_s\vartheta_s(\beta+\eta/2)$. The standard duplication identity is $\prod_s\vartheta_s(z)=\theta_1'(0)\theta_1(2z)/(2\pi)$ in argument-period-one normalization; see [DLMF 20.7.10](https://dlmf.nist.gov/20.7.E10). Comparing (23) proves (20), including its sign. Meromorphic continuation covers coefficient degeneracies and the physical specialization $r=e^{\kappa\beta}$.

At a regular physical spectral zero, exactly one $L_s$ vanishes. Two vanishing factors would give two equal divisors $[p_s]+[p_s+\beta]$ for the same nonzero degree-two section $w_\beta$. Their different half-period labels then force $\beta$ to be a half-period, contradicting $\theta_1(2\beta)\ne0$. Finite nonzero $r$ and $\eta$ nonperiod also exclude simultaneous $A=B=0$.

Since $h^2=-\epsilon_s r$, the scalar leading term is $f_0=h^{-1}L_s$. Equation (20) therefore gives the exact local multiplicity match

\[
\boxed{\lambda(\beta)=U_s(\beta)f_0(\beta),}
\tag{24}
\]
\[
\boxed{
U_s(\beta)=\frac{2\pi h\prod_{j\ne s}L_j}
{r^2\theta_1(2\beta)\theta_1(\eta)},
\qquad U_s(\beta_c)\ne0.}
\tag{25}
\]

This is full equality of vanishing orders. A simple spectral zero gives $f_0'(\beta_c)\ne0$, while a multiple spectral zero is retained with its actual multiplicity. Every regular critical point matches one scalar condition (17); no assumption on the flavour order beyond ordinary regularity is needed.

## Nonzero deformation coefficient

At $f_0=0$, one has $h^2=-A/B$, with $A,B\ne0$. Therefore

\[
\boxed{
h^3B^3f_1=
\vartheta_s(\beta-3\eta/2)\vartheta_s(\beta+\eta/2)^3
-\vartheta_s(\beta-\eta/2)^3\vartheta_s(\beta+3\eta/2).}
\tag{26}
\]

For $\vartheta_s=\theta_1$, the right-hand side is exactly

\[
-\theta_1(2\beta)\theta_1(\eta)^3.
\tag{27}
\]

One direct proof is the degree-four divisor argument in the variable $\beta$. The difference in (26) is odd and has the same multipliers as $\theta_1(2\beta)$, so its four half-period zeros exhaust its divisor. At $\beta=\eta/2$, its value is $-\theta_1(\eta)^4$, fixing the coefficient in (27).

Half-period translation gives the exact versions for the standard four Jacobi functions:

\[
\boxed{
A_s(\beta,\eta)=\varsigma_s\,
\theta_1(2\beta)\theta_1(\eta)^3,
\qquad
(\varsigma_1,\varsigma_2,\varsigma_3,\varsigma_4)=(-1,1,-1,1).}
\tag{28}
\]

The linear exponential factors from the translation cancel against the quasiperiod of $\theta_1(2\beta)$. Equations (26)–(28) include the phases of the $j=\pm3/2$ terms in (14).

Since $2\beta_c$ and $\eta$ are not periods,

\[
\boxed{\partial_\rho\Phi_s(\beta_c,0)=f_1(\beta_c)\ne0.}
\tag{29}
\]

The holomorphic implicit-function theorem now gives one analytic function

\[
\boxed{\rho=\rho_s(\beta),\qquad
\rho_s(\beta_c)=0,\qquad
\Phi_s(\beta,\rho_s(\beta))=0.}
\tag{30}
\]

For every sufficiently nearby noncritical flavour, $\rho_s(\beta)\ne0$, and (2), (6), and (11) give a genuine elliptic parameter family of exact physical Bethe solutions. Its central fiber is the translated critical polygon. A multiple spectral zero changes the ramification of $\rho_s(\beta)$; it does not obstruct this analytic nearby-flavour construction.

There is also a new nonvanishing conclusion for the first-order scalar. On every regular root chart, the full row residual vanishes when $\Phi_s=0$, so holomorphic division by this submersion gives

\[
A_i-1=\Phi_s\mathcal K_i.
\]

At $\rho=0$, the exact pencil identity and (24) give $\mathcal K_i=U_sJ_i$. Thus

\[
\boxed{\Gamma_{\rm raw}=U_s(\beta_c)f_1(\beta_c)\ne0.}
\tag{31}
\]

This proves nonvanishing without assuming a simple spectral zero. When $d\ge5$, the primitive inverse pair is the only zero pair, and the actual hard elimination is available, the normalization of the first-order note gives

\[
\boxed{\gamma=-\Gamma_{\rm raw}/C_\eta^2\ne0.}
\tag{32}
\]

This assertion retains the pair-only and hard-block hypotheses for interpreting $\gamma$. Equations (29)–(31) do not eliminate other zero characters or their equations.

## Complete second-order correction

The scalar series has no $\rho^2$ term. At a simple matched zero, write the inverse flavour path as

\[
\beta(\rho)=\beta_c+\beta_1\rho+\beta_2\rho^2+O(\rho^3).
\]

All functions and derivatives below are evaluated at $\beta_c$. Equation (16) gives the explicit coefficients

\[
\boxed{
\beta_1=-\frac{f_1}{f_0'},
\qquad
\beta_2=-\frac{\tfrac12f_0''\beta_1^2+f_1'\beta_1}{f_0'}.}
\tag{33}
\]

Here the physical flavour is $\alpha=\omega\beta$. In the cyclic parameter, replace $\rho$ by $e^{\kappa\eta}t$. Equation (31) checks the first-order normalization exactly:

\[
\dot\lambda(\beta_c)\beta_1=-\Gamma_{\rm raw},
\qquad
\lambda(\alpha(t))=-\Gamma_{\rm cyc}t+O(t^2).
\tag{34}
\]

Dots in (34) denote $\beta$ derivatives.

For the complete theta series, with every root moved by that series, retain only the linear flavour correction $\beta_c+\beta_1\rho$. At any regular central root, the entire order-two physical residual is

\[
\boxed{
A_i\bigl(Q(a,\rho);\beta_c+\beta_1\rho\bigr)-1
=-\dot\lambda(\beta_c)\beta_2J(z_i(a))\rho^2
+O(\rho^3).}
\tag{35}
\]

This follows by comparing with the exact path (30). It contains the full root motion and every row term. The correction $\beta_2\rho^2$ cancels (35) simultaneously for all roots and all parameter values. There is no additional global order-two obstruction in this theta family.

For a multiple spectral zero, the inverse series $\beta(\rho)$ need not be holomorphic. The direct physical-flavour parameterization remains analytic and has the explicit expansion

\[
\rho_s(\beta)=-\frac{f_0(\beta)}{f_1(\beta)}
+O\bigl(f_0(\beta)^3\bigr).
\tag{36}
\]

Writing $s=\beta-\beta_c$, this yields

\[
\boxed{
\rho_s(\beta_c+s)=
-\frac{f_0'}{f_1}s
+\left(\frac{f_0'f_1'}{f_1^2}-\frac{f_0''}{2f_1}\right)s^2
+O(s^3).}
\tag{37}
\]

Equations (36)–(37) include the case $f_0'=0$. The exact scalar equation (17), rather than a truncated expansion, proves all-orders closure.

## Actual cyclic-six critical set

The inherited sixteen flavour points over the eight roots of $F_8$ are regular, so the exact factorization (20) applies to every one of them. Their inherited simple spectral zeros give the inverse series (33). The new general nonzero scalar proof recovers the already known nonvanishing of their mixed cubic without rerunning that certificate.

A supplementary rational calculation was completed before the four-factor identity removed the need for a low-order flavour hypothesis. It is retained as a new exact consistency result: the quotient flavour at every inherited point has order greater than four. The calculation is recorded in [the saved clearance certificate](second-order-flavour-clearance.py) and is not used to justify the general existence theorem.

On the inherited curve, write

\[
Y^2=P(X)=4(X^3+AX+B),
\qquad A=-4/3,\quad B=11/27,
\]
\[
H=\{O,\pm t,\pm2t,3t\},\qquad
X_t=-2/3,\quad X_{2t}=4/3,\quad X_{3t}=1/3.
\tag{38}
\]

Set

\[
\psi_3=3X^4+6AX^2+12BX-A^2,
\]
\[
R=X^6+5AX^4+20BX^3-5A^2X^2-4ABX-8B^2-A^3.
\]

The exact multiplication formulas are $X(k\alpha)=N_k/D_k$, where

\[
D_3=\psi_3^2,\qquad N_3=XD_3-2PR,
\]
\[
D_4=4PR^2,\qquad
N_4=XD_4-\psi_3(2P^2R-\psi_3^3).
\tag{39}
\]

For $k=3,4$, the certificate obtains the eight monic gcds

\[
\boxed{
\gcd(F_8,D_k)=1,\qquad
\gcd(F_8,N_k-hD_k)=1
\quad(h=-2/3,4/3,1/3).}
\tag{40}
\]

Thus neither $3\alpha$ nor $4\alpha$ lies in $H$ at any of the inherited critical points. Their quotient flavour order exceeds four. This auxiliary calculation does not strengthen the ordinary regularity scope of (20) and (30).

## Physical-flavour interface and remaining current

The inherited selected standard determinant is already controlled. This note does not reopen that estimate or posit a quadratic failure at the final selected phase. The exact product (20) is a new direct interface: a small actual eigenvalue controls a product of four explicit scalar leading terms, with every factor and its normalization retained. It avoids replacing that local question by a divisor estimate whose degree grows with rank.

A quantitative scalar implicit-function or Rouché estimate may use (20), (26), and the complete Fourier series (14) to continue a suitably small factor at a specified physical flavour. This note establishes the local analytic theorem and exact identities; it does not give a rank-uniform continuation radius. Neither proximity to a critical point nor smallness of an unnormalized factor alone is treated as a completed continuation estimate here.

All sections in the exact family have the original Abel class. The original SU constraint can therefore be imposed locally by the same common-center adjustment. The identity (11) is an equality of holomorphic sections on the full theta divisor; its restriction to the finite-flat original root divisor retains repeated roots and contact jets of the cleared root equation. It does not evaluate a residue at those singular fibers.

On every regular member of the exact Bethe family, the original gamma automorphy now gives the exact source descent

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\prod_iA_i^{k_i}
=\mathcal Z(u).
\tag{41}
\]

Every period carry is used in (41). The source can still have poles at contact members of the parameter curve. Its full normal residue density can have additional zeros, poles, or excess components. No estimate for any of them follows from the theta identity.

The full original level, side, physical-base, deleted-corner, proper-face, and transport currents remain necessary. Exact nearby solutions do not identify their incidence, prove confinement of a generic nonzero-target packet, or bound its signed pressure. The new conclusion is the exact local nearby-flavour Bethe family, its nonzero smoothing scalar, and the complete second-order cancellation (35), with all these current obligations retained.
