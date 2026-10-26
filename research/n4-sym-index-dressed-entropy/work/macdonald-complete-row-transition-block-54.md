# Complete row transition block

Date: 2026-10-27. Batch 54, from c04434d. The Hall–Littlewood transition carrier can be summed over every one-row input partition, of arbitrary size, and every output partition. This entire sector becomes a finite sum of \(N\) rational terms. Its off-diagonal part retains all normal deformation orders and has logarithmic coefficient cost \(O(N\log N)\) in the original quadratic nome window, including the physical special-unitary scalar and scalar-residue weights.

The input family here is \(\lambda=(r)\) for all \(r\ge1\); the output family is every partition \(\mu\vdash r\) with at most \(N\) rows. No bound on \(r\) or on the normal deficit is imposed before summation. The complete physical source and arbitrary first-mode filter still require the multiplication carrier described below. They are not covered by the block estimate.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This is an analytic deduction, with no numerical computation, scan, old rerun, or independent review. The companion [diagonal normal block](macdonald-diagonal-normal-block-54.md) controls all diagonal transitions; the off-diagonal sector proved here is disjoint from that result.

## Transition from an arbitrary row

Use the [deformed Euler functional and its Hall–Littlewood carrier](macdonald-covariant-euler-rank-reduction-53.md):

\[
\mathcal K_N[1](x,y;\theta)
=\sum_{\ell(\lambda)\le N}y^{|\lambda|}b_\lambda(\theta)
\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
\frac{T_{\lambda\mu}(\theta,x)^2}
{b_\mu(x)(x;x)_{N-\ell(\mu)}}.
\tag{1}
\]

Here \(P_\lambda(U;\theta)=\sum_\mu T_{\lambda\mu}(\theta,x)P_\mu(U;x)\), and

\[
n(\mu)=\sum_{i\ge1}(i-1)\mu_i,\qquad
b_\mu(x)=\prod_{a\ge1}(x;x)_{m_a(\mu)}.
\tag{2}
\]

The Hall–Littlewood principal specialization and Cauchy identity, as given in [Macdonald, Chapter III, §4, Example 3](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf), imply

\[
Q_\mu\!\left[\frac{1-\theta}{1-x};x\right]
=x^{n(\mu)}
\prod_{i=1}^{\ell(\mu)}(1-\theta x^{1-i}).
\tag{3}
\]

The plethystic bracket in (3) means \(p_j\mapsto(1-\theta^j)/(1-x^j)\). For clarity, the exponent is \(1-i\): at \(\theta=x^a\), the product is \(\prod_i(1-x^{a-i+1})\), the finite principal specialization.

Since \(Q_{(r)}(U;\theta)=(1-\theta)P_{(r)}(U;\theta)\), applying the Cauchy identity with the alphabet in (3) gives the exact transition

\[
\boxed{
T_{(r),\mu}(\theta,x)
=x^{n(\mu)}
\prod_{i=2}^{\ell(\mu)}(1-\theta x^{1-i}),
\qquad \mu\vdash r.
}
\tag{4}
\]

This formula includes outputs of arbitrary length. At \(\ell(\mu)=1\), it is one; every other transition contains the factor \(x-\theta\).

Define the complete row input sector of (1) by

\[
\mathcal Q_N(x,y;\theta)
=\sum_{r\ge1}y^r(1-\theta)
\sum_{\substack{\mu\vdash r\\\ell(\mu)\le N}}
\frac{T_{(r),\mu}(\theta,x)^2}
{b_\mu(x)(x;x)_{N-\ell(\mu)}}.
\tag{5}
\]

Initially these formulas hold coefficientwise in \(y\). The finite rational expression below determines the continuation of the whole sector.

## Sum over every output shape

For \(\ell\ge1\), the weighted length sum is

\[
\boxed{
\sum_{\ell(\mu)=\ell}
\frac{x^{2n(\mu)}y^{|\mu|}}{b_\mu(x)}
=\frac{y^\ell x^{\ell(\ell-1)}}
{(x;x)_\ell(y;x)_\ell}.
}
\tag{6}
\]

One proof keeps the finite-rank normalization explicit. Cauchy specialization on the alphabets
\((1,x,x^2,\ldots)\) and \((1,x,\ldots,x^{\ell-1})\) gives

\[
\sum_{\ell(\nu)\le\ell}
\frac{x^{2n(\nu)}y^{|\nu|}}
{b_\nu(x)(x;x)_{\ell-\ell(\nu)}}
=\frac1{(x;x)_\ell(y;x)_\ell}.
\tag{7}
\]

Now write \(\mu=\nu+(1^\ell)\), allowing zero parts in \(\nu\). Then

\[
|\mu|=|\nu|+\ell,\qquad
n(\mu)=n(\nu)+\binom\ell2,\qquad
b_\mu(x)=b_\nu(x)(x;x)_{\ell-\ell(\nu)}.
\tag{8}
\]

Substitution proves (6).

Insert (4) and (6) into (5). The power \(x^{\ell(\ell-1)}\) cancels the inverse powers from the transition product. The result is

\[
\boxed{
\mathcal Q_N(x,y;\theta)
=(1-\theta)\sum_{\ell=1}^{N}
\frac{y^\ell\displaystyle\prod_{i=1}^{\ell-1}(x^i-\theta)^2}
{(x;x)_{N-\ell}(x;x)_\ell(y;x)_\ell}.
}
\tag{9}
\]

Thus all row sizes and all output shapes have been completed before taking any absolute value. There are exactly \(N\) displayed summands.

The \(\ell=1\) summand is precisely the diagonal row sector:

\[
\mathcal Q_N^{\rm diag}
=\frac{(1-\theta)y}
{(1-x)(1-y)(x;x)_{N-1}}.
\tag{10}
\]

Consequently

\[
\mathcal Q_N^{\rm off}
=\sum_{\ell=2}^{N}\text{the \(\ell\)-th summand of (9)}
\tag{11}
\]

is the complete off-diagonal transition contribution from every one-row input. It contains the example \((2)\to(1,1)\), all larger outputs, and all higher deformation coefficients.

## Physical rational form

Put

\[
x=-s,\qquad y=x/p,\qquad
\theta=x^{-1},\qquad h=1-s^2=1-x^2.
\tag{12}
\]

For the numerator in (9),

\[
\prod_{i=1}^{\ell-1}(x^i-x^{-1})^2
=x^{-2(\ell-1)}
\left[\frac{(x;x)_\ell}{1-x}\right]^2.
\tag{13}
\]

Also,

\[
\frac{y^\ell}{(y;x)_\ell}
=\frac{(-1)^\ell x^{-\ell(\ell-1)/2}}
{\prod_{j=1}^{\ell}(1-px^{-j})}.
\tag{14}
\]

Equation (14) is an algebraic inversion of scalar factors after (9) has been obtained in the defining chamber. Every negative nome power cancels. With

\[
A_\ell=\frac{\ell^2+3\ell-2}{2},
\tag{15}
\]

the complete physical row sector is

\[
\boxed{
\mathcal Q_N^{\rm phys}(s,p)
=\sum_{\ell=1}^{N}
\frac{(-1)^{\ell+1}x^{-A_\ell}(x;x)_\ell}
{(1-x)(x;x)_{N-\ell}
\prod_{j=1}^{\ell}(1-px^{-j})},
\qquad x=-s.
}
\tag{16}
\]

The sum restricted to \(\ell\ge2\) gives \(\mathcal Q_N^{\rm off,phys}\).

For example, the entire output-length-two contribution is

\[
-\frac{x^{-4}(1-x^2)}
{(x;x)_{N-2}(1-p/x)(1-p/x^2)}.
\tag{17}
\]

This is already the sum over every row size and every two-row output, not a single partition term.

## Normal filtration and coefficient bound

Let \(N=2m\). At generic \(p\), the exact normal valuation of the \(\ell\)-th term in (16) is

\[
\operatorname{ord}_{h=0}
=\left\lfloor\frac\ell2\right\rfloor
-\left\lfloor\frac{N-\ell}{2}\right\rfloor
=\ell-m.
\tag{18}
\]

The factor \(1-x\) is nonzero at \(x=-1\), and the positive-nome factors introduce no additional generic normal pole. Thus a pole of order \(m-d\) can receive a contribution only from \(\ell\le d\). In particular, the off-diagonal row sector begins at deficit two. Formula (16) retains every \(\ell\), including all regular jets.

Each term has at most \(N+1\) denominator factors in total. Its numerator coefficient norm is at most \(2^\ell\), its fixed \(s\)-exponent has magnitude \(O(N^2)\), and its fixed nome shift is zero.

For a positive nome coefficient \(p^q\), write

\[
\prod_{j=1}^{\ell}(1-px^{-j})^{-1}
=\sum_{q\ge0}p^q
\sum_{\substack{k_1,\ldots,k_\ell\ge0\\\sum_jk_j=q}}
x^{-\sum_jjk_j}.
\tag{19}
\]

The number of allocations through \(q\le Q\) is
\(\binom{Q+\ell}{\ell}\). Their extra \(s\)-exponents have magnitude at most \(NQ\). Thus at a quadratic nome cutoff the exponent can be cubic in \(N\), but the nome cutoff itself remains quadratic.

This cubic exponent causes only a finite-order binomial cost:

\[
[h^t]s^a=(-1)^t\binom{a/2}{t},
\qquad
\left|\binom{a/2}{t}\right|
\le(1+|a|+t)^t.
\tag{20}
\]

After clearing the at most \(m\) zero-nome poles, all normal orders through \(J\) require at most \(J+m\) Taylor coefficients. The normalized factors from \((x;x)_{N-\ell}^{-1}\), and the regular factor \((1-x)^{-1}\), have coefficient cost at most \(\exp(C(N+J)\log(N+J+2))\). This follows from their uniform bounds on \(|h|\le c/(N+1)\). Combining this estimate with (19), (20), and the \(N\) summands proves the bound below.

Define the physical blocks

\[
\begin{aligned}
\mathscr Q_N^U
&=(-p)^{N^2}\mathcal Q_N^{\rm phys},\\
\mathscr Q_N^{SU}
&=(-p)^{N^2-1}a_{\rm phys}(s,p)^{-1}
\mathcal Q_N^{\rm phys},
\qquad
a_{\rm phys}(s,p)=\frac{p-1}{(1+s)(p+s)}.
\end{aligned}
\tag{21}
\]

The same notation with superscript \({\rm off}\) restricts (16) to \(\ell\ge2\). This retains the full physical scalar, rather than its matched Euler value. For every fixed \(L>0\),

\[
\boxed{
P\le LN^2,\quad J\le LN
\quad\Longrightarrow\quad
\sum_{b=-m}^{J}\sum_{|\nu|\le P}
|[p^\nu h^b]\mathscr Q_N^G|
\le \exp\!\bigl(C_LN\log(N+2)\bigr),
\qquad G=U,SU.
}
\tag{22}
\]

The same bound holds for \(\mathscr Q_N^{G,\rm off}\). A conservative cutoff in (19) is \(Q=P+N^2+2\); it includes the physical monomial and the scalar numerator. The only new scalar nome denominator for \(SU(N)\) is \(1-p\).

For scalar charge \(|q_N|\le LN^2\), insert every physical weight

\[
w_j(q_N)=\frac{(q_N/2+1)_{j-1}}{(j-1)!}
\tag{23}
\]

and the common factor \(-(-1)^{q_N}p^{q_N}/2\). Their total variation is \(\exp(O_L(N\log N))\), and their nome translation remains quadratic. Therefore the complete weighted scalar residue of the row sector, or of its off-diagonal part, also satisfies (22).

Together with the companion diagonal theorem, this controls the sum of all diagonal transitions and all off-diagonal transitions whose input has one row. These two pieces have been specified without overlap.

## Retained source and multiplication carrier

The preceding bound uses the identity insertion. It does not replace the original first-mode polynomial or the physical source by one.

For a symmetric polynomial \(A\), define its multiplication coefficients by

\[
A(U)P_\nu(U;x)
=\sum_\mu M_{\nu\mu}^{A}(x)P_\mu(U;x).
\tag{24}
\]

For two such polynomials \(A,B\), the exact row sector with their insertion is

\[
\begin{aligned}
\mathcal Q_N[A(U)B(U^{-1})]
={}&(1-\theta)\sum_{r\ge1}y^r
\sum_{\mu}
\frac{U_{r\mu}^{A}(\theta,x)
U_{r\mu}^{B}(\theta,x)}
{b_\mu(x)(x;x)_{N-\ell(\mu)}},\\
U_{r\mu}^{A}
={}&\sum_{\substack{\nu\vdash r\\\ell(\nu)\le N}}
x^{n(\nu)}
\prod_{i=2}^{\ell(\nu)}(1-\theta x^{1-i})
M_{\nu\mu}^{A}(x).
\end{aligned}
\tag{25}
\]

Homogeneous degrees determine which \(\mu\) occur. A polynomial in \(X=p_1p_{-1}\) is obtained by linear combination with \(A=B=p_1^k\). Each coefficient of the complete source is a finite sum of the analogous power-sum products. At original source degree at most \(D\), these multiplication degrees are at most \(D\), plus the original filter degree; no source cutoff is enlarged.

For completeness, the full source also has a compact plethystic description relative to the \(x\)-Hall–Littlewood pairing. After the legal finite numerator inversion, write the full single-letter function as

\[
\widetilde f_n=x^n+(1-x^n)g_n.
\]

Direct substitution of the complete source from batch 52 gives

\[
\boxed{
g_n=
\frac{-p^{-n}+z^n+(pz)^n-(xz)^n}{1-(xz)^n}.
}
\tag{26}
\]

In particular, the source-free value is \(g_n=-p^{-n}\). Equation (26) retains all four signed geometric letters; it is not a positive majorant. In the established Hall–Littlewood rank trace, it defines the exact operator \(p_n\mapsto g_np_n\), with the physical rank-dependent scalar still outside each fixed-rank coefficient.

What remains is to complete (25), or the equivalent signed operator trace, for the original filter and source before taking absolute values. Formula (9) completes this operation only for the identity multiplication matrix. The other input partitions \(\lambda\) with at least two rows also retain their off-diagonal transitions. The full physical polar current is therefore still unresolved.
