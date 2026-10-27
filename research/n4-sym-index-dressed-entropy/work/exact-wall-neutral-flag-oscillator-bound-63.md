# Exact-wall neutral-flag oscillator bound

Batch 63. Baseline: `8597c34`.

The marked homogeneous rational residues of every neutral seedless flag admit a uniform quadratic exponential bound. This includes primitive flags that never pass through a proper neutral subcluster. Combined with the complete kernel norm from batch 62, it gives an actual upper pressure below 2.63 for the complete neutral seedless sector in the off-orbit-anchor expansion. The target gravitational wall rate is larger than 9.15, so this sector cannot supply that rate on its own.

The bound does not cover the entire original index. The seeded sectors and occupations with a macroscopic nonneutral residual remain. No anchor residue, elliptic integration constant, or remaining sector is set to zero in this argument.

## Complete sector and statement

Keep the physical complex wall pair, Cartan factor, and all original annular representatives. Choose the common off-orbit anchor \(b=ip^2\) from [the complete two-coset expansion](exact-wall-off-orbit-anchor-62.md). The seedless terminal classes lie in \(G=\{\pm p^a\}/R^{\mathbb Z}\); the seeded classes lie in \(bG\).

Let \(V_{gh}=v(g/h)\) be the complete pair-divisor matrix, with \(v(1)=2\). For a seedless terminal assignment \(g_1,\ldots,g_N\), including the fixed root \(g_N=1\), suppose its occupation \(n\) is neutral:

\[
 Vn=0,\qquad
 H_n(t)=\prod_{i<j}(t_i-t_j)^{v(g_i/g_j)},\qquad t_N=0.
 \tag{1}
\]

Let \(\gamma\) be any of its inherited iterated collision flags, and put

\[
 R_{\gamma,i}=\operatorname{Res}_{\gamma}
 \left[H_n(t)t_i\prod_{j<N}dt_j\right],
 \qquad i<N.
 \tag{2}
\]

All residues use the normalized local logarithmic measure. There is a constant independent of rank, assignment, and flag such that

\[
 \boxed{
 |R_{\gamma,i}|
 \le \exp\!\left[\beta N^2+O(N\log(N+1))\right],
 \qquad
 \beta=\pi\sqrt{\frac{33\kappa_-}{1632}},
 }
 \tag{3}
\]

where \(\kappa_-\) is the common diagonal of the negative spectral part \(V_-\) of \(V=V_+-V_-\). Explicitly,

\[
 \kappa_-=
 \frac1{50}\sum_{k=1}^{33}
 \left[\frac{3}{3-4\sin^2(\pi k/100)}-1\right]
 =2.883666341962937100\ldots,
 \tag{4}
\]

\[
 \beta=0.758611233820773150\ldots<0.759.
 \tag{5}
\]

The proof below bounds the actual signed rational residues by an auxiliary positive Hilbert norm. The physical bilinear form and all complex wall parameters remain unchanged.

## Lattice current for the exact divisor

The integral matrix \(V\) has even diagonal and a rational radical. Form the even integral lattice

\[
 L=\mathbb Z^{200}/(\ker V\cap\mathbb Z^{200}),
 \qquad (\alpha_g,\alpha_h)=V_{gh}.
 \tag{6}
\]

The radical is primitive, so this quotient is free of torsion and has rank 100. The [divisor calculation](exact-wall-divisor-occupation-61.md) gives signature \((34,66)\). Each generator has \(\alpha_g^2=2\). Neutrality is exactly \(\sum_i\alpha_{g_i}=0\) in this lattice.

Use the formal lattice current \(u_g=e^{\alpha_g}\) and its field \(Y(u_g,z)=\sum_m(u_g)_m z^{-m-1}\). The standard lattice construction and mode Jacobi identity apply to an indefinite even lattice; see [Kleinschmidt, section 3](https://arxiv.org/pdf/math/0210451). Only the explicit oscillator formula and the two mode identities below are needed here. No assertion that this indefinite lattice defines a unitary or lower-bounded vertex operator algebra is used.

With a unit-modulus lattice cocycle, the charge-neutral vacuum correlation is

\[
 \langle0|Y(u_{g_1},t_1)\cdots
 Y(u_{g_{N-1}},t_{N-1})u_{g_N}\rangle
 =\epsilon\,H_n(t),\qquad |\epsilon|=1.
 \tag{7}
\]

This identity follows directly by commuting oscillator exponentials. The cocycle records the signs required by the ordered integer powers; it does not affect the norm estimate.

Every collision in an inherited flag is \(t_A=t_B\) between the roots of two previously contracted components. In logarithmic coordinates its normal variable is \(x=t_A-t_B\), with unit Jacobian. The unmarked residue is precisely the zero product \(U_A{}_0U_B\) of the corresponding current fields. Thus the physical high-order pole and every derivative it generates are included by the full operator product; they are not truncated to simple poles.

## One marked flag becomes elementary modes

Track a fixed original mark \(t_i\). For a contracted component \(A\), write its marked field as

\[
 a_A s_A Y(U_A,s_A)+Y(Z_A,s_A),
 \qquad a_A=\mathbf1_{\{i\in A\}}.
 \tag{8}
\]

Here \(U_A\) has conformal weight one, \(Z_A\) has weight zero, and initially \(U_{\{j\}}=u_{g_j}\), \(Z_{\{j\}}=0\). If \(A\) is merged into \(B\), set \(s_A=s_B+x\). Taking the full residue in \(x\) gives the exact update

\[
 \begin{aligned}
 U_{A\cup B}&=U_A{}_0U_B,\\
 Z_{A\cup B}&=Z_A{}_0U_B+U_A{}_0Z_B
                  +a_A U_A{}_1U_B.
 \end{aligned}
 \tag{9}
\]

The last term is the coefficient of the relative displacement \(x\) in the mark. At the final fixed root, \(s_N=0\), so the rational residue is the vacuum coefficient of \(Z_{\{1,\ldots,N\}}\). This explicitly retains the flag and its root direction. At most \(N-1\) trees with one 1-product and otherwise 0-products occur in (9).

The required mode identities are

\[
 (a_0b)_m=[a_0,b_m],
 \qquad
 (a_1b)_0=[a_1,b_0]-[a_0,b_1].
 \tag{10}
\]

The first follows from the mode commutator formula with its first index zero; the second follows by using first index one and then the first identity. They hold without a positivity or weight-zero-dimension assumption.

Expanding (10) along a 0-product tree gives at most \(2^{s-1}\) ordered words in elementary modes for either its 0-mode or its 1-mode. A tree with one 1-product has at most \(2^s\) words for its required 0-mode. Applying the tree to its final elementary root state therefore proves that (2) is a sum of at most \(N2^N\) matrix elements of the form

\[
 \langle0|
 (u_{g_{\pi(N-1)}})_{m_{N-1}}\cdots
 (u_{g_{\pi(1)}})_{m_1}u_{g_N}\rangle,
 \qquad
 m_j\in\{0,1\},\qquad \sum_jm_j=1.
 \tag{11}
\]

The coefficients have absolute value one before identical words are collected. Every original label occurs once. This proves the interface for primitive flags as well as for flags with neutral intermediate blocks.

## Positive oscillator norm

Represent the lattice generators in a complex Euclidean oscillator space by

\[
 \alpha_g=(a_g,ib_g),\qquad
 a_g\in\mathbb R^{34},\quad b_g\in\mathbb R^{66},
 \qquad |a_g|^2=\kappa_+=\kappa_-+2,
 \quad |b_g|^2=\kappa_-.
 \tag{12}
\]

The spectral parts of the translation-invariant matrix \(V\) have constant diagonal, which proves the last two equalities. Give the oscillators their ordinary positive Fock norm and make distinct charge vacua orthonormal. This is an auxiliary norm; the complex bilinear products of the vectors in (12) still equal \(V_{gh}\).

Let \(a_{m,r}\), \(a_{m,r}^{\dagger}\) be normalized oscillators, and let

\[
 H=\sum_{m\ge1,r}m\,a_{m,r}^{\dagger}a_{m,r}
 \tag{13}
\]

be their nonnegative energy. On a fixed charge space, the oscillator part of an elementary field is

\[
 E_{\alpha}(z)=
 \exp\!\left(\sum_{m\ge1}\frac{\alpha\cdot a_m^{\dagger}}{\sqrt m}z^m\right)
 \exp\!\left(-\sum_{m\ge1}\frac{\alpha\cdot a_m}{\sqrt m}z^{-m}\right).
 \tag{14}
\]

The remaining lattice factor is a charge shift times \(z^{(\alpha,\eta)}\). On \(|z|=1\), it has norm one, because \((\alpha,\eta)\) is an integer and the cocycle has unit modulus.

The variable \(z\) in this oscillator calculation is the auxiliary local vertex coordinate. Its unit circle is used to bound a Laurent coefficient; it is not a change of the original physical eigenvalue contour or nome.

For one oscillator with number operator \(h\), put \(r=e^{-tm/2}\). Unitary displacement operators give the exact two identities

\[
 \left\|r^h e^{A a^{\dagger}}e^{-\overline A a}r^h\right\|
 =\exp\!\left(\frac{|A|^2}{e^{tm}+1}\right),
 \qquad
 \left\|r^h e^{A a^{\dagger}}e^{\overline A a}r^h\right\|
 =\exp\!\left(\frac{|A|^2}{e^{tm}-1}\right).
 \tag{15}
\]

For completeness, the first damped operator is a scalar times \(D(u)r^{2h}D(u)\), with \(u=rA/(1+r^2)\); the second is a scalar times \(D(u)r^{2h}D(-u)\), with \(u=rA/(1-r^2)\). The displacements are unitary and \(\|r^{2h}\|=1\), which gives (15). Tensoring the modes is legitimate for \(t>0\): the displacement vectors are square summable and the scalar logarithms converge.

The real directions in (12) use the first formula, and the imaginary directions use the second. Fourier extraction on \(|z|=1\) therefore bounds every elementary mode, uniformly in its index and incoming charge, by

\[
 \left\|e^{-tH/2}(u_g)_m e^{-tH/2}\right\|
 \le e^{S(t)},\qquad
 S(t)=\kappa_+\sum_{k\ge1}\frac1{k(e^{tk}+1)}
       +\kappa_-\sum_{k\ge1}\frac1{k(e^{tk}-1)}.
 \tag{16}
\]

The elementary bounds \((e^x-1)^{-1}\le x^{-1}\) and \((e^x+1)^{-1}\le e^{-x}\) yield

\[
 S(t)\le \frac{A}{t}-\kappa_+\log(1-e^{-t}),
 \qquad A=\frac{\pi^2\kappa_-}{6}.
 \tag{17}
\]

If the incoming and outgoing oscillator levels are \(L,L'\), projection onto those levels gives

\[
 \|(u_g)_m\|_{L\to L'}
 \le\exp\!\left[t\frac{L+L'}2+S(t)\right].
 \tag{18}
\]

This is the only analytic operator estimate used in the proof.

## Exact level budget from the physical divisor

In any ordered word (11), let \(\eta_j\) be the charge after \(j\) original labels have been included, counting the initial root. All elementary fields have conformal weight one. Their 0-modes preserve total conformal weight, and the unique 1-mode lowers it by one. Thus the oscillator level is

\[
 L_j=h_j-\frac{\eta_j^2}{2},
 \qquad h_j\in\{0,1\}.
 \tag{19}
\]

If this number is negative, that word vanishes. For a nonnegative occupation of mass \(j\), the sharp full-divisor inequality from batch 61 gives

\[
 \eta_j^2\ge-\frac{33}{34}j^2.
 \tag{20}
\]

The complementary occupation has charge \(-\eta_j\) by total neutrality, so the same inequality applies with mass \(N-j\). Consequently

\[
 \boxed{
 L_j\le1+c\,s_j^2,
 \qquad c=\frac{33}{68},\qquad
 s_j=\min(j,N-j).
 }
 \tag{21}
\]

This step uses the full occupation divisor, including all physical zeros. A cubic-pole-only estimate would lose its coefficient.

For the transition from \(j\) to \(j+1\), set

\[
 E_j=1+\frac c2(s_j^2+s_{j+1}^2),
 \qquad t_j=\sqrt{A/E_j}.
 \tag{22}
\]

Equations (17)--(18) then give a logarithmic bound \(2\sqrt{AE_j}+O(\log(N+1))\) for that elementary mode. The implied constant is uniform in all labels and all words. Since \(|s_{j+1}-s_j|\le1\),

\[
 \sum_{j=1}^{N-1}\sqrt{E_j}
 =\sqrt c\,\frac{N^2}{4}+O(N),
 \tag{23}
\]

where \(\sum_{j=1}^{N-1}s_j=\lfloor N^2/4\rfloor\). Multiplying the elementary norms, then the at most \(N2^N\) words in (11), proves

\[
 \log|R_{\gamma,i}|
 \le\frac{\sqrt{Ac}}2N^2+O(N\log(N+1))
 =\pi\sqrt{\frac{c\kappa_-}{24}}N^2
  +O(N\log(N+1)).
 \tag{24}
\]

This is (3), with no assumption about intermediate neutral factorization.

## Complete signed sector estimate

For an anchor-free neutral assignment, the exact local physical regular factor is \(1+O(t^2)\). Only the linear jet of its actual lifted kernel polynomial survives. The [all-branch lifted-kernel norm](exact-wall-lifted-kernel-norm-62.md), including the carried period integers, bounds the sum of those linear coefficients by \(\exp[O(N\log N)]\). The number of geometric residue paths is also \(\exp[O(N\log N)]\).

The complete physical leading scalar, including the Cartan normalization, obeys

\[
 \frac{|C|^{N-1}|a(n)|}{N!}
 =\frac{e^{\alpha N^2}}{|C|N!},
 \qquad
 \alpha=\frac{4913\pi\sqrt{17}}{34025}
 =1.870350343018334529\ldots,
 \tag{25}
\]

as proved in [the neutral occupation compression](exact-wall-neutral-occupation-compression-61.md). Summing **every** neutral seedless path with its actual coefficient and applying the triangle inequality now gives

\[
 \boxed{
 \limsup_{N\to\infty}\frac1{N^2}
 \log\left|\mathcal I_N^{\mathrm{neutral},G}\right|
 \le\alpha+\beta
 =2.628961576839107679\ldots<2.63.
 }
 \tag{26}
\]

Empty sectors contribute zero. Equation (26) is a bound for the complete specified signed sector; it does not select a positive branch or require a claim that its branches have a common phase.

The finite trigonometric sum (4) follows from the exact negative-eigenvalue classification of \(V\). The new [constant certificate](exact-wall-neutral-flag-constant-63.py) evaluates only this sum and (24)--(25), using 256-bit Arb balls; its [output](exact-wall-neutral-flag-constant-63.json) certifies the strict bounds in (5) and (26). It performs no rank truncation or physical-nome replacement.

The full original period still includes seeded terminal components and nonneutral occupations. The independent-anchor assembly studied separately in this batch may reorganize those components, but no such reorganization is needed for (26). The unresolved task is now to control that complement, including its known elliptic integration constant, rather than to bound primitive neutral seedless flags.
