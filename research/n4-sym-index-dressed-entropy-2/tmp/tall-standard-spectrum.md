# Arithmetic isolation of every standard Bethe grid

Date: 2026-10-28. Eleventh analytic batch. Status: exact nonvanishing of every standard Jacobian at the rational supporting phase with the prime regulator, awaiting independent review. The full exploration entry and eleventh coordination were read. This note gives no quantitative inverse-Jacobian bound and no complete standard-sector pressure bound.

For every rank and every standard label, the complete character eigenvalues are nonzero at the arithmetic physical point below. The proof identifies each eigenvalue as a nonzero holomorphic modular form with algebraic cusp expansions. A zero of such a form has algebraic modular invariant. At the physical point the nome is algebraic, so Nesterenko's theorem makes its modular invariant transcendental. The argument includes the vertical modes whose constant cusp term vanishes.

## Physical point

Let $N\ge2$, choose a prime $Q>5$ with $Q\nmid N$, and put

\[
L=\log4,\qquad
\delta=\frac{2L}{2Q-1},\qquad
P_0=L+\delta/2=Q\delta,
\]
\[
\tau_*=-\frac5{24}+\frac{iP_0}{2\pi},\qquad
p_*=e^{2\pi i\tau_*}
=e^{-2\pi i5/24}4^{-2Q/(2Q-1)}.
\tag{1}
\]

The nome $p_*$ is a nonzero algebraic number of modulus less than one. Retain the rational supporting phase and the complete balance,

\[
x=e^{-\delta}e^{2\pi i/18},\qquad
u=v=\frac14e^{2\pi i19/72},\qquad
p=q=p_*,\qquad xuv=p^2.
\tag{2}
\]

Thus all fugacities are in the original strict chamber. Set $a=p/u$, so $x=a^2$. The additive parameter at this point is

\[
\alpha_*=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\]

For the modular argument, vary $\tau\in\mathbb H$ and define the torsion section

\[
\boxed{\alpha(\tau)=\frac{15-68Q}{144Q}+\frac{\tau}{2Q}.}
\tag{3}
\]

It satisfies $\alpha(\tau_*)=\alpha_*$. Since

\[
\gcd(15-68Q,144Q)=1,
\]

its order on $E_\tau$ is exactly $144Q$, and the order of $2\alpha$ is exactly $72Q$, for every $\tau\in\mathbb H$. Here the gcd uses that $Q$ is prime and greater than five: the numerator is odd, is not divisible by three, and is congruent to $15$ modulo $Q$.

The modular deformation is an auxiliary analytic family used to prove nonvanishing at (1). It is not a replacement for the original physical regulator path.

## Complete character spectrum

For every Hong–Liu label $N=mn$, $0\le r<n$, retain

\[
H_{m,n,r}(\tau)=\left\{
\frac jm+\frac{k}{n}\left(\tau+\frac rm\right):
0\le j<m,\quad0\le k<n\right\},
\]
\[
\chi_{b,c}(j,k)=\exp\left[2\pi i\left(
\frac{bj}{m}+\left(\frac cn+\frac{br}{mn}\right)k\right)\right],
\quad0\le b<m,\quad0\le c<n.
\tag{4}
\]

These are the actual group characters, including the carry by $r$ when the vertical coordinate wraps. Let $\ell(z;\tau)=\theta_0'(z;\tau)/\theta_0(z;\tau)$. The complete physical multiplier and its logarithmic derivative are

\[
R(z)=\frac{\theta_p(a^2z)\theta_p(z/a)^2}
{\theta_p(z/a^2)\theta_p(az)^2},
\]
\[
\mathcal K(h,\alpha;\tau)=\frac1{2\pi i}
\left[\ell(h+2\alpha)+2\ell(h-\alpha)
-\ell(h-2\alpha)-2\ell(h+\alpha)\right].
\tag{5}
\]

At $z=e^{2\pi ih}$, (5) is exactly $z\partial_z\log R(z)$. The raw Laplacian eigenvalue is

\[
\boxed{\Lambda_\chi(\tau)=
\sum_{h\in H_{m,n,r}(\tau)}
\mathcal K(h,\alpha(\tau);\tau)
[1-\chi(h)^{-1}].}
\tag{6}
\]

The exact Jacobian convention is

\[
H_N=(-1)^{N-1}N\prod_{\chi\ne1}\Lambda_\chi.
\tag{7}
\]

Equations (4)–(7) are the complete finite-group convolution spectrum from [the mixed-grid calculation](supporting-mixed-grid.md) and [the raw-Jacobian normalization](supporting-wide-grid.md). Every character and every theta factor is retained.

No theta argument in (5) vanishes on the period lattice. Indeed $h\pm\alpha=0$ or $h\pm2\alpha=0$ on $E_\tau$ would put a point of order $144Q$ or $72Q$ into the order-$N$ subgroup $H$, contradicting $Q\nmid N$. Thus every $\Lambda_\chi$ is holomorphic on $\mathbb H$.

## Modularity and cusp regularity

Put

\[
\mathfrak L=\operatorname{lcm}(144Q,N).
\tag{8}
\]

Each $h$ and $\alpha$ has rational coefficients of denominator dividing $\mathfrak L$ in the basis $(1,\tau)$. Use the odd theta logarithmic derivative

\[
\phi(z;\tau)=\ell(z;\tau)-\pi i
=\frac{\theta_1'(z;\tau)}{\theta_1(z;\tau)}.
\]

It obeys

\[
\phi(z+a+b\tau;\tau)=\phi(z;\tau)-2\pi i b,
\qquad a,b\in\mathbb Z,
\]
\[
\phi\left(\frac{z}{c\tau+d};\frac{a\tau+b}{c\tau+d}\right)
=(c\tau+d)\phi(z;\tau)+2\pi i c z.
\tag{9}
\]

In (5), the shifts $s$ and coefficients $c_s$ are

\[
(s,c_s)=(2,1),\ (-1,2),\ (-2,-1),\ (1,-2),
\qquad \sum_s c_s=\sum_s sc_s=0.
\tag{10}
\]

Replacing $\ell$ by $\phi$ therefore leaves (5) unchanged. The two identities in (10) cancel both the modular anomaly in (9) and every common period shift of $h$ or $\alpha$.

More explicitly, if $t(\tau)=u+v\tau$ and $\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$, then

\[
(c\tau+d)t(\gamma\tau)
=(ud+vb)+(uc+va)\tau=:t^\gamma(\tau).
\tag{11}
\]

For $\gamma\in\Gamma(\mathfrak L)$, $t^\gamma-t$ is a period for every torsion section in question. Applying (9)–(11) to (6) proves

\[
\boxed{\Lambda_\chi(\gamma\tau)
=(c\tau+d)\Lambda_\chi(\tau),
\qquad\gamma\in\Gamma(\mathfrak L).}
\tag{12}
\]

There is no residual multiplier character or additive anomaly.

For arbitrary $\gamma\in\mathrm{SL}_2(\mathbb Z)$, the same computation expresses $\Lambda_\chi|_1\gamma$ as the same finite sum with the transformed torsion sections $h^\gamma,\alpha^\gamma$. Their orders and noncollision property are preserved. Reduce each nonzero rational torsion argument to $u+v\tau$ with $0\le v<1$. If $0<v<1$, the theta product gives a bounded constant plus a convergent power series in rational powers of $e^{2\pi i\tau}$ as $\operatorname{Im}\tau\to\infty$. If $v=0$, then $u\notin\mathbb Z$, and its constant term is a rational expression in $e^{2\pi iu}$. The period shifts contribute only integer multiples of $2\pi i$. After the normalization in (5), every coefficient is algebraic, in a cyclotomic field.

Thus every slash transform is bounded at infinity and has an algebraic Fourier expansion. In particular,

\[
\boxed{\Lambda_\chi\in M_1(\Gamma(\mathfrak L))
\quad\text{with algebraic expansions at every cusp}.}
\tag{13}
\]

## No eigenvalue is identically zero

Keep $N,Q,m,n,r$ fixed in this section and let $p=e^{2\pi i\tau}\to0$ along the modular family (3). Then

\[
a=\omega p^{1/(2Q)},\qquad
\omega=e^{2\pi i(15-68Q)/(144Q)}.
\]

The exact crossed-strip aliases in [the mixed-grid calculation](supporting-mixed-grid.md), equation (14), apply to this family. Their strip chambers depend only on the fixed radial ratio $1/(2Q)$.

Write

\[
B=\left\lfloor\frac n{2Q}\right\rfloor,\qquad
A=\left\lfloor\frac nQ\right\rfloor,\qquad
\sigma=4B-2A+1\in\{1,-1\}.
\tag{14}
\]

Use the following parameters, retaining the additive powers of $p$:

\[
\begin{array}{c|c|c|c|c}
&D&E&j_*&k_*\\ \hline
A=2B&a/p^{B/n}&p^{(2B+1)/n}/a^2&-B&2B+1\\
A=2B+1&p^{(B+1)/n}/a&a^2/p^{(2B+1)/n}&B+1&-(2B+1)
\end{array}
\tag{15}
\]

They satisfy $D^2E=p^{1/n}$ and $2j_*+k_*=1$. Since $Q\nmid n$, every exponent of $p$ in $D,E$ is strictly positive. Thus $D,E\to0$ at this cusp.

For $\zeta_c=e^{-2\pi ic/n}$, the complete harmonic factor is

\[
F_{\ell,c}=\sigma
\frac{(1-D^\ell\zeta_c^{j_*})^2
(1-E^\ell\zeta_c^{k_*})}
{1-p^{\ell/n}\zeta_c}.
\tag{16}
\]

Every positive harmonic tends to $\sigma$. The exact aliases consequently give, for every character with $b\ne0$,

\[
\Lambda_{b,c}=m\sigma+o(1).
\tag{17}
\]

For $b=0$, $c\ne0$, the constant term is

\[
\Lambda_{0,c}=m e_c+o(1),\qquad
e_c=\sigma\frac{(1-\zeta_c^{j_*})^2
(1-\zeta_c^{k_*})}{1-\zeta_c}.
\tag{18}
\]

If $e_c\ne0$, this already proves nonidentity. The remaining characters belong to the disjoint sets

\[
\mathcal Z_D=\{1\le c<n:\zeta_c^{j_*}=1\},\qquad
\mathcal Z_E=\{1\le c<n:\zeta_c^{k_*}=1\}.
\tag{19}
\]

Disjointness follows from $2j_*+k_*=1$. For these modes, the exact vertical alias is

\[
\frac{\Lambda_{0,c}}m=e_c+
\sum_{h\ge1}\bigl[
F_{hm,c-hr}+F_{hm,-c-hr}-2F_{hm,-hr}\bigr].
\tag{20}
\]

Expanding its first harmonic and retaining all higher harmonics gives

\[
\begin{aligned}
\Lambda_{0,c}
&=2\sigma m\bigl(1-\cos(2\pi c k_*/n)\bigr)
E^m\zeta_{-r}^{k_*}[1+o(1)],
&&c\in\mathcal Z_D,\\
\Lambda_{0,c}
&=4\sigma m\bigl(1-\cos(2\pi c j_*/n)\bigr)
D^m\zeta_{-r}^{j_*}[1+o(1)],
&&c\in\mathcal Z_E.
\end{aligned}
\tag{21}
\]

For completeness, in the first set the relevant function in (20) is $(1-U)^2(1-Vz)/(1-U^2Vz)$, where $U=D^{hm}\zeta_{-hr}^{j_*}$, $V=E^{hm}\zeta_{-hr}^{k_*}$ and $z=\zeta_c^{k_*}$. Its symmetric difference at $z,z^{-1},1$ is $2V(1-\cos\arg z)[1+O(U)+O(V)]$. Every term contains $V$, so the higher harmonics are smaller than the first. In the second set, the function is $(1-Uz)^2(1-V)/(1-U^2Vz^2)$ and its symmetric difference starts with $4U(1-\cos\arg z)$. This proves (21) for fixed parameters without importing any large-$m$ uniformity assertion.

Every leading coefficient in (21) is nonzero by the disjointness in (19). Equations (17), (18), and (21) therefore prove

\[
\boxed{\Lambda_\chi\not\equiv0\quad\text{for every }\chi\ne1,}
\tag{22}
\]

including $m=1$, growing $n$, and every twist $r$. When $n<Q$, all vertical nontrivial characters can be soft; (21) includes this case.

## Algebraic nome excludes a zero

The needed modular-form observation has a direct proof. Suppose $f\not\equiv0$ is a holomorphic modular form of positive integral weight $k$ on a finite-index congruence subgroup $\Gamma$, with algebraic Fourier expansions at every cusp. Form the finite norm

\[
F=\prod_{\gamma\in\Gamma\backslash\mathrm{SL}_2(\mathbb Z)}
(f|_k\gamma).
\tag{23}
\]

It is a nonzero full-level holomorphic modular form of weight $w=k[\mathrm{SL}_2(\mathbb Z):\Gamma]$, with algebraic Fourier coefficients. Right multiplication permutes the cosets, so no multiplier occurs in (23). If $f(\tau_0)=0$, then $F(\tau_0)=0$.

Let $\Delta_{\rm mod}$ be the weight-twelve modular discriminant. It has no zero on $\mathbb H$. The full-level modular function

\[
\frac{F^{12}}{\Delta_{\rm mod}^{w}}
\]

is holomorphic on $\mathbb H$ and has at most a pole at the cusp. Hence it is a nonzero polynomial $P(j)$ in the classical modular invariant. Its coefficients are algebraic: cancel the finite principal part using $j=p^{-1}+744+\cdots$, whose coefficients are integers, and then use the constant term. Consequently

\[
\boxed{f(\tau_0)=0\ \Longrightarrow\ j(\tau_0)\in\overline{\mathbb Q}.}
\tag{24}
\]

[Nesterenko, Theorem 1 and Corollary 2](https://doi.org/10.1070/SM1996v187n09ABEH000158) give

\[
\operatorname{trdeg}_{\mathbb Q}
\mathbb Q(p,E_2(\tau),E_4(\tau),E_6(\tau))\ge3,
\qquad p=e^{2\pi i\tau},\quad0<|p|<1.
\tag{25}
\]

If $p$ is algebraic, then $E_2,E_4,E_6$ are algebraically independent. In particular,

\[
j(\tau)=\frac{1728E_4(\tau)^3}
{E_4(\tau)^3-E_6(\tau)^2}
\]

cannot be algebraic. Apply (24)–(25) to the nonzero forms (13), (22) at the algebraic nome (1). This proves the finite-rank theorem

\[
\boxed{\Lambda_\chi(\tau_*)\ne0
\quad\text{for every }mn=N,\ 0\le r<n,\ \chi\ne1.}
\tag{26}
\]

Thus every standard grid is regular and isolated at this physical point, and its full Jacobian (7) is nonzero. The same torsion-order separation excludes all scalar and equal-flavor gamma zeros and poles on a nonzero grid difference, so the full finite-rank numerator is also finite and nonzero.

## Uniform upper bound and its limitation

The arithmetic strip separation also gives a simple bound in the opposite direction from the one needed for inverse control. For an argument $h+s\alpha$ in (5), $s\in\{\pm1,\pm2\}$, its vertical coordinate is

\[
\frac kn+\frac{s}{2Q}.
\]

Its distance modulo one from an integer is at least $1/(2Qn)$, because $Q\nmid n$. At the physical point, $\tau_*$ stays in a fixed compact subset of $\mathbb H$ for all primes $Q>5$. Reduce the argument by one nome period and use the absolutely convergent theta logarithmic derivative series. Its two geometric sums have clearance at least $c/(Qn)$, so

\[
|\mathcal K(h,\alpha_*;\tau_*)|\le C Qn,
\qquad
\boxed{|\Lambda_\chi(\tau_*)|\le C NQn\le C N^2Q.}
\tag{27}
\]

The constant is independent of all standard labels. Therefore

\[
\log|H_N(\tau_*)|
\le\log N+(N-1)\log(CN^2Q).
\tag{28}
\]

For the all-rank choice $Q_N\asymp\log^2N$, $Q_N\nmid N$, this is $O(N\log N)$. It is only an upper logarithmic bound. Neither the norm argument nor qualitative transcendence supplies a lower bound for the nonzero eigenvalues or for their product. In particular, (26) does not imply that $\log|H_N|$ is bounded below by $-o(N^2)$.

The complete mixed-grid theorem already supplies that quantitative inverse control in its stated range $n\le\sqrt N/\log^3N$. The present theorem removes exact standard degeneracy from the complementary tall-grid range at the rational supporting phase, but the size of its inverse determinant remains a distinct problem. No standard-sum dominance, nonstandard-current estimate, original-cycle incidence, or four-charge coefficient conclusion is obtained here. The irrational optimized supporting phase is outside this arithmetic proof.
