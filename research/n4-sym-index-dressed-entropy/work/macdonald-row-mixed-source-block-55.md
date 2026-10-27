# Row mixed source block

Date: 2026-10-27. Batch 55, from ba62baa. The complete one-row input sector of the deformed Hall–Littlewood carrier admits a finite \(O(N^2)\)-term formula after insertion of the actual first-mode observable \(X=p_1p_{-1}\). It sums every input size and every output shape before taking absolute values, retains the whole normal deformation, and has logarithmic coefficient cost \(O(N\log N)\) in a quadratic nome window and through \(O(N)\) regular normal jets. It also evaluates and bounds the complete first transverse-source coefficient of this sector, with the full physical special-unitary scalar and scalar-residue weights.

This advances the identity-insertion [complete row transition block](macdonald-complete-row-transition-block-54.md). The original polynomial filter of quadratic degree and the full source through quadratic degree remain outside the norm theorem. The companion [input-length polar filtration](macdonald-input-length-polar-filtration-55.md) does retain those insertions for a pole-order theorem over all input partitions; that theorem does not supply their coefficient norm.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This note records an analytic derivation, with no numerical scan, old rerun, or independent review.

## Definition of the mixed block

Use the finite-rank Hall–Littlewood pairing from the [deformed Euler carrier](macdonald-covariant-euler-rank-reduction-53.md):

\[
\langle P_\mu,P_\nu\rangle_{N,x}
=\frac{\delta_{\mu\nu}}
{b_\mu(x)(x;x)_{N-\ell(\mu)}},
\qquad
b_\mu(x)=\prod_{a\ge1}(x;x)_{m_a(\mu)}.
\tag{1}
\]

The pairing uses the algebraic inverse alphabet in the second entry. Its extension to complex parameters is bilinear; no Hermitian conjugation is introduced. Write

\[
n(\mu)=\sum_{i\ge1}(i-1)\mu_i,
\qquad [a]_x=1+x+\cdots+x^{a-1},
\qquad [0]_x=0.
\tag{2}
\]

The mixed row block is

\[
\boxed{
\mathcal Q_N^X(x,y;\theta)
=(1-\theta)\sum_{r\ge1}y^r
\langle p_1P_{(r)}(\,\cdot\,;\theta),
p_1P_{(r)}(\,\cdot\,;\theta)\rangle_{N,x}.
}
\tag{3}
\]

It is exactly the contribution of the Cauchy input partitions \(\lambda=(r)\), \(r\ge1\), to \(\mathcal K_N[X]\). The \(X\) insertion acts after the input partition has been selected. In particular, it does not change which Cauchy input family is being summed.

The corresponding identity-insertion block is denoted by \(\mathcal Q_N\), as in batch 54. The row transition formula there is

\[
P_{(r)}(U;\theta)
=\sum_{\substack{\nu\vdash r\\\ell(\nu)\le N}}
x^{n(\nu)}c_{\ell(\nu)}(\theta,x)P_\nu(U;x),
\qquad
c_\ell=\prod_{i=2}^{\ell}(1-\theta x^{1-i}),
\quad c_1=1.
\tag{4}
\]

## Completion of the one-box multiplication

For an output partition \(\mu\vdash r+1\), let \(\ell=\ell(\mu)\), \(m_a=m_a(\mu)\), and

\[
L_a=\sum_{b\ge a}m_b,
\qquad k=\ell-m_1.
\tag{5}
\]

Thus \(k\) is the number of parts of \(\mu\) that are at least two. The one-box Hall–Littlewood Pieri identity says that removing a box from the last part of size \(a\) gives the coefficient \([m_a]_x\) in \(p_1P_\nu\). For that predecessor,

\[
n(\nu)=n(\mu)-(L_a-1).
\tag{6}
\]

Its length remains \(\ell\) when \(a\ge2\), and becomes \(\ell-1\) when \(a=1\). The sum over all positive part sizes telescopes:

\[
\sum_{a\ge1}[m_a]_x x^{1-L_a}
=x^{1-\ell}[\ell]_x,
\qquad
\sum_{a\ge2}[m_a]_x x^{1-L_a}
=x^{1-k}[k]_x.
\tag{7}
\]

Consequently the complete multiplication coefficient for \(\ell\ge2\) is

\[
\boxed{
[P_\mu(U;x)]\,p_1P_{(r)}(U;\theta)
=x^{n(\mu)+1-\ell}c_{\ell-1}(\theta,x)
H_{\ell,k}(\theta,x),
\qquad
H_{\ell,k}=[\ell]_x-\theta x^{1-k}[k]_x.
}
\tag{8}
\]

Indeed, use \(c_\ell=c_{\ell-1}(1-\theta x^{1-\ell})\), apply (7) to the terms with \(a\ge2\), and add the \(a=1\) predecessor. This retains the signed sum over all possible removed boxes before squaring it in the pairing.

The case \(\ell=1\) is separate: \(\mu=(r+1)\), and the coefficient is one. Summing it gives

\[
\mathcal Q_{N,1}^X
=\frac{(1-\theta)y}
{(1-x)(1-y)(x;x)_{N-1}}
=\mathcal Q_N^{\rm diag}.
\tag{9}
\]

The equality to the diagonal row block is a scalar identity. The mixed transition itself changes size from \(r\) to \(r+1\), so its output-length-one contribution is not being called a diagonal transition.

## Sum over every shape

For fixed \((\ell,k)\), write \(\mu=\nu+(1^\ell)\), with \(\nu\) of length exactly \(k\). Then

\[
|\mu|=|\nu|+\ell,
\quad n(\mu)=n(\nu)+\binom\ell2,
\quad b_\mu(x)=b_\nu(x)(x;x)_{\ell-k}.
\tag{10}
\]

The completed length sum proved in batch 54 is

\[
\sum_{\ell(\nu)=k}\frac{x^{2n(\nu)}y^{|\nu|}}{b_\nu(x)}
=\frac{y^kx^{k(k-1)}}{(x;x)_k(y;x)_k},
\tag{11}
\]

with value one at \(k=0\). It follows that

\[
\sum_{\substack{\ell(\mu)=\ell\\m_1(\mu)=\ell-k}}
\frac{y^{|\mu|-1}x^{2n(\mu)}}{b_\mu(x)}
=\frac{y^{\ell+k-1}x^{\ell(\ell-1)+k(k-1)}}
{(x;x)_{\ell-k}(x;x)_k(y;x)_k}.
\tag{12}
\]

Insert (8) and use
\(c_{\ell-1}^2=x^{-(\ell-1)(\ell-2)}\prod_{i=1}^{\ell-2}(x^i-\theta)^2\).
All powers of \(x\) depending quadratically on \(\ell\) cancel from (12). The exact rational answer is

\[
\boxed{
\begin{aligned}
\mathcal Q_N^X(x,y;\theta)
={}&\frac{(1-\theta)y}{(1-x)(1-y)(x;x)_{N-1}}\\
&+(1-\theta)\sum_{\ell=2}^{N}\sum_{k=0}^{\ell}
\frac{y^{\ell+k-1}x^{k(k-1)}
\displaystyle\prod_{i=1}^{\ell-2}(x^i-\theta)^2
H_{\ell,k}(\theta,x)^2}
{(x;x)_{N-\ell}(x;x)_{\ell-k}(x;x)_k(y;x)_k}.
\end{aligned}
}
\tag{13}
\]

The empty product at \(\ell=2\) is one. Every output of length at least two has size at least two, so the original condition \(r\ge1\) introduces no missing boundary term. There are \(1+\sum_{\ell=2}^N(\ell+1)=O(N^2)\) terms, independent of how large the input row becomes. Equation (13) is first proved coefficientwise in \(y\); its finite rational form supplies the continuation of the entire signed sector.

## Physical continuation

Set

\[
x=-s,\qquad y=x/p,\qquad\theta=x^{-1},
\qquad h=1-s^2=1-x^2,
\qquad N=2m.
\tag{14}
\]

The mixed Pieri factor is now a finite Laurent polynomial:

\[
H_{\ell,k}^{\rm phys}(x)
=[\ell]_x-x^{-k}[k]_x.
\tag{15}
\]

Its coefficient norm is at most \(\ell+k\). Keeping this polynomial form avoids adding an artificial denominator \(1-x\). For the scalar factors carrying negative nome powers, the exact inversion is

\[
\frac{y^{\ell+k-1}}{(y;x)_k}
=\frac{(-1)^k p^{1-\ell}
x^{\ell+k-1-k(k+1)/2}}
{\prod_{j=1}^{k}(1-px^{-j})}.
\tag{16}
\]

This is performed after the whole row and shape sum has been completed. It gives

\[
\boxed{
\begin{aligned}
\mathcal Q_N^{X,\rm phys}
={}&\frac{x^{-1}}{(x;x)_{N-1}(1-p/x)}\\
&+(1-x^{-1})\sum_{\ell=2}^N\sum_{k=0}^{\ell}
\frac{(-1)^k p^{1-\ell}x^{\ell-1+\binom{k}{2}}
\displaystyle\prod_{i=1}^{\ell-2}(x^i-x^{-1})^2
\bigl(H_{\ell,k}^{\rm phys}(x)\bigr)^2}
{(x;x)_{N-\ell}(x;x)_{\ell-k}(x;x)_k
\displaystyle\prod_{j=1}^k(1-px^{-j})}.
\end{aligned}
}
\tag{17}
\]

The internal nome translation is \(1-\ell\), of size at most \(N\). Each displayed term has exactly \(N\) zero-nome Pochhammer factors before cancellation and at most \(N\) positive-nome factors. Its numerator coefficient norm is at most \(\exp(CN)\), and its fixed \(s\)-exponents have magnitude \(O(N^2)\). The pole order from the displayed zero-nome denominator is bounded by

\[
\left\lfloor\frac{N-\ell}{2}\right\rfloor
+\left\lfloor\frac{\ell-k}{2}\right\rfloor
+\left\lfloor\frac{k}{2}\right\rfloor\le m.
\tag{18}
\]

No cancellation between the terms of (17) is required for the bound below. The completion that produces these finitely many terms was essential.

## Coefficient bound with the physical scalar

Define

\[
\begin{aligned}
\mathscr Q_N^{X,U}&=(-p)^{N^2}\mathcal Q_N^{X,\rm phys},\\
\mathscr Q_N^{X,SU}&=(-p)^{N^2-1}a_{\rm phys}^{-1}
\mathcal Q_N^{X,\rm phys},
\qquad
a_{\rm phys}(s,p)=\frac{p-1}{(1+s)(p+s)}.
\end{aligned}
\tag{19}
\]

This is the full physical special-unitary scalar, evaluated at \(\theta=1/x\). For every fixed \(L>0\),

\[
\boxed{
P\le LN^2,\quad J\le LN
\quad\Longrightarrow\quad
\sum_{b=-m}^{J}\sum_{|\nu|\le P}
\bigl|[p^\nu h^b]\mathscr Q_N^{X,G}\bigr|
\le\exp\!\bigl(C_LN\log(N+2)\bigr),
\qquad G=U,SU.
}
\tag{20}
\]

Here and below the nome expansion uses the positive-nome factors in (17). To prove (20), for each summand write

\[
\prod_{j=1}^k(1-px^{-j})^{-1}
=\sum_{q\ge0}p^q
\sum_{\substack{a_1,\ldots,a_k\ge0\\\sum_j a_j=q}}
x^{-\sum_j ja_j}.
\tag{21}
\]

Through \(q\le Q\), the number of allocations is \(\binom{Q+k}{k}\). At the conservative cutoff \(Q=P+N^2+N+2=O_L(N^2)\), this has logarithm \(O_L(N\log N)\). The variable \(s\)-exponent can be as large as \(NQ=O_L(N^3)\); the nome cutoff has not been enlarged to that size.

For every monomial,

\[
[h^t]s^a=(-1)^t\binom{a/2}{t},
\qquad
\left|\binom{a/2}{t}\right|
\le(1+|a|+t)^t.
\tag{22}
\]

After clearing the at most \(m\) poles in (18), only \(t\le J+m=O_L(N)\) is needed. Thus even the cubic \(s\)-exponents contribute at most \(\exp(O_L(N\log N))\). Every cleared even factor is a unit obtained from \((1-(1-h)^j)/h\), with \(j\le N/2\); every odd factor is \(1+(1-h)^{j/2}\), with odd \(j\le N\). Their inverse products are bounded by \(C^N\) on \(|h|\le c/(N+1)\), after the constant factors \(j^{-1}\le1\) are discarded. Cauchy coefficient bounds through order \(J+m\) therefore have the same \(\exp(O_L(N\log N))\) cost. The \(O(N^2)\) terms and their numerator norms preserve it. The scalar in (19) adds a bounded-degree numerator and one factor \(1/(1-p)\), which does not change the estimate.

All scalar-residue weights are retained. For scalar charge \(|q_N|\le LN^2\), they are

\[
w_j(q_N)=\frac{(q_N/2+1)_{j-1}}{(j-1)!},
\qquad 1\le j\le m,
\tag{23}
\]

together with the common factor \(-(-1)^{q_N}p^{q_N}/2\). Their total variation is \(\exp(O_L(N\log N))\), and their nome translation remains quadratic. The weighted scalar residue of this mixed block therefore obeys the same bound. Replacing \(X\) by \(X/N^2\) only improves it.

## Complete first source coefficient

The full physical source from [batch 52](macdonald-commuting-euler-normal-obstruction-52.md) is

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),
\qquad
\delta_n=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}
{1-(xz)^n}.
\tag{24}
\]

Here \(\chi_1^U=X\) and \(\chi_1^{SU}=X-1\). Consequently

\[
[z]\mathcal S^U=d_1(x,p)X,
\qquad [z]\mathcal S^{SU}=d_1(x,p)(X-1),
\qquad d_1=(1-x)(1+p)(1-x/p).
\tag{25}
\]

Let \(\mathscr I_{N,\mathrm{row}}^G(z)\) denote the physical source carrier restricted to the original one-row Cauchy inputs, with the identity filter. Then the exact first source coefficient is

\[
\boxed{
\begin{aligned}
[z]\mathscr I_{N,\mathrm{row}}^U
&=(-p)^{N^2}d_1\mathcal Q_N^{X,\rm phys},\\
[z]\mathscr I_{N,\mathrm{row}}^{SU}
&=(-p)^{N^2-1}a_{\rm phys}^{-1}d_1
\bigl(\mathcal Q_N^{X,\rm phys}-\mathcal Q_N^{\rm phys}\bigr).
\end{aligned}
}
\tag{26}
\]

The entire signed coefficient \(d_1\) is kept. Its Laurent coefficient norm is at most eight and its nome shifts have magnitude at most one. Equations (20), (26), and the batch-54 row theorem therefore prove the same \(\exp(C_LN\log N)\) bound for (26), including its whole principal part, \(O(N)\) regular jets, quadratic nome window, and every scalar-residue weight.

This controls source degree one of the completed row sector. It does not replace a quadratic source cutoff by one. The coefficients of \(z^d\) for \(2\le d\le D=O(N^2)\), mixed products with the original signed filter, and the lower-length input sectors beyond one row still require a completed multiplication estimate. The companion filtration proves that sufficiently long input partitions cannot enter a specified pole order even with those insertions, but their absence alone does not bound the remaining short-input carrier.
