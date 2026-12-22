# Signed completion of the middle wrapping sum

Date: 2026-10-28. Status: exact cancellation mechanism and stable-source removal; no new upper or lower pressure bound for the remaining middle sum. The derivation awaits independent review.

The projected transport kernel is a cardinal interpolation kernel in the rank variable. Its complete wrapping sum is the identity for every rank sequence, so it cannot bootstrap the physical entropy by itself. In particular, the zero-wrapping term contains the full rank-\(N\) index with a scalar multiplier whose constant coefficient is one.

There is nevertheless an exact cancellation inside every nonzero middle wrapping band. The kernel is symmetric in wrapping number and rank deficit. Consequently the complete rank-stable source cancels, apart from a boundary term starting at an explicitly quadratic scalar degree. That boundary term has zero local and fully Gaussian quadratic pressure. The surviving middle sum can therefore be written entirely in terms of the original finite-rank defects, while retaining their signs. Its pressure has not been bounded.

## State and input

The [entry](../ENTRY.md) and [current report](../output/report.md) were read in full for this fourth batch. The fixed question, original coefficient chamber, physical \(SU(N)\) factor, and all source modes remain those of the [authoritative problem](../input/81-n4-sym-index-dressed-entropy.md).

The starting identities and coefficient bounds are [the projected assembly](giant-graviton-assembly.md) and [the projected-edge theorem](projected-wrapping-pressure.md). Their exact physical-rank convolution is

\[
 \widetilde{\mathcal G}_{N,k}
 =\sum_{d=0}^{N}Q_{d,k}(x)I_{N-d},
 \tag{1}
\]
\[
 Q_{d,k}(x)=
 \frac{(-1)^{d+k}x^{k(k+1)/2}}
      {(x;x)_\infty(x;x)_k}
 e_d\bigl(\{1,x,x^2,\ldots\}\setminus\{x^k\}\bigr).
 \tag{2}
\]

For \(r\ge2\), \(I_r\) is the complete original \(SU(r)\) index. The algebraic endpoint conventions are \(I_0=(1-x)e^{-G}\) and \(I_1=1\). Every fixed scalar/transverse coefficient in the formulas below involves only finitely many terms.

The stable-index coefficient bound used below is imported at its recorded evidence status from [the pinned Fredholm normalization estimate](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/cumulative-fredholm-upper-41.md), equations (6)–(7), and its linked stable-factor proof. No numerical certificate or old proof was rerun.

The earlier [stable-transform note](projected-wrapping-transform.md) remains valid with its stated cumulative localization; it is not promoted to a local lower bound here.

## Cardinal kernel

Define the entire function of a rank-generating variable \(z\)

\[
 F_k(z;x)=
 \frac{(-1)^kx^{k(k+1)/2}}
      {(x;x)_\infty(x;x)_k}
 \frac{(z;x)_\infty}{1-zx^k}.
 \tag{3}
\]

The apparent pole is removable because its denominator is one factor of the numerator. Its Taylor coefficients at \(z=0\) are precisely \(Q_{d,k}\).

For \(0<|x|<1\), direct evaluation gives

\[
 \boxed{\qquad F_k(x^{-j};x)=\delta_{kj}\qquad(j,k\ge0).}
 \tag{4}
\]

For \(j\ne k\), the numerator retains a zero factor. For \(j=k\),

\[
 \prod_{\substack{m\ge0\\m\ne k}}(1-x^{m-k})
 =(-1)^kx^{-k(k+1)/2}(x;x)_k(x;x)_\infty,
\]

which cancels the prefactor exactly.

Euler's product also gives

\[
 \boxed{\qquad
 \sum_{k\ge0}F_k(z;x)=1,
 \qquad
 \sum_{k\ge0}Q_{d,k}(x)=\delta_{d0}.
 \qquad}
 \tag{5}
\]

To prove the first equality initially for \(|z|<1\), expand \((1-zx^k)^{-1}\). The inner sum at power \(z^m\) is

\[
 \sum_{k\ge0}
 \frac{(-1)^kx^{k(k+1)/2+km}}{(x;x)_k}
 =(x^{m+1};x)_\infty
 =\frac{(x;x)_\infty}{(x;x)_m}.
\]

The remaining rank series is \((z;x)_\infty^{-1}\), giving one after multiplication by (3)'s common factor. Normal convergence on compact \(z\) sets extends the identity, and scalar coefficient extraction makes (5) locally finite.

Equation (5) applies to any scalar-nonnegative rank sequence \(J_r\), through the same triangular construction. Thus

\[
 \sum_{k\ge0}\sum_{d=0}^{N}Q_{d,k}J_{N-d}=J_N
 \tag{6}
\]

is an algebraic identity, not a constraint specific to the physical source.

## Symmetry and complete rank-stable cancellation

The symmetry of the two integer labels is explicit. Select \(j\) of the \(d\) letters in the elementary symmetric factor from \(1,x,\ldots,x^{k-1}\), and the remaining \(d-j\) from \(x^{k+1},x^{k+2},\ldots\). The finite \(q\)-binomial formula and Euler's elementary sum yield

\[
 \boxed{
 Q_{d,k}(x)=
 \frac{(-1)^{d+k}}{(x;x)_\infty}
 \sum_{j=0}^{\min(d,k)}
 \frac{
 x^{\binom{d+k-j+1}{2}+\binom j2}
 }{
 (x;x)_j(x;x)_{d-j}(x;x)_{k-j}
 }.}
 \tag{7}
\]

In particular,

\[
 \boxed{\qquad
 Q_{d,k}=Q_{k,d},
 \qquad
 \sum_{d\ge0}Q_{d,k}=\delta_{k0}.
 \qquad}
 \tag{8}
\]

The second equality is the first, followed by (5). Each summand of (7), after removing its common sign, has nonnegative scalar coefficients. Its lowest degree is attained uniquely at \(j=\min(d,k)\), reproducing the sharp transport degree

\[
 E(d,k)=\frac{d^2+k^2+|d-k|}{2}.
 \tag{9}
\]

For any rank-independent complete source \(S\) and any \(k\ge1\), (8) therefore gives

\[
 \boxed{
 \sum_{d=0}^{N}Q_{d,k}S
 =-S\sum_{d>N}Q_{d,k}.}
 \tag{10}
\]

The right side starts at scalar degree at least \(E(N+1,k)\), plus the source's own scalar valuation. This is an exact cancellation of the whole finite-rank stable block. It is stronger than bounding its separate rank terms.

## Stable physical source

Let

\[
 I_\infty=
 \operatorname{PE}[-f]\prod_{m\ge1}(1-f_m)^{-1}
\]

be the complete stable \(SU\) index in the original chamber, and put

\[
 \Delta_r=I_r-I_\infty
 \qquad(r\ge0).
 \tag{11}
\]

This subtraction retains all physical species and the full singlet factor; it is not a scalar-only vacuum approximation.

Let \(\mathcal K_N\subseteq\{1,\ldots,\lfloor CN\rfloor\}\) be any complete nonzero wrapping selection, including a middle interval with both endpoints proportional to \(N\). Equations (1) and (10) give

\[
 \boxed{
 \mathcal M_{N,\mathcal K}
 :=\sum_{k\in\mathcal K_N}\widetilde{\mathcal G}_{N,k}
 =
 \sum_{k\in\mathcal K_N}\sum_{d=0}^{N}
 Q_{d,k}\Delta_{N-d}
 +\mathcal S_{N,\mathcal K},}
 \tag{12}
\]
\[
 \mathcal S_{N,\mathcal K}
 =-I_\infty
 \sum_{k\in\mathcal K_N}\sum_{d>N}Q_{d,k}.
 \tag{13}
\]

The sign and correlation of the double defect sum in (12) are retained. It has not been replaced by a sum of absolute lower-rank indices.

If \(K_N=\min\mathcal K_N\), the scalar onset of (13) is at least \(E(N+1,K_N)\). Thus it vanishes identically in any physical scalar prefix below that threshold. For \(K_N/N\to\kappa_->0\), the threshold is

\[
 E(N+1,K_N)/N^2\longrightarrow(1+\kappa_-^2)/2.
 \tag{14}
\]

The result below also controls the boundary correction when that threshold lies inside the requested prefix.

## Zero pressure of the stable correction

Use the positive physical grading

\[
 h(a)=2(a_1+a_2+a_3)+3a_4.
\]

On the support cone, \(h(a)\ge2a_1\). The pinned stable-factor estimate gives

\[
 \|I_\infty\|_{h\le J}
 \le
 \exp\!\left[
 \frac\pi3\sqrt{13J}
 +\left(1+\frac{2\zeta(3)}3\right)(J+1)^{2/3}
 +\frac{\pi^2}{9}(J+1)^{1/3}
 \right].
 \tag{15}
\]

The kernel prefix bound proved in the preceding batch is

\[
 \sum_{a=0}^{A}|[x^a]Q_{d,k}|
 \le(A+1)^3e^{9\sqrt{A+1}},
 \tag{16}
\]

uniformly in \(d,k\). At physical height \(J\), the support (9) permits only \(d,k\le\sqrt J+1\). Equations (13), (15), and (16) consequently imply, for every fixed \(L\),

\[
 \boxed{
 \log\left(1+
       \|\mathcal S_{N,\mathcal K}\|_{h\le LN^2}\right)
 =O_L(N^{4/3}+N+\log(N+1))
 =o(N^2).}
 \tag{17}
\]

This estimate concerns the complete signed stable correction. The upper bound uses its exact boundary expression after the rank-stable cancellation has been performed.

It also controls the entire four-charge Gaussian norm at any fixed center and positive strength. Indeed, the same proof for arbitrary \(J\) bounds the coefficient mass by a polynomial factor times \(\exp[O((J+1)^{2/3})]\). For any fixed \(\epsilon>0\), this is at most \(C_\epsilon\operatorname{poly}(N)e^{\epsilon h(a)}\). Completing the square in the Gaussian gives an upper normalized logarithm at most

\[
 \max\left\{0,\,
 \epsilon h(\alpha)
 +\frac{\epsilon^2|(2,2,2,3)|_2^2}{4\kappa}\right\}.
\]

Take the rank limit first and then \(\epsilon\downarrow0\). Therefore

\[
 \boxed{
 \lim_{N\to\infty}\frac1{N^2}
 \log\left(1+
   \|\mathcal S_{N,\mathcal K}\|_{\kappa,\alpha}\right)=0
 \qquad(\kappa>0).}
 \tag{18}
\]

The stable correction can thus be omitted from (12) without changing either original local rate of that middle array, or either of its fixed-strength added-one Gaussian pressures. This does not identify those rates with the full index's rates; the complementary wrapping bands must still be assembled.

## Sharp physical filtration

There is also a simple exact filtration for every nonzero projected wrapping term. Every physical monomial in \(h_m\) has grading at least \(2m\). At symmetric-function degree \(D\), the diagonal trace \(a_\lambda\) therefore starts at physical grading \(2D\), and \(D\ge\ell(\lambda)\).

The scalar shift of a projected term at length \(\ell\le N\) is \(k(N-\ell)+k(k+1)/2\). For \(k\ge1\), all its monomials consequently have

\[
 h\ge
 2k(N-\ell)+k(k+1)+2\ell
 \ge2N+k(k+1).
\]

Hence

\[
 \boxed{\qquad
 \widetilde{\mathcal G}_{N,k}
 =O_h\bigl(2N+k(k+1)\bigr)
 \qquad(k\ge1).
 \qquad}
 \tag{19}
\]

The bound is sharp for the actual physical source. On the exact two-scalar coefficient slice \(v^0p^0\), the length-\(N\) column gives

\[
 [x^{k(k+1)/2}u^Nv^0p^0]
 \widetilde{\mathcal G}_{N,k}=(-1)^k.
 \tag{20}
\]

At this scalar degree no shorter length contributes, and the retained \(SU(N)\) factor has constant contribution one to this coefficient. Thus the physical filtration is an exact signed statement, not a brane-charge heuristic. At the benchmark, the scalar cutoff remains stronger than (19); no new benchmark pressure gap is claimed from this filtration.

## Full-index self-dependence

The zero-wrapping term is explicitly

\[
 \widetilde{\mathcal G}_{N,0}
 =
 \frac{1}{(x;x)_\infty}I_N
 +\sum_{d=1}^{N}
 \frac{(-1)^dx^{d(d+1)/2}}
      {(x;x)_\infty(x;x)_d}I_{N-d}.
 \tag{21}
\]

Its first multiplier has constant coefficient one. In a proposed full-index recursion, that term already contains the unknown coefficient \(c_N(a)\). Summing the other wrapping kernels cancels the extra multipliers exactly by (5), returning \(I_N=I_N\).

For a nonzero middle band, the self-rank defect \(\Delta_N\) in (12) is sampled only after a positive scalar shift. That is useful locality, but it is not a closed bootstrap: the middle array is one part of the full decomposition, and its omitted \(k=0\) part still contains the same full index. A pressure estimate for the middle defect sum or a separate source estimate for the zero-wrapping trace is required before the relation can constrain the full entropy.

The exact unresolved object after (17)–(18) is

\[
 \boxed{
 \sum_{k\in\mathcal K_N}\sum_{d=0}^{N}
 Q_{d,k}(x)
 \left[
 I_{N-d}(x,u,v,p)
 -\operatorname{PE}[-f]\prod_{m\ge1}(1-f_m)^{-1}
 \right].}
 \tag{22}
\]

Equivalently, one may retain its full projected Hall–Littlewood source trace before applying (1). The source-dependent Green/Kostka work of the fifth-root group addresses that additional information; the universal interpolation identity does not supply it.

The previous edge/facet theorem is unchanged. No fourth-batch bound for the remaining middle pressure, new entropy equality region, benchmark lower bound, or counterexample is claimed. No numerical experiment or independent-review run was used.
