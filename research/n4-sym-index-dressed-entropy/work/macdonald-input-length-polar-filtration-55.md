# Input-length polar filtration with the full source

Date: 2026-10-27. Batch 55, from commit ba62baa. The physical Hall–Littlewood input of length \(\ell\) has pole order at most \(\lfloor(N-\ell)/2\rfloor\), with an arbitrary finite Laurent insertion. The bound survives completion over every input of that length, the original filter, and every coefficient of the complete source. Its pole order is independent of the insertion degree and source cutoff.

In particular, the entire input-length \(N-1\) and \(N\) sectors are holomorphic at the scalar wall. Their complete physical scalar residues vanish, for both gauge groups and all scalar weights. For even \(N=2m\), the coefficient of \(h^{-m+d}\) receives inputs only from lengths \(\ell\le2d\). This is a statement about the actual continued carrier, not merely a formal vanishing for separately fixed partitions.

The note also records exact rectangular-shift and complement closures. They give finite formulas for broader macroscopic input families and an \(\exp(O(N\log N))\) bound for their whole identity-insertion normal jets in quadratic nome windows. No comparable norm for every remaining input or mixed regular jet is claimed.

The [entry](../ENTRY.md) was reread in full, and the style-markdown skill is used. The proof uses the [exact zero-depth cycle operator](macdonald-zero-depth-carrier-bound-46.md), the [highest-current continuation](macdonald-terminating-highest-current-42.md), and the [completed Hall–Littlewood carrier](macdonald-covariant-euler-rank-reduction-53.md). This is an analytic deduction, with no numerical computation, scan, old rerun, or independent review.

## Input and insertion

Write
\[
\mathcal H_{N,x}^{(1)}[G]
=\int_{U(N)}
\frac{G(U)}{\det(1-xA_N(U))}\,dU,
\tag{1}
\]
initially for \(|x|<1\), with its defining-chamber continuation. For a partition \(\lambda\) of length \(\ell\le N\), define the completed input contribution
\[
E_{N,\lambda}[F](x;\theta)
=b_\lambda(\theta)\,
\mathcal H_{N,x}^{(1)}
\left[
F(U)P_\lambda(U;\theta)P_\lambda(U^{-1};\theta)
\right],
\tag{2}
\]
where
\[
b_\lambda(\theta)=\prod_{i\ge1}(\theta;\theta)_{m_i(\lambda)}.
\]
The full deformed Euler carrier is
\[
\mathcal K_N[F](x,y;\theta)
=\sum_{\ell(\lambda)\le N}y^{|\lambda|}
E_{N,\lambda}[F](x;\theta).
\tag{3}
\]
The input index \(\lambda\) is chosen by the \(\theta\)-Cauchy expansion before \(F\) is multiplied. Expanding \(FP_\lambda\) in another Hall–Littlewood basis changes the output indices, not this input index.

Use
\[
x=-s,\qquad \theta=x^{-1}=-s^{-1},\qquad
h=1-s^2,\qquad y=x/p.
\tag{4}
\]
Let
\[
b(\lambda)=\sum_{i\ge1}\left\lfloor\frac{m_i(\lambda)}2\right\rfloor,
\qquad
f_0(\lambda)=\left\lfloor\frac{N-\ell}{2}\right\rfloor.
\tag{5}
\]
The letter \(b(\lambda)\) is a multiplicity count; it is distinct from the polynomial \(b_\lambda(\theta)\).

The insertion \(F\) may be any finite Laurent polynomial in the gauge variables whose coefficients are holomorphic in \(h\) at generic fixed \(p\). There is no degree restriction in the pole-order statement below.

## Divisibility on a deformed paired alphabet

Consider an analytic alphabet containing \(a\) marked near-antipodal pairs
\[
\bigl(u_i(h),-u_i(h)+h v_i(h)\bigr),
\qquad 1\le i\le a,
\tag{6}
\]
and \(N-2a\) other analytic nonzero letters. The centers and other letters may coincide at \(h=0\). Then
\[
\boxed{
P_\lambda(U(h);-s^{-1})
\quad\text{is divisible by}\quad
h^{\max(0,a-b(\lambda)-f_0(\lambda))}.
}
\tag{7}
\]

To prove this, first take distinct generic zeroth-order letters apart from the prescribed antipodal pairing. The finite-variable symmetrization formula is
\[
P_\lambda(U;\theta)
=\frac1{v_\lambda(\theta)}
\sum_{\sigma\in S_N}
\sigma\left[
U^\lambda
\prod_{i<j}\frac{U_i-\theta U_j}{U_i-U_j}
\right],
\tag{8}
\]
with
\[
v_\lambda(\theta)
=\prod_{i\ge0}\frac{(\theta;\theta)_{m_i(\lambda)}}
{(1-\theta)^{m_i(\lambda)}}.
\tag{9}
\]
The zero multiplicity is \(m_0=N-\ell\). At \(\theta=-1\), the normalization in (9) has zero order
\[
b(\lambda)+f_0(\lambda).
\tag{10}
\]
Moreover \(1+\theta=1-s^{-1}\) has a simple zero in \(h\).

In every permutation summand in (8), the two members of each marked pair occur in one numerator factor. Regardless of their order, that factor is \(O(h)\) on (6). Thus the numerator has at least \(a\) such factors. At generic zeroth-order letters, the Vandermonde factors are nonzero. Division by (9) gives order at least \(a-b-f_0\). Polynomiality of \(P_\lambda\) excludes negative orders and proves (7).

This generic-letter argument establishes a polynomial divisibility identity. After substituting (6), every coefficient below the stated power of \(h\) is a polynomial or Laurent polynomial in the centers, deformations, and free letters, and vanishes on a dense open set. It therefore vanishes identically. This extends (7) to coincident centers, repeated letters, and arbitrary analytic \(h\)-dependent deformations. The same argument applies to \(U(h)^{-1}\), which again has near-antipodal marked pairs.

Consequently the full input factor in (2), restricted to (6), is divisible by
\[
\boxed{
h^{\,b(\lambda)+2\max(0,a-b(\lambda)-f_0(\lambda))}.
}
\tag{11}
\]
Multiplication by any allowed \(F\) preserves this divisibility. Its Laurent degree and coefficient size do not enter (11).

## Uniform pole order for a fixed input

Apply the exact Cauchy permutation expansion of the one-boson functional (1). For each even permutation cycle, the established operator identity is
\[
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^{|C|}}+\mathcal H_C(s),
\tag{12}
\]
where \(\mathcal D_C\) is alternating-cycle evaluation followed by a center constant term, and \(\mathcal H_C\) is holomorphic at \(h=0\) on every finite Laurent insertion. Odd cycles are holomorphic.

Choose \(a\) singular even cycles in this split. Their scalar denominators have total pole order \(a\). The alternating evaluation contains at least one marked antipodal pair per chosen cycle; a longer cycle may repeat its center. The repeated-center extension of (7) applies. Equivalently, a residue representation with geometric \(x\)-strings gives near-antipodal pairs of the form (6), so the same bound applies before imposing an exactly paired alphabet.

By (11), the insertion after the chosen evaluation has zero order at least
\[
b+2\max(0,a-b-f_0).
\]
The remaining holomorphic cycle operators preserve this common \(h\)-factor. Hence the pole order of this term is at most
\[
a-b-2\max(0,a-b-f_0)\le f_0.
\tag{13}
\]
For \(a\le b+f_0\), the left side is \(a-b\le f_0\); for \(a>b+f_0\), it is \(2f_0-a+b<f_0\).

Summing the finite cycle decomposition proves
\[
\boxed{
\operatorname{pole}_{h=0}
E_{N,\lambda}[F](-s;-s^{-1})
\le
\left\lfloor\frac{N-\ell(\lambda)}2\right\rfloor.
}
\tag{14}
\]
This pole-order bound is uniform in the size and shape of \(\lambda\), in the Laurent degree of \(F\), and in the source cutoff used to produce \(F\). It is not a uniform bound on coefficient magnitudes.

## Completion at fixed input length

Define the full length sector
\[
\mathcal K_{N,\ell}[F](x,y;\theta)
=\sum_{\ell(\lambda)=\ell}y^{|\lambda|}
E_{N,\lambda}[F](x;\theta).
\tag{15}
\]
The sum over unbounded input size must be completed before the physical continuation. The following construction does so.

Fix an ordered composition \((m_1,\ldots,m_k)\) of \(\ell\), giving the multiplicities of strictly decreasing positive occupied part sizes
\[
a_1>\cdots>a_k\ge1.
\]
The zero multiplicity is fixed at \(N-\ell\). In the two symmetrizers in \(P_\lambda(U;\theta)P_\lambda(U^{-1};\theta)\), fix permutations \(\sigma,\tau\). Both the multiplicity normalization and the rational symmetrizer factors now depend only on this finite data.

Put
\[
M_j=m_1+\cdots+m_j,\qquad
R_j(U)=
\frac{\prod_{i=1}^{M_j}U_{\sigma(i)}}
{\prod_{i=1}^{M_j}U_{\tau(i)}}.
\tag{16}
\]
Writing \(a_j-a_{j+1}\ge1\), with \(a_{k+1}=0\), turns the remaining part-size sum into
\[
\boxed{
\sum_{a_1>\cdots>a_k\ge1}
y^{|\lambda|}U^{\sigma\lambda-\tau\lambda}
=
\prod_{j=1}^k
\frac{y^{M_j}R_j(U)}{1-y^{M_j}R_j(U)}.
}
\tag{17}
\]
Every denominator has strictly positive \(y\)-degree \(M_j\). There are finitely many compositions and permutation pairs, so the fixed-length gauge kernel is rational.

Its apparent Vandermonde and parameter-normalization denominators can be removed before the gauge constant term. Take a common denominator formed from the finitely many factors \(1-y^{M_j}R_j(U)\); its constant term in \(y\) is one. Multiplying the completed kernel by this denominator leaves a finite polynomial in \(y\). Every coefficient, as seen from the original partition series, is a Laurent polynomial in \(U\) and a polynomial in \(\theta\). Thus the apparent extra gauge and \(\theta\)-denominators cancel in this finite numerator.

For a gauge monomial insertion, the one-boson constant term of the resulting expression is rational in its parameters. One way to see this is to expand its finite geometric monomial denominators in the common small-\(x,y\) chamber. The constant-term constraint specifies an affine set of nonnegative integer exponents. Its circulation semigroup has a finite Hilbert basis, and the affine set has finitely many componentwise minimal translates. The same finite-generation generating-function argument used in the [continued-flow proof](macdonald-terminating-highest-current-42.md) therefore gives a rational function. This argument does not require the new gauge monomials in (17) to be ordinary incidence edges.

Now set \(\theta=x^{-1}\). By (14), every coefficient of \(y\) in
\[
h^{\lfloor(N-\ell)/2\rfloor}\mathcal K_{N,\ell}[U^\beta]
\]
is regular at \(h=0\). Since the completed expression is rational, this uniform formal bound excludes a higher generic \(h\)-divisor pole. Indeed, a rational function whose formal \(y\)-expansion lies in \(\mathbb C[[h,y]]\) cannot have a negative valuation along the prime divisor \(h=0\). A finite Laurent shift in \(y\) has no effect on this argument.

The physical substitution \(y=x/p\) is an invertible change of variables near \(x=-1\) at generic \(p\), so it preserves that divisor bound. A general allowed insertion is a finite linear combination of gauge monomials with coefficients holomorphic in \(h\); multiplication by those coefficients cannot increase the pole order. Thus
\[
\boxed{
\operatorname{pole}_{h=0}
\mathcal K_{N,\ell}[F](-s,-s/p;-s^{-1})
\le
\left\lfloor\frac{N-\ell}{2}\right\rfloor.
}
\tag{18}
\]
This is the completed continued length sector, not an assertion obtained by discarding separately formal terms.

## Full physical source and filter

Keep the original finite polynomial \(f(X_N)\), with its original normalization. At every source degree \(d\), the full physical source satisfies
\[
F_d(U;s,p)
=[z^d]\bigl(f(X_N)\mathcal S^G(s,p,z;U)\bigr)
\in \mathbb C(p,s)[U_1^{\pm1},\ldots,U_N^{\pm1}],
\tag{19}
\]
with coefficients holomorphic in \(h\) at fixed generic \(p\). This follows directly by expanding the source denominators only in their original source variable. No source degree or gauge degree is changed in forming (19).

Apply (18) to each \(F_d\). The same pole-order bound holds simultaneously for every finite source cutoff \(D\), including \(D=O(N^2)\), and every finite filter degree. The number and magnitudes of the coefficients may grow with \(D\); the pole order does not. Source/filter multiplication leaves the input length \(\ell\) in (15) unchanged.

Define the physical length sectors by
\[
\begin{aligned}
\mathcal I_{N,\ell}^U[f]
&=(-p)^{N^2}
\mathcal K_{N,\ell}[f(X_N)\mathcal S^U]
(-s,-s/p;-s^{-1}),\\
\mathcal I_{N,\ell}^{SU}[f]
&=(-p)^{N^2-1}a_{\mathrm{phys}}(s,p)^{-1}
\mathcal K_{N,\ell}[f(X_N)\mathcal S^{SU}]
(-s,-s/p;-s^{-1}),
\end{aligned}
\tag{20}
\]
where the full physical scalar is
\[
a_{\mathrm{phys}}^{-1}(s,p)
=\frac{(1+s)(p+s)}{p-1}.
\tag{21}
\]
It has no normal pole. The scalar source correction is retained in \(\mathcal S^{SU}\).

For \(N=2m\), the exact consequences are
\[
\boxed{
[h^{-m+d}z^a]\mathcal I_{N,\ell}^G[f]=0
\quad\text{whenever}\quad
\ell>2d,
\qquad G=U,SU,
}
\tag{22}
\]
and, in particular,
\[
\boxed{
[h^{-j}z^a]\mathcal I_{N,N-1}^G[f]
=
[h^{-j}z^a]\mathcal I_{N,N}^G[f]
=0
\quad(j\ge1,\ a\ge0).
}
\tag{23}
\]
These are rational identities in \(p\). Every signed nome-window norm of these polar coefficients is exactly zero, at quadratic windows or any other finite window.

All physical scalar-residue weights
\[
w_j(q_N)=\frac{(q_N/2+1)_{j-1}}{(j-1)!}
\tag{24}
\]
and their common nome monomial preserve the zero in (23). Hence the input-length \(N-1\) and \(N\) families are absent from the complete scalar residue, with the original source, scalar baseline, filter, and first-mode marks.

## Exact rectangular closure

The length theorem includes far more inputs than the following explicit families, but the closure formulas also provide quantitative regular-jet control for the identity insertion.

The finite-variable identities
\[
P_{\lambda+(c^N)}(U;\theta)
=(\det U)^cP_\lambda(U;\theta),
\tag{25}
\]
and, for \(a=\lambda_1\) and
\(\lambda^\vee=(a-\lambda_N,\ldots,a-\lambda_1)\),
\[
P_{\lambda^\vee}(U;\theta)
=(\det U)^aP_\lambda(U^{-1};\theta)
\tag{26}
\]
follow directly from symmetrization. Their products with the corresponding \(U^{-1}\) polynomial agree pointwise. Thus they preserve any insertion \(F\).

If \(\lambda_N=0\) and \(m_0=N-\ell(\lambda)\), then for \(c\ge1\)
\[
E_{N,\lambda+(c^N)}[F]
=(\theta;\theta)_{m_0}E_{N,\lambda}[F].
\tag{27}
\]
For complements, zero and maximal-part multiplicities are exchanged:
\[
E_{N,\lambda^\vee}[F]
=\frac{(\theta;\theta)_{m_0(\lambda)}}
{(\theta;\theta)_{m_a(\lambda)}}E_{N,\lambda}[F].
\tag{28}
\]

Let \(\mathcal Q_N[F](x,Y;\theta)\) be the complete row sector, with \(Y\) weighting only its row size. Put
\[
Z=y^N,\qquad e_N(\theta)=(\theta;\theta)_{N-1}.
\]
Then the following completed input families have exact formulas:
\[
\boxed{
\begin{aligned}
\mathcal A_N[F]
&=\sum_{r,c\ge1}
y^{r+Nc}E_{N,(r+c,c^{N-1})}[F]
=\frac{e_N(\theta)Z}{1-Z}\mathcal Q_N[F](x,y;\theta),\\
\mathcal B_N[F]
&=\sum_{\substack{r\ge1\\c\ge0}}
y^{(N-1)r+Nc}E_{N,((r+c)^{N-1},c)}[F]\\
&=\frac{e_N(\theta)}{1-\theta}
\frac{1-\theta Z}{1-Z}
\mathcal Q_N[F](x,y^{N-1};\theta),\\
\mathcal C_N[F]
&=\sum_{c\ge1}y^{Nc}E_{N,(c^N)}[F]
=\frac{(\theta;\theta)_N Z}{1-Z}\mathcal H_{N,x}^{(1)}[F].
\end{aligned}
}
\tag{29}
\]
Only the row-size weight changes to \(y^{N-1}\) in the second line. Any external physical parameter dependence of \(F\) remains unchanged. For \(N\ge4\), these three families are disjoint and separate from the original row inputs; rank-two overlaps must be counted only once.

At \(\theta=x^{-1}\),
\[
(\theta;\theta)_r
=(-1)^r x^{-r(r+1)/2}(x;x)_r.
\tag{30}
\]
Thus \(e_N\) has zero order \(m-1\), while \((\theta;\theta)_N\) has zero order \(m\). The row length-one case of (18) gives pole order at most \(m-1\), and the empty-input one-boson functional has pole order at most \(m\). Equation (29) consequently gives full-source regularity of these explicit families as a second derivation of their special cases in (23).

## Whole regular jet for the identity insertion

For \(F=1\), the [completed row formula](macdonald-complete-row-transition-block-54.md) gives, with
\(A_\ell=(\ell^2+3\ell-2)/2\),
\[
\boxed{
\mathcal Q_N[1](x,y^c;x^{-1})
=\sum_{\ell=1}^N
\frac{(-1)^{\ell+1}x^{-A_\ell}(x;x)_\ell}
{(1-x)(x;x)_{N-\ell}
\prod_{j=0}^{\ell-1}(1-p^c x^{-(c+j)})},
\qquad c=1,\ N-1.
}
\tag{31}
\]
The scalar inversion is applied after the row sizes and output shapes have been summed. Its numerator \(Y^\ell\) cancels every negative nome shift.

For \(N=2m\), the \(\ell\)-th term in (31) has normal valuation \(\ell-m\). Multiplication by \(e_N(x^{-1})\) makes the valuation \(\ell-1\ge0\), term by term. With \(z_0=(p/x)^N\), the remaining shift factors are
\[
\frac Z{1-Z}=-\frac1{1-z_0},
\qquad
\frac{1-\theta Z}{1-Z}=\frac{\theta-z_0}{1-z_0}.
\tag{32}
\]
The explicit identity-insertion blocks (29) therefore have \(O(N)\) rational summands, each with \(O(N)\) binomial denominator factors, numerator coefficient norm at most \(\exp(CN)\), and fixed \(s\)-exponent \(O(N^2)\).

Through positive nome degree \(Q\), colored allocations are bounded by
\(\binom{Q+N}{N}\). Their added \(s\)-exponent is at most
\[
\frac{c+N}{c}Q\le(N+1)Q.
\tag{33}
\]
The nome window itself remains quadratic. Normal extraction through \(J=O(N)\) uses exact finite-order binomial coefficients of \(s^\eta=(1-h)^{\eta/2}\); even a cubic \(\eta\) costs only \(\exp(O(N\log N))\). Normalized zero-nome factors have the same bound. The physical scalar (21) adds a fixed number of factors.

Let \(\mathscr A_N^G,\mathscr B_N^G,\mathscr C_N^G\) denote the physical source-free blocks in (29) with \(F=1\), including \((-p)^{M_G}\) and the scalar (21). For every fixed \(L>0\),
\[
\boxed{
P\le LN^2,\quad J\le LN
\quad\Longrightarrow\quad
\sum_{b=0}^{J}\sum_{|\nu|\le P}
\left|[p^\nu h^b]\mathscr T_N^G\right|
\le \exp\!\bigl(C_LN\log(N+2)\bigr),
\quad
\mathscr T\in\{\mathscr A,\mathscr B,\mathscr C\}.
}
\tag{34}
\]
All their negative normal coefficients vanish, including with the full source and filter. Their weighted scalar residues are exactly zero. Equation (34) makes no assertion about the mixed-source regular jets.

The universal input-length filtration leaves all lengths \(\ell\le N-2\) in the lowest polar layer, so it does not evaluate or bound the full physical polar sum. It identifies an exact source-stable restriction on the remaining input, and eliminates every shape of lengths \(N-1\) and \(N\), rather than only rows or selected rectangles. The original entropy assertion remains unresolved.
