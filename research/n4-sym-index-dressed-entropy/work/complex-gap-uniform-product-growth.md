# Uniform spectral density and paired determinant growth

Date: 2026-10-20. A locally uniform leading Weyl law for the complete zero multiset is sufficient to prevent the two canonical determinants from both becoming small as \(|h|\to\infty\), provided their asymptotic zero rays are distinct. An \(O(1/n)\) relative eigenvalue error is unnecessary: a uniform \(o(1)\) error already gives the required exponential lower bound. Conversely, acute spectral sectors, trace-classness, order \(1/2\), and two-sided quadratic eigenvalue bounds do not suffice.

This note proves the product implication and its limitation. It does not derive a uniform Weyl law for the elliptic boundary problem. Such a law, or a direct endpoint Bessel estimate, is an additional input. The absence of that input from the older sector and rough-density argument is not an objection to a separate direct Bessel proof.

The exact Fredholm normalization is established in [the spectral product construction](complex-gap-real-spectral-product.md). The special complementary-modulus symmetry and the exclusion on \(\operatorname{Re}m=1/2\) are established in [the vertical-modulus argument](complex-gap-vertical-modulus.md). The new elementary product arguments below await independent review.

## Uniform product lemma

Let \(s\) range over a compact parameter set \(E\), and suppose

$$
P_s(h)=\prod_{n=1}^{\infty}
\left(1-\frac{h}{\alpha_n(s)}\right)
\tag{1}
$$

is the exact normalized product, including every zero with multiplicity. Let \(a_s\ne0\). Assume there are uniform constants \(c,C>0\) such that

$$
c\le |a_s|\le C,\qquad
cn^2\le|\alpha_n(s)|\le Cn^2,
\tag{2}
$$

and assume the complete zero multiset admits an enumeration satisfying

$$
\epsilon_N:=
\sup_{\substack{s\in E\\n\ge N}}
\left|\frac{\alpha_n(s)}{a_s n^2}-1\right|
\longrightarrow0
\qquad(N\to\infty).
\tag{3}
$$

The finite-head upper bound in (2) matters: (3) by itself, with an arbitrary labeling, would not exclude an exceptional finite-labeled zero escaping to infinity as \(s\) varies. No simplicity, selfadjointness, or continuous labeling of individual finite zeros is required.

Fix an angle \(\delta>0\). Uniformly for \(s\in E\) and for \(h\) whose angular distance from the ray \(a_s\mathbb R_+\) is at least \(\delta\),

$$
\boxed{
\log|P_s(h)|
=\pi\left|\operatorname{Im}\sqrt{\frac h{a_s}}\right|
+o(\sqrt{|h|})
\qquad(|h|\to\infty).}
\tag{4}
$$

The absolute imaginary part is independent of the square-root sign. Equivalently, if \(a_s=(\pi/L_s)^2\),

$$
\log|P_s(h)|
=|\operatorname{Im}(L_s\sqrt h)|+o(\sqrt{|h|}).
\tag{5}
$$

If the stronger bound

$$
\left|\frac{\alpha_n(s)}{a_s n^2}-1\right|
\le\frac{C_1}{n}
\tag{6}
$$

holds uniformly, the error in (4)–(5) improves to \(O(\log(2+|h|))\).

### Proof

Compare (1) with the exactly known product

$$
P_s^{(0)}(h)=
\prod_{n=1}^{\infty}
\left(1-\frac{h}{a_s n^2}\right)
=\frac{\sin(\pi\sqrt{h/a_s})}{\pi\sqrt{h/a_s}}.
\tag{7}
$$

The last equality is the [sine product, DLMF 4.22.1](https://dlmf.nist.gov/4.22.E1). Put \(r=|h|\). Angular separation and (2) imply

$$
|a_s n^2-h|\ge c_\delta(n^2+r).
\tag{8}
$$

For example, if two complex numbers have angular separation at least \(\delta\), their difference has modulus at least \(\sin(\delta/2)\) times the sum of their moduli.

The exact quotient of individual factors is

$$
\frac{1-h/\alpha_n}{1-h/(a_s n^2)}
=1+\eta_n,
\qquad
\eta_n=
\frac{h(\alpha_n-a_s n^2)}
{\alpha_n(a_s n^2-h)}.
\tag{9}
$$

For \(n\ge N\), equations (2), (3), and (8) give

$$
|\eta_n|
\le C_\delta\epsilon_N\frac{r}{n^2+r}.
\tag{10}
$$

Choose \(N\) so large that \(C_\delta\epsilon_N\le1/2\). Then

$$
\sum_{n\ge N}
\left|\log|1+\eta_n|\right|
\le
2C_\delta\epsilon_N
\sum_{n\ge N}\frac{r}{n^2+r}
\le C_\delta'\epsilon_N\sqrt r
\qquad(r\ge1).
\tag{11}
$$

The finite product over \(n<N\) has a uniformly bounded logarithmic modulus as \(r\to\infty\). Indeed, once \(r\) exceeds twice the uniform upper bounds for its finitely many zeros, each factor quotient in (9) tends uniformly to \(a_s n^2/\alpha_n(s)\), whose modulus is bounded above and below by (2).

Consequently

$$
\limsup_{r\to\infty}
\sup_{\substack{s\in E,\ |h|=r\\
\operatorname{dist}_{\rm ang}(h,a_s\mathbb R_+)\ge\delta}}
\frac{|\log|P_s(h)|-\log|P_s^{(0)}(h)||}{\sqrt r}
\le C_\delta'\epsilon_N.
\tag{12}
$$

Letting \(N\to\infty\) proves that the difference is uniformly \(o(\sqrt r)\). Off the ray, the imaginary part of \(\pi\sqrt{h/a_s}\) has modulus at least a positive constant times \(\sqrt r\). Therefore

$$
\log|P_s^{(0)}(h)|
=\pi|\operatorname{Im}\sqrt{h/a_s}|
-\tfrac12\log r+O(1),
\tag{13}
$$

which proves (4).

Under (6), the tail estimate instead involves

$$
\sum_{n\ge N}\frac{r}{n(n^2+r)}
=O(\log(2+r)).
\tag{14}
$$

This proves the stated logarithmic error. The cancellation in the exact quotient (9) is essential: estimating the numerator and denominator logarithms separately would introduce a spurious divergent harmonic sum.

## Paired growth criterion

Suppose two exact products have locally uniform Weyl data

$$
\alpha_n(m)=\left(\frac{\pi n}{L(m)}\right)^2(1+o(1)),
\qquad
\beta_n(m)=\left(\frac{\pi n}{L_{\rm c}(m)}\right)^2(1+o(1)),
\tag{15}
$$

with the complete-enumeration and finite-head uniformity in (2)–(3). Write

$$
P_m(h)=\prod_n(1-h/\alpha_n(m)),
\qquad
Q_m(h)=\prod_n(1+h/\beta_n(m)).
\tag{16}
$$

Assume \(L,L_{\rm c}\) are continuous and nonzero and

$$
\operatorname{Re}\frac{L_{\rm c}(m)}{L(m)}\ne0
\tag{17}
$$

throughout a compact parameter set \(E\). Then there are \(c_E,R_E>0\) such that

$$
\boxed{
\max\{|P_m(h)|,|Q_m(h)|\}
\ge \exp(c_E\sqrt{|h|}),
\qquad m\in E,\quad |h|\ge R_E.}
\tag{18}
$$

To see this, put \(z=\sqrt h\). The two model indicators are

$$
I_1(m,z)=|\operatorname{Im}(L(m)z)|,
\qquad
I_2(m,z)=|\operatorname{Re}(L_{\rm c}(m)z)|.
\tag{19}
$$

The second expression follows from \(\sqrt{-h}=iz\), up to an irrelevant sign. Their common kernel in the real two-dimensional \(z\)-plane is trivial precisely when (17) holds. In fact, if \(L=A+iB\) and \(L_{\rm c}=C+iD\), the two real linear forms have coefficient matrix

$$
\begin{pmatrix}B&A\\ C&-D\end{pmatrix},
\qquad
\det=-\operatorname{Re}(L\overline{L_{\rm c}}).
\tag{20}
$$

Thus compactness gives

$$
\gamma_E:=
\min_{\substack{m\in E\\|z|=1}}
\max\{I_1(m,z),I_2(m,z)\}>0.
\tag{21}
$$

For any \(h\), choose an indicator at least \(\gamma_E\sqrt{|h|}\). That lower bound automatically places the corresponding argument a fixed positive angle away from that product's asymptotic zero ray. Apply the uniform product lemma to the selected product. Its logarithmic modulus is at least

$$
\gamma_E\sqrt{|h|}+o(\sqrt{|h|}),
\tag{22}
$$

uniformly in \(m\). Taking \(c_E=\gamma_E/2\) after increasing \(R_E\) proves (18).

In particular, for any fixed \(\kappa>0\), every solution of

$$
P_m(h)^2=Q_m(h)^2,\qquad
hQ_m(h)^2=-\kappa
\tag{23}
$$

must satisfy a uniform bound \(|h|<R'_E\). Equations (23) would otherwise require both moduli to equal \(\sqrt{\kappa/|h|}\), contradicting (18).

## Application conditional on the elliptic Weyl law

For the canonical soft-gap determinants,

$$
P_m(h)=\Delta_m(h),\qquad
Q_m(h)=\Delta_{1-m}(-h),
\tag{24}
$$

the relevant lengths are

$$
L(m)=2K(m),\qquad L_{\rm c}(m)=2K(1-m),
\tag{25}
$$

where \(K(m)\) denotes the complete elliptic integral in parameter notation,

$$
K(m)=\int_0^{\pi/2}
\frac{d\theta}{\sqrt{1-m\sin^2\theta}}.
\tag{26}
$$

The interval length \(2K(m)\) follows from the exact [elliptic Dirac coordinate](complex-gap-elliptic-boundary-spectrum.md#elliptic-dirac-form). This note takes (15), including local uniformity and completeness, as an input rather than deriving it from the sector restriction.

The transversality condition (17) is elementary on the vertical line. At \(m_0=1/2+it_0\),

$$
K(1-m_0)=\overline{K(m_0)}.
\tag{27}
$$

For \(t_0>0\), the integrand in (26) has argument between \(0\) and \(-\frac12\arg(1-m_0)<\pi/4\). Hence

$$
0<\arg K(m_0)<\frac{\pi}{4}.
\tag{28}
$$

For \(t_0<0\) use conjugation, and for \(t_0=0\), \(K(m_0)>0\). Therefore

$$
\operatorname{Re}\frac{K(1-m_0)}{K(m_0)}
=\cos(2\arg K(m_0))>0.
\tag{29}
$$

Continuity preserves a positive lower bound in a sufficiently small compact neighborhood of \(m_0\). If the complete local uniform Weyl law (15) is available there, (18) gives a uniform large-\(h\) exclusion.

Together with the already proved exclusion at \(m_0\), this yields an open neighborhood free of solutions of (23). For a direct compactness proof, suppose \(m_j\to m_0\) and \(h_j\) solve (23). The uniform large-\(h\) bound gives a convergent subsequence \(h_j\to h_*\). Joint holomorphy of the Fredholm determinants then gives a solution at \((m_0,h_*)\), contradicting the vertical-line theorem. The case \(h_*=0\) is also excluded by the second equation in (23).

This conditional implication neither establishes the input (15) nor restricts the scope of a separate direct determinant estimate. The same paired-growth argument works on any compact parameter set on which the uniform Weyl input and (17) both hold.

## Obstruction to a weaker abstract argument

Here is an exact trace-class counterexample to replacing the uniform Weyl input by acute sectors and two-sided quadratic density alone. Fix \(0<\delta<\pi/3\), let \(b\ge2\) be an integer to be chosen sufficiently large, and define

$$
F(z)=\prod_{j=1}^{\infty}
\left(1-\frac{z}{b^{2j}}\right)^{b^j},
\qquad
\theta=\frac{\pi}{2}-\delta,
\tag{30}
$$
$$
P(h)=F(e^{i\theta}h),\qquad
Q(h)=F(-e^{-i\theta}h)
=\overline{P(-\overline h)}.
\tag{31}
$$

The product \(P\) is the Fredholm determinant of the diagonal trace-class operator with eigenvalue

$$
\lambda_j=e^{i\theta}b^{-2j}
$$

of multiplicity \(b^j\), because

$$
\sum_{j\ge1}b^j|\lambda_j|
=\sum_{j\ge1}b^{-j}<\infty.
\tag{32}
$$

All reciprocal eigenvalues lie on the single acute right-half-plane ray

$$
\alpha=b^{2j}e^{-i\theta},\qquad
-\frac{\pi}{2}<\arg\alpha=-\theta<0.
\tag{33}
$$

Enumerate them in increasing modulus with multiplicity. With \(N_j=\sum_{k=1}^j b^k\), the block \(N_{j-1}<n\le N_j\) has \(|\alpha_n|=b^{2j}\). In particular,

$$
\frac{(b-1)^2}{b^2}\,n^2
\le|\alpha_n|\le b^2n^2.
\tag{34}
$$

The determinant has order exactly \(1/2\): (34) bounds its maximum modulus above by a rescaled hyperbolic sine product and bounds \(F(-r)\) below by another such product. Thus including the correct entire-function order does not repair the weaker hypothesis.

Now set

$$
h_j=-ib^{2j}.
\tag{35}
$$

The two determinants have the same modulus there, and

$$
\frac{\log|P(h_j)|}{b^j}
=
\sum_{\ell=1-j}^{\infty}
b^\ell
\log\left|1-b^{-2\ell}e^{-i\delta}\right|
\longrightarrow S_b(\delta),
\tag{36}
$$

where the bilateral limiting sum converges absolutely. Its central term is

$$
\log|1-e^{-i\delta}|
=\log(2\sin(\delta/2))<0.
\tag{37}
$$

Every \(\ell>0\) term is negative, since \(b^{-2\ell}<2\cos\delta\). For \(\ell=-k<0\),

$$
\log|1-b^{2k}e^{-i\delta}|
=2k\log b+
\log|1-b^{-2k}e^{i\delta}|
<2k\log b.
\tag{38}
$$

Consequently

$$
S_b(\delta)
\le
\log(2\sin(\delta/2))
+
\frac{2b\log b}{(b-1)^2}<0
\tag{39}
$$

for sufficiently large \(b\). Therefore some \(c>0\) satisfies

$$
\boxed{
|P(h_j)|=|Q(h_j)|
\le e^{-c\sqrt{|h_j|}}
\qquad\text{for all sufficiently large }j.}
\tag{40}
$$

This does not construct solutions of the physical target equations. It shows that the exact paired Fredholm structure, positive real parts of reciprocal eigenvalues, acute spectral sectors, quadratic upper and lower bounds, and order \(1/2\) still allow both determinants to be exponentially small along an unbounded sequence. The uniform Weyl limit supplies a substantive regularity condition that these weaker assumptions do not contain.
