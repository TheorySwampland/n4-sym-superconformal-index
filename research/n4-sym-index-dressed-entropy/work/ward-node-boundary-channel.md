# Boundary channel for the complete node source

The complete original-node source is an exact two-parameter channel acting on the ordinary Schur length projection. Every infinitesimal channel generator contains one commutator with its input operator. The initial commutator with the length projection has norm at most one in every mode, independently of native rank. A double normal-order expansion retains the two independent parameters and all nested commutators. These identities give an all-order organization of the boundary correction, but no bound for its complete complex coefficient majorant is proved here. The derivation awaits independent review.

This is an ordinary-Schur identity for the original node source. The earlier [Ward semigroup](ward-semigroup.md) acts on a parameter-dependent Macdonald boundary operator and addresses a different thermal representation.

## Fock operator

Equip the symmetric-function Fock space with the Hall scalar product, with Schur functions orthonormal. Let \(\Pi_N\) project onto partitions of length at most \(N\). For each \(m\ge1\), put

\[
a_m=\sqrt m\,\partial_{p_m},\qquad
a_m^\dagger=\frac{p_m}{\sqrt m},\qquad
n_m=a_m^\dagger a_m.
\tag{1}
\]

Thus \([a_m,a_j^\dagger]=\delta_{mj}\). Multiplication and differentiation below initially act on polynomials. The source matrix is the operator whose Hall kernel is

\[
P_N(F,G;q,u)
=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}
+(1-u)FZ+(1-q)GZ^{-1}
\right].
\tag{2}
\]

Its degree-\(r\) matrix is \(P_{N,r}\) from [the enlarged source](ward-node-enlarged-littlewood-source.md). Write

\[
Z_\infty(q,u)=
\prod_{m\ge1}\frac1{(1-q^m)(1-u^m)}.
\tag{3}
\]

Define commuting superoperators

\[
\begin{aligned}
\mathcal L_{m,R}(A)
&=[a_m,A]a_m^\dagger
=a_mAa_m^\dagger-A(n_m+1),\\
\mathcal L_{m,L}(A)
&=a_m[A,a_m^\dagger]
=a_mAa_m^\dagger-(n_m+1)A.
\end{aligned}
\tag{4}
\]

Generators of different modes commute. In one mode,
\(\mathcal L_R-\mathcal L_L=\operatorname{ad}(n)\), and
\(\operatorname{ad}(n)\) commutes with \(A\mapsto aAa^\dagger\), left multiplication by \(n+1\), and right multiplication by \(n+1\). Thus the two generators in that mode also commute.

The exact identity is

\[
\boxed{
P_N
=Z_\infty
\exp\!\left[
\sum_{m\ge1}
\left(
-\log(1-q^m)\mathcal L_{m,R}
-\log(1-u^m)\mathcal L_{m,L}
\right)
\right](\Pi_N).
}
\tag{5}
\]

This is first a formal identity in \(q,u\). Every fixed parameter coefficient and source degree involves only finitely many modes and operators. Equation (5) preserves the original independent \(q,u\) variables; it does not replace them by an absolute activity \(Q+U+QU\).

## Gaussian composition

Here is a direct proof of (5). In one mode, for a scalar \(v\), define

\[
\begin{aligned}
\mathcal T_v^R(A)
&=\sum_{k\ge0}\frac{v^k}{k!}
a^kA(a^\dagger)^k(1-v)^{n+1},\\
\mathcal T_v^L(A)
&=(1-v)^{n+1}
\sum_{k\ge0}\frac{v^k}{k!}
a^kA(a^\dagger)^k.
\end{aligned}
\tag{6}
\]

The number-operator identity
\[
\sum_{k\ge0}\frac{v^k}{k!}a^k(a^\dagger)^k
=(1-v)^{-n-1}
\tag{7}
\]
shows that both channels fix \(I\). Using
\((1-v)^{n+1}(a^\dagger)^j
=(1-v)^j(a^\dagger)^j(1-v)^{n+1}\)
gives the semigroup law with composition parameter
\(v+w-vw\). Differentiation at \(v=0\) therefore gives

\[
\mathcal T_v^R=e^{-\log(1-v)\mathcal L_R},
\qquad
\mathcal T_v^L=e^{-\log(1-v)\mathcal L_L}.
\tag{8}
\]

Put \(x=q^m\), \(y=u^m\), and \(c=x+y-xy\). The same commutation gives the exact mixed composition

\[
\boxed{
\mathcal T_y^L\mathcal T_x^R(A)
=(1-y)^{n+1}
\sum_{k\ge0}\frac{c^k}{k!}
a^kA(a^\dagger)^k
(1-x)^{n+1}.
}
\tag{9}
\]

Indeed, the term with right-channel order \(j\) and left-channel order \(k\) acquires \(x^j[y(1-x)]^k\); summing at fixed \(j+k\) produces \(c^{j+k}\).

To compare (9) with the source, expand its node bath in power sums. Multiplication of the Haar integrand by
\(\exp(c\,p_m(Z)p_m(Z^{-1})/m)\)
replaces \(\Pi_N\), mode by mode, by
\[
\sum_{k\ge0}\frac{c^k}{k!}a_m^k\Pi_N(a_m^\dagger)^k.
\tag{10}
\]
The two source substitutions in (2) multiply this operator on the left by \((1-u^m)^{n_m}\) and on the right by \((1-q^m)^{n_m}\). Equation (9) supplies exactly those factors, with the additional scalar \((1-q^m)(1-u^m)\). Dividing that scalar out and multiplying over the modes proves (5).

For \(\Pi_N=I\), both channels fix their input and (5) reduces to the stable source \(Z_\infty I\). Thus its stable Gaussian cancellation is already built into the operator identity.

## Exact double normal order

Set

\[
\mathcal D_m(A)=[a_m,A],\qquad
\mathcal C_m(A)=[A,a_m^\dagger],
\qquad b(v)=\frac{v}{1-v}.
\]

All \(\mathcal D_m,\mathcal C_j\) commute. The standard Weyl normal-order identity, or differentiation of both sides using \([a,a^\dagger]=1\), gives

\[
\begin{aligned}
\mathcal T_v^R(A)
&=\sum_{j\ge0}\frac{b(v)^j}{j!}
\mathcal D^j(A)(a^\dagger)^j,\\
\mathcal T_v^L(A)
&=\sum_{k\ge0}\frac{b(v)^k}{k!}
a^k\mathcal C^k(A).
\end{aligned}
\tag{11}
\]

For example, right multiplication \(\mathcal R(A)=Aa^\dagger\) satisfies \([\mathcal D,\mathcal R]=I\) and \(\mathcal L_R=\mathcal R\mathcal D\). Hence
\(e^{t\mathcal R\mathcal D}
=\sum_j(e^t-1)^j\mathcal R^j\mathcal D^j/j!\), which proves the first line.

Since \(\mathcal C\) commutes with right multiplication by \(a^\dagger\), composition gives

\[
\boxed{
\begin{aligned}
\frac{P_N}{Z_\infty}
={}&
\sum_{\boldsymbol j,\boldsymbol k}
\prod_{m\ge1}
\frac{b(q^m)^{j_m}b(u^m)^{k_m}}{j_m!k_m!}\\
&\quad\times
\left(\prod_m a_m^{k_m}\right)
\left(\prod_m\mathcal D_m^{j_m}\mathcal C_m^{k_m}\right)(\Pi_N)
\left(\prod_m(a_m^\dagger)^{j_m}\right).
\end{aligned}
}
\tag{12}
\]

This retains the two displayed factorials exactly. The commutators have not been expanded into unrelated forward and return histories. No assertion is made that their coefficient norms can be bounded independently before the sum.

## Boundary commutator

Although \(a_m\) is unbounded on the full bosonic Fock space, its commutator with the length projection is bounded:

\[
\boxed{
\|[a_m,\Pi_N]\|\le1,\qquad
\|[\Pi_N,a_m^\dagger]\|\le1
\quad(m\ge1,\ N\ge0).
}
\tag{13}
\]

One can see the bound directly in the semi-infinite wedge realization of Schur functions. The occupied sites of \(\lambda\) are
\(S_\lambda=\{\lambda_i-i:i\ge1\}\). The condition \(\ell(\lambda)\le N\) is exactly that every site at most \(-N-1\) is occupied. The Murnaghan–Nakayama rule identifies \(a_m^\dagger\) with \(m^{-1/2}\) times the sum of the fermion hops \(x-m\to x\), with the usual wedge signs.

Only the \(m\) hops
\[
x=-N,-N+1,\ldots,-N+m-1
\]
can leave this filled-tail subspace. Each creates a different hole below the cut. Their ranges are therefore orthogonal. Each hop has norm at most one, so
\[
\|(I-\Pi_N)a_m^\dagger\Pi_N v\|^2
\le\frac1m\sum_{x=-N}^{-N+m-1}\|\Pi_Nv\|^2
\le\|v\|^2.
\]
Multiplication by \(p_m\) only adds a rim hook, so it cannot reduce length; consequently
\(\Pi_Na_m^\dagger(I-\Pi_N)=0\).
The displayed off-boundary part is therefore the whole commutator. Taking adjoints proves both inequalities in (13).

On source degree \(r\), the remaining oscillator factor satisfies
\(\|a_m^\dagger:\Lambda_r\to\Lambda_{r+m}\|
=\sqrt{\lfloor r/m\rfloor+1}\). Thus (13) gives the initial-generator bounds

\[
\boxed{
\|\mathcal L_{m,R}(\Pi_N)|_{\Lambda_r}\|,
\ \|\mathcal L_{m,L}(\Pi_N)|_{\Lambda_r}\|
\le\sqrt{\lfloor r/m\rfloor+1}.
}
\tag{14}
\]

The estimate is uniform in \(N\). It applies to a generator at the initial projection, not to that generator on every later point of the channel orbit. Multiple commutators in (12) can create several holes and interact with holes already present; (13) alone does not bound their sum.

## Parameter-degree window

Let
\[
E_{N,r}=P_{N,r}-P_{N,r}^{H_0},
\]
where the exact degree-zero matrix is
\[
(P_{N,r}^{H_0})_{\alpha\beta}
=\mathbf1_{\alpha=\beta,\ \ell(\alpha)\le N}
B_{N-\ell(\alpha)}(q,u)
\quad(r\ge1).
\]
The [labelwise stability theorem](ward-node-label-stability.md) implies the following exact localization. For \(m=a+b\ge1\),

\[
\boxed{
[q^au^b](E_{N,r})_{\alpha\beta}\ne0
\ \Longrightarrow\
\max(1,N-m+1)\le
\ell(\alpha),\ell(\beta)\le N+m.
}
\tag{15}
\]

The lower bounds are the stable-range constraint. For the upper bounds use
\[
a\ge t_N(\beta)\ge\max(0,\ell(\beta)-N),
\qquad
b\ge t_N(\alpha)\ge\max(0,\ell(\alpha)-N).
\]
The same coefficient also requires
\(r-|\alpha\cap\beta|\le m\).
Thus every parameter-degree-\(m\) correction acts inside a length window of width \(2m\) around the native boundary and has diagram displacement at most \(m\). This statement is for \(E\); inverse-Cauchy multiplication does not preserve its upper length wall.

## Positive real diagonal

Put
\[
\mathcal L_m(A)
=a_mAa_m^\dagger-\tfrac12\{n_m+1,A\}.
\]
Then
\[
\mathcal L_{m,R}=\mathcal L_m+\tfrac12\operatorname{ad}(n_m),
\qquad
\mathcal L_{m,L}=\mathcal L_m-\tfrac12\operatorname{ad}(n_m).
\tag{16}
\]
For real nonnegative time, \(\mathcal L_m\) generates a unital completely positive channel. An explicit form, with \(0\le v<1\), is
\[
e^{-\log(1-v)\mathcal L_m}(A)
=(1-v)^{(n_m+1)/2}
\sum_{k\ge0}\frac{v^k}{k!}
a_m^kA(a_m^\dagger)^k
(1-v)^{(n_m+1)/2}.
\tag{17}
\]
Complete positivity follows term by term, and (7) proves unitality.

Consequently, when \(q=u=t\in[0,1)\), the two commutator drifts in (16) cancel and

\[
\boxed{
0\le P_{N,r}(t,t)\le Z_\infty(t,t)I_{\Lambda_r}.
}
\tag{18}
\]

One may first retain finitely many modes. Their channels are unital and positive, so they preserve \(0\le\Pi_N\le I\). The limit exists on each finite-degree matrix: the geometric mode activities are summable, and the original strict-radius source integral supplies the same analytic limit. Equation (18) concerns evaluation on this real diagonal, not the joint coefficient majorant.

## Remaining estimate

Equations (5), (12), (13), and (15) place the full source and its boundary dependence in one operator description. The missing step is a norm on the complete channel orbit, or a grouped estimate for the nested commutators in (12), that retains the bound from a boundary crossing after earlier crossings have occurred.

The real-diagonal contraction cannot be continued as a contraction at independent complex parameters. In particular, \(-\log(1-q^m)\) may have negative real part, and the two drift coefficients in (16) need not cancel. Nor does the initial bound (14) justify exponentiating its right side. Separate estimates of both oscillator factors restore the quadratic rank cost that this representation is intended to avoid.

No estimate of the form \(\exp(CN^\sigma r^\beta)\) with \(\sigma/(1-\beta)<2\), and no universal source base with a subquadratic rank prefactor, is established here.
