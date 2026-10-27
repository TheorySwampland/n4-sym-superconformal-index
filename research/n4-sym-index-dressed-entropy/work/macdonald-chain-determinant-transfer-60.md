# Exact chain determinant and signed layer transfer

Batch 60, starting from `7cf92a3`. The full forward-chain integrand, including its internal scalars and complete source, is an explicitly dressed elliptic Cauchy determinant. At an even-chain contact wall, it becomes a product of polynomial-dressed rational Cauchy determinants indexed by height and parity. Conditional connected packets in one such layer are signed sums of Hamiltonian cycles, and their periods admit finite residue transfer with the inherited side indicators.

The determinant identity retains every original chain length and anchor. Its dressing changes when a chain is removed, so it does not turn the full population into principal minors of one fixed matrix. The exact occupancy dependence and the resulting global connected-subset formula are recorded below. The companion [connected-component assembly](macdonald-connected-component-assembly-60.md) places these identities in the actual forward-chain current. No macroscopic coefficient estimate is asserted here.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The only external identity used is the multiplicative Frobenius determinant in [Rosengren–Schlosser, Corollary 4.7](https://www.mat.univie.ac.at/~schlosse/pdf/determinants-new.pdf). No numerical calculation, old rerun, or independent review was used.

## Full chain data

Write \(\theta(x)=\theta(x;q)\), \(Q=(q;q)_\infty\), \(\tau=pt\), and

\[
X_i\quad\text{and}\quad W_i=\tau^{k_i}X_i,
\qquad k_i\in\mathbb N,
\qquad N=\sum_{i=1}^{c}k_i,
\qquad H=\sum_{i<j}k_i k_j.
\tag{1}
\]

The finite-parameter identities in this section hold for arbitrary positive forward-chain lengths. Evenness is imposed only for the later wall decomposition.

Define the chain theta products and their complete product by

\[
Q_i(x)=\prod_{a=1}^{k_i}\theta\left(\frac{px}{\tau^aX_i}\right),
\qquad
P(x)=\prod_{i=1}^{c}Q_i(x).
\tag{2}
\]

The notation \(Q_i\) is distinct from the scalar \(Q=(q;q)_\infty\). In particular,

\[
Q_i(X_i)=\prod_{a=1}^{k_i}\theta(p\tau^{-a}),
\qquad
Q_i(W_i)=\prod_{a=0}^{k_i-1}\theta(p\tau^a).
\tag{3}
\]

These self-products are independent of the anchor, but depend on its original chain length. The exact internal scalar is

\[
G_{k_i}
=-Q^2p^{k_i^2}\tau^{-(3k_i^2-k_i)/2}
\frac{Q_i(W_i)}{\theta(\tau^{k_i})Q_i(X_i)}.
\tag{4}
\]

## Color dressing

For \(v=X_i/X_j\), the exact complete pair bath is

\[
\begin{aligned}
B_{k_i,k_j}(v)
={}&t^{-2k_i k_j}
\frac{\theta(v)\theta(\tau^{k_i-k_j}v)}
{\theta(\tau^{-k_j}v)\theta(\tau^{k_i}v)}\\
&\times\prod_{a=1}^{k_j}
\frac{\theta(p\tau^{k_i-a}v)}{\theta(p\tau^{-a}v)}
\prod_{a=1}^{k_j}
\frac{\theta(\tau^{1-a}v/p)}{\theta(\tau^{k_i+1-a}v/p)}.
\end{aligned}
\tag{5}
\]

The first color product is \(Q_j(W_i)/Q_j(X_i)\). Using \(\theta(x)=-x\theta(x^{-1})\), the second is

\[
\tau^{-k_i k_j}
\prod_{a=0}^{k_j-1}
\frac{\theta(p\tau^aX_j/X_i)}
{\theta(p\tau^{a-k_i}X_j/X_i)}
=\tau^{-k_i k_j}\frac{Q_i(W_j)}{Q_i(X_j)}.
\tag{6}
\]

The last equality is an exact cancellation of finite exponent intervals. It holds whether \(k_i\) is larger or smaller than \(k_j\).

Set

\[
E_{ij}
=\frac{\theta(X_i/X_j)\theta(W_i/W_j)}
{\theta(X_i/W_j)\theta(W_i/X_j)}.
\tag{7}
\]

Then

\[
\boxed{
B_{ij}
=t^{-2k_i k_j}\tau^{-k_i k_j}E_{ij}
\frac{Q_j(W_i)}{Q_j(X_i)}
\frac{Q_i(W_j)}{Q_i(X_j)}.
}
\tag{8}
\]

Multiplying over pairs gives the exact occupancy dressing

\[
\prod_{i<j}B_{ij}
=t^{-2H}\tau^{-H}
\left(\prod_{i<j}E_{ij}\right)
\prod_i\frac{P(W_i)}{P(X_i)}
\prod_i\frac{Q_i(X_i)}{Q_i(W_i)}.
\tag{9}
\]

Both color orientations and the full power \(\tau^{-H}\) are present.

## Elliptic endpoint determinant

For a generic auxiliary parameter \(\lambda\), define

\[
\Phi_\lambda(x)
=\frac{\theta(\lambda x)}{\theta(\lambda)\theta(x)}.
\tag{10}
\]

The cited Frobenius identity, with its variables specialized to \(X_i\) and \(W_j^{-1}\), gives

\[
\boxed{
\prod_{i<j}E_{ij}
=\frac{\theta(\lambda)}{\theta(\lambda\tau^{-N})}
\left(\prod_i\theta(\tau^{-k_i})\right)
\det_{i,j}\Phi_\lambda(X_i/W_j).
}
\tag{11}
\]

To check the orientation factors, the Frobenius numerator for a pair contains
\((X_j/W_j)\theta(X_i/X_j)\theta(W_j/W_i)\).
Inverting its last theta and also \(\theta(X_j/W_i)\) in the full denominator cancels the same factor \(-X_j/W_i\). The remaining pair factor is exactly (7). Also \(\prod_iX_i/W_i=\tau^{-N}\), which fixes the spectral factor in (11).

The pair-normalized bath \(\widehat B_{ij}=p^{-2k_i k_j}B_{ij}\) consequently has the determinant identity

\[
\boxed{
\begin{aligned}
\prod_{i<j}\widehat B_{ij}
={}&\tau^{-3H}
\frac{\theta(\lambda)}{\theta(\lambda\tau^{-N})}
\prod_i\frac{Q_i(X_i)}{Q_i(W_i)}\\
&\times\det_{i,j}
\left[
\theta(\tau^{-k_i})
\frac{P(W_j)}{P(X_i)}\Phi_\lambda(X_i/W_j)
\right].
\end{aligned}
}
\tag{12}
\]

In particular, the formula for a single chain equals one, as a bath should.

Multiplying by the internal scalars (4) cancels every self-product in (12). The identity \(\theta(\tau^{-k_i})=-\tau^{-k_i}\theta(\tau^{k_i})\) cancels the remaining chain denominator and its sign. Since \(\sum_i k_i^2+2H=N^2\), the complete result is

\[
\boxed{
\begin{aligned}
\left(\prod_iG_{k_i}\right)\prod_{i<j}B_{ij}
={}&Q^{2c}p^{N^2}\tau^{-(3N^2+N)/2}
\frac{\theta(\lambda)}{\theta(\lambda\tau^{-N})}\\
&\times\det_{i,j}
\left[
\frac{P(W_j)}{P(X_i)}\Phi_\lambda(X_i/W_j)
\right].
\end{aligned}
}
\tag{13}
\]

This is a pointwise meromorphic identity before any root integration. The auxiliary \(\lambda\)-dependence cancels in the complete right side; its apparent spectral poles are not additional physical poles. One may first use generic \(\lambda\) and then continue the identity.

Multiplying (13) by the full original Ward carrier and integrating over the unchanged inherited root cycle gives the actual current. The original incidence and Weyl normalization remain outside. The complete abelian inverse is divided out once for \(SU\). Thus (13) retains the full source, every normal jet, and the original carrier without a contour replacement.

## Rational wall layer

Now assume all \(k_i\) are even and fix one common-root contact block. Write

\[
X_i=p^{b_i}(-1)^{a_i}e^{\nu(a_i+u_i)}Y,
\qquad \tau=-e^\nu,
\qquad z_i=a_i+u_i,
\qquad w_i=z_i+k_i.
\tag{14}
\]

The integers \(b_i,a_i\) are the actual forest potentials. A fixed root has its displacement set to zero. Group chains into

\[
I_{b,\epsilon}=\{i:b_i=b,\ a_i\equiv\epsilon\pmod2\}.
\tag{15}
\]

Let \(R_{ij}\) be the leading wall value of the normalized bath on the complete scaled tube. Same-height chains of opposite parity have \(R_{ij}=1\). Same-height chains of the same parity have

\[
R_{ij}
=\frac{(z_i-z_j)(w_i-w_j)}{(z_i-w_j)(w_i-z_j)}.
\tag{16}
\]

For adjacent heights, orient the pair with the lower-height chain \(i\) first. Its interaction with an upper chain \(j\) is

\[
R_{ij}
=\prod_{\substack{1\le a\le k_j\\a_j+a\equiv a_i\ (2)}}
\frac{w_i-z_j-a}{z_i-z_j-a}.
\tag{17}
\]

Height separation larger than one gives \(R_{ij}=1\). These statements follow by retaining exactly the zero-height, even-parity theta factors in (5). All other theta classes cancel at leading order. The complete pair is reciprocal under interchange of its two chains, so choosing the lower-height orientation in (17) does not change the original bath.

For each upper layer define the ordinary polynomial

\[
P_{b+1,\epsilon}(z)
=\prod_{j:\,b_j=b+1}
\prod_{\substack{1\le a\le k_j\\a_j+a\equiv\epsilon\ (2)}}
(z-z_j-a).
\tag{18}
\]

Each upper chain contributes exactly \(k_j/2\) roots, with their original spacing and parity. This polynomial is distinct from the theta product \(P\) in (2). For a lower chain \(i\in I_{b,\epsilon}\), the entire adjacent-height factor is

\[
A_i=\frac{P_{b+1,\epsilon}(w_i)}{P_{b+1,\epsilon}(z_i)}.
\tag{19}
\]

For a fixed height and parity, the ordinary Cauchy identity gives

\[
\prod_{i<j\in I_{b,\epsilon}}R_{ij}
=\det_{i,j\in I_{b,\epsilon}}\frac{k_i}{w_j-z_i}.
\tag{20}
\]

Its diagonal entries are one. There is no omitted overall sign: multiplying the usual Cauchy determinant by \(\prod_i(z_i-w_i)=\prod_i(-k_i)\) gives exactly (16).

Thus the complete rational wall interaction is

\[
\boxed{
R_{\rm wall}
=\prod_{b,\epsilon}\det D_{b,\epsilon},
\qquad
(D_{b,\epsilon})_{ij}
=\frac{k_iP_{b+1,\epsilon}(w_j)}
{P_{b+1,\epsilon}(z_i)(w_j-z_i)}.
}
\tag{21}
\]

Empty determinants equal one. Pairs belonging to distinct surviving contact components have leading value one on separated roots; (21) is applied independently to each common-root block.

## Conditional connected packet

Fix an upper occupancy and hence fix a polynomial \(P\) in (18). Consider one lower height/parity layer \(L\), with matrix \(D\) from (21). Work in commuting nilpotent labels \(\eta_i^2=0\). Then

\[
Z_L(\boldsymbol\eta\mid P)
=\det(I+\operatorname{diag}(\boldsymbol\eta)D)
=\sum_{S\subseteq L}\eta_S
\left(\prod_{i\in S}A_i\right)
\prod_{i<j\in S}R_{ij}.
\tag{22}
\]

The logarithm is a finite polynomial. For every nonempty \(S\subseteq L\), its coefficient has two exact forms:

\[
\boxed{
\begin{aligned}
[\eta_S]\log Z_L
&=\left(\prod_{i\in S}A_i\right)
\sum_{G\text{ connected on }S}\prod_{\{i,j\}\in E(G)}(R_{ij}-1)\\
&=(-1)^{|S|-1}
\sum_{\pi\text{ a directed cycle on }S}
\prod_{i\in S}D_{i,\pi(i)}.
\end{aligned}
}
\tag{23}
\]

For a singleton, the connected graph sum is one and the cycle product is \(D_{ii}=A_i\). For larger sets, the second equality follows from the finite trace expansion of \(\log\det\); the cycle length cancels the number of choices of its starting point. Formula (23) replaces all connected edge graphs in a fixed layer by signed directed Hamiltonian cycles before any norm is taken.

The polynomial dressing is also a finite-rank modification of the Cauchy matrix:

\[
\frac{k_iP(w_j)}{P(z_i)(w_j-z_i)}
=\frac{k_i}{w_j-z_i}
+\frac{k_i}{P(z_i)}\frac{P(w_j)-P(z_i)}{w_j-z_i}.
\tag{24}
\]

The second matrix has rank at most \(\deg P\), because its divided difference is a polynomial of degree at most \(\deg P-1\) in either endpoint. No estimate on that rank as the population grows is inferred here.

## Changing upper occupancy

For an upper chain \(j\), let its contribution to (18) be \(P_{j,\epsilon}\). Adding that chain changes every entry of the lower matrix by

\[
\boxed{
D^{U\cup\{j\}}
=\operatorname{diag}\left(P_{j,\epsilon}(z_i)^{-1}\right)
D^U
\operatorname{diag}\left(P_{j,\epsilon}(w_i)\right).
}
\tag{25}
\]

Consequently a lower principal minor on \(S\) changes by \(\prod_{i\in S}R_{ij}\). Ordinary deletion of row and column \(j\) from one fixed global matrix would leave the lower entries unchanged, and would miss this factor. At finite normal parameter, the global theta product \(P_S\), total length \(N_S\), and spectral scalar in (12) likewise change with the selected occupancy.

This is the precise obstruction to interpreting the entire chain population as ordinary principal minors of a fixed dressed kernel. It does not invalidate the conditional identity (23).

There is nevertheless an exact finite transfer over height occupancies. For sets \(S_b\) in each height, form the upper polynomial from \(S_{b+1}\), and set

\[
T_b(S_b,S_{b+1})
=\eta_{S_b}\prod_{\epsilon=0}^1
\det D_{b,\epsilon}^{S_{b+1}}[S_b\cap I_{b,\epsilon}].
\tag{26}
\]

With an empty upper boundary, the full subset polynomial is

\[
\boxed{
Z(\boldsymbol\eta)
=\sum_{(S_b)}\prod_bT_b(S_b,S_{b+1})
=\sum_S\eta_S\prod_{i<j\in S}R_{ij}.
}
\tag{27}
\]

This is a finite nearest-height transfer with determinant-valued entries. Its state space is the actual upper occupancy; its size need not stay bounded.

## Full connected-subset identity

The same nilpotent construction is valid before the wall. Define

\[
Z_h(\boldsymbol\eta)
=\sum_S\eta_S\prod_{i<j\in S}\widehat B_{ij},
\tag{28}
\]

where every subset moment is evaluated by (12) with its own \(P_S,N_S,H_S\). For a nonempty labeled block \(B\),

\[
\boxed{
\begin{aligned}
[\eta_B]\log Z_h
&=\sum_{G\text{ connected on }B}
\prod_{\{i,j\}\in E(G)}(\widehat B_{ij}-1)\\
&=\sum_{\pi\in\Pi(B)}
(-1)^{|\pi|-1}(|\pi|-1)!
\prod_{A\in\pi}\left(\prod_{i<j\in A}\widehat B_{ij}\right).
\end{aligned}
}
\tag{29}
\]

Substituting (12) in the last line is an exact signed determinant representation of a giant connected block, with all source and normal dependence present. It is a partition sum of occupancy-dependent determinants, not one unqualified global \(\log\det\).

Multiplying (29) by the complete original carrier and applying the inherited current is legitimate in the defining chamber before continuation. The companion [connected-component assembly](macdonald-connected-component-assembly-60.md) gives its actual set-partition use and the precise scalarization condition. For the even-chain geometry, the established connected rank valuation permits the normalized functional

\[
h^{1-|B|}\operatorname{CT}_{\Gamma_B}
\left[\bigl([\eta_B]\log Z_h\bigr)F_h\right].
\tag{30}
\]

Equation (30) preserves the common carrier throughout the signed sum. Factoring it into independent block carriers requires an additional exact factorization, not merely the connected-graph identity.

## Inherited contour transfer

Return to a rational wall layer with upper variables frozen. Suppose first that its carrier is a product \(\prod_i g_i(z_i)\). Absorb \(g_i\) into row \(i\) of \(D\). On an inherited product of circles, each directed cycle term in (23) is the cyclic integral of the labeled Cauchy operators

\[
(\mathcal T_i f)(x)
=\oint_{\Gamma_i}
\frac{k_iP(z+k_i)}{P(z)(z+k_i-x)}g_i(z)f(z)
\frac{dz}{2\pi i}.
\tag{31}
\]

Expanding the cycle gives exactly one factor \(k_i g_i(z_i)P(z_i+k_i)/P(z_i)\) per label and one Cauchy denominator per directed edge. No symmetry of the lengths or contours is required. The integrated conditional cumulant is therefore the signed sum of these finite cyclic operator traces. All statements are finite in the nilpotent labels; no analytic infinite Fredholm expansion is invoked.

For simple roots \(\alpha\) of \(P\), with \(g_if\) holomorphic inside the selected contour, the residue theorem gives

\[
\begin{aligned}
(\mathcal T_i f)(x)
={}&\epsilon_i(x-k_i)\,
k_i\frac{P(x)}{P(x-k_i)}g_i(x-k_i)f(x-k_i)\\
&+\sum_{P(\alpha)=0}\epsilon_i(\alpha)
\frac{k_iP(\alpha+k_i)g_i(\alpha)f(\alpha)}
{P'(\alpha)(\alpha+k_i-x)}.
\end{aligned}
\tag{32}
\]

Here \(\epsilon_i\) is the actual winding indicator. Moving poles are separated from the other retained contours, so the indicator is constant along the relevant fiber. Poles of \(f\) add their complete residues. Coincident roots or coincident moving poles are handled by one complete confluent residue, or by meromorphic continuation of the whole formula.

The indicators in (32) are inherited data. They are not set to one. One can use an actual product-contour representation directly, or first apply the exact vertex-circle cycle decomposition and keep its signed incidence coefficients. In either case, unit-contact sides, dependent divisors, and the original cycle are retained.

There is a useful stronger cancellation under a stated extra contour hypothesis. If \(g_if\) is polynomial and the contour encloses every finite pole of (31), polynomial division gives

\[
\boxed{
(\mathcal T_i f)(x)
=k_i\left[
\frac{P(z+k_i)g_i(z)f(z)}{P(z)}
\right]_+\Big|_{z=x-k_i}.
}
\tag{33}
\]

The subscript \(+\) means the polynomial part at infinity. In particular, if \(g_if=1\), the result is exactly \(k_i\), independent of \(P\). Formula (33) follows by writing the rational expression as its polynomial part plus its simple principal parts; the latter cancel between the moving-pole residue and the roots of \(P\). Physical inherited contours need not enclose all these poles, so (33) does not authorize replacing (32).

## Conditional open polynomial transfer

The all-pole identity has a degree-budget consequence under its stated hypothesis. Take \(g_i=1\), let every \(P_i\) have degree at most \(N\), and assume its roots and its shift \(k_i\) have magnitude at most \(CN\). Define the normalized open operator on polynomials of degree at most \(d\) by

\[
\widetilde{\mathcal T}_if(x)
=\left[\frac{P_i(z+k_i)f(z)}{P_i(z)}\right]_+\Big|_{z=x-k_i}.
\tag{34}
\]

Its matrix in the monomial basis is degree-preserving and unitriangular. Indeed, writing \(P_i(z+k_i)/P_i(z)=1+\sum_{s\ge1}a_{i,s}z^{-s}\), the root product gives \(|a_{i,s}|\le(CN^2)^s\). Polynomial division and the shift \(z=x-k_i\) therefore give

\[
\widetilde{\mathcal T}_i x^m
=x^m+\sum_{s=1}^{m}t_{i;m,s}x^{m-s},
\qquad
|t_{i;m,s}|\le\left[C(N+d+1)^2\right]^s.
\tag{35}
\]

For a composition of \(a\le N\) such normalized operators, a final degree drop \(s\) is distributed among the steps in at most \(\binom{a+s-1}{s}\) ways. The total drop never exceeds \(d\). Consequently its polynomial coefficient \(\ell^1\) norm is at most \([C(N+d+1)]^{C(d+1)}\). Restoring the scalar product \(\prod_i k_i\) adds at most \(\exp(CN\log(N+2))\). Thus open transfers with \(d=O(N)\) have \(\exp(O(N\log N))\) cost under this all-pole condition.

This is an open polynomial-transfer statement. It does not replace a physical cyclic trace by a trace on a finite polynomial space. In particular, the contour condition in (33) can depend on the external variable, and its winding indicators must hold at every actual step before this bound is used.

## Original carrier and scope

An exact chain-charge-zero condition is sufficient for scalar transfer. If every original-label monomial surviving the Ward operator has total charge zero on each original chain separately, its restriction is independent of every anchor \(X_i\) for all normal parameters. The full carrier can then be factored out of the chain-center period, including every internal-label normal derivative. There are no remaining confluent center derivatives of that carrier.

Neutrality only on a final merged block is weaker: relative chain charges and their confluent derivatives can remain. A raw paired-alphabet wall value is also insufficient to establish the stronger condition.

More generally, if the complete finite carrier has an exact representation

\[
F_h=\mathcal L\left[\prod_i g_{i,h}(X_i)\right],
\tag{36}
\]

with one common finite coefficient functional \(\mathcal L\), then \(\mathcal L\) may be kept outside the determinant and contour identities. Explicitly, for \(F_0=\sum_{j=0}^{K}a_j(p_1p_{-1})^j\), use

\[
\mathcal L_{F_0}H
=\sum_{j=0}^{K}a_j(j!)^2[\xi^j\eta^j]H,
\qquad
F_0=\mathcal L_{F_0}e^{\xi p_1+\eta p_{-1}}.
\tag{37}
\]

Both source degrees can be truncated finitely before applying the functional. When the exact original Ward history factors over the original chains, as specified in the companion assembly, it acts on the chain exponential factors inside the same common \(\mathcal L_{F_0}\). This gives (36) without assigning an absolute norm to the polynomial coefficients \(a_j\). Their original normalization, threshold, and mark remain in that signed functional.

The finite-parameter formula (13), rational layer formula (21), conditional connected cycle formula (23), global signed block formula (29), and inherited transfer (32) are exact algebraic reductions. They do not yet bound a macroscopic connected packet. The remaining issue is to control the occupancy-dependent dressing and the signed transfer with the actual indicators and full carrier; replacing them by independent positive weights would lose the cancellations these formulas retain.
