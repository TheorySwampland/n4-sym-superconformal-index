# Two long chains and their inherited contact sum

Date: 2026-10-27. Batch 54, starting from c04434d. Two even forward second-color chains have an exact inherited relative-center period consisting of one separating-circle integral and every inside contact. After telescoping the complete cross bath, there are \(2\min(k,l)+2\) generic simple pole families. Each inside contact is normal-holomorphic and vanishes to first order at the antipodal wall. The full crossing sum is retained, including its explicit first normal coefficient.

This is an actual period statement at growing chain lengths. It supplies the contact formula used by the companion [two-chain coefficient bound](macdonald-two-chain-neutral-bound-54.md), including its charge-dependent Ward insertion. It does not identify this family with the complete physical current or bound arbitrary neutral forests.

The [entry](../ENTRY.md) was reread in full, and the current [assembled-filter result](macdonald-compact-fourier-filter-bound-53.md) was read. The style-markdown skill is used. No numerical calculation, old rerun, additional worker, or independent review was used.

## Two-chain form

Set

\[
u=p^2,\qquad \tau=pt=-s,\qquad s=(1-h)^{1/2},
\qquad q=-sz,
\]

\[
k=2K,\qquad l=2L,\qquad N=k+l.
\tag{1}
\]

Relabel the two blocks if necessary so that \(k\ge l\). Swapping them sends \(v\) to \(v^{-1}\), and no insertion is symmetrized. Write \(\theta(a)=\theta(a;q)\), \(Q=(q;q)_\infty\), and

\[
c=\frac{Q^2\theta(p)}{\theta(\tau/p)\theta(\tau)}.
\]

Capture the two labeled chains

\[
Z_i=\tau^iX,\quad 0\le i<k,
\qquad
W_j=\tau^jY,\quad 0\le j<l,
\qquad v=X/Y.
\tag{2}
\]

Their exact internal factors are

\[
G_r=c^rC_r
=-Q^2p^{r^2}\tau^{-(3r^2-r)/2}
\frac{\prod_{d=0}^{r-1}\theta(p\tau^d)}
{\theta(\tau^r)\prod_{d=1}^{r}\theta(p\tau^{-d})},
\qquad r=k,l.
\tag{3}
\]

Let \(F(v;h,p,z)\) be the finite Laurent insertion obtained from the original labeled carrier after (2). Its scalar coefficients may be meromorphic in the fugacities; they are retained throughout. In particular it may be the insertion after the exact Ward-history operator from batch 53 has acted.

The complete cross bath is

\[
B_{k,l}(v)
=\prod_{i=0}^{k-1}\prod_{j=0}^{l-1}w(\tau^{i-j}v).
\]

Telescoping the one-chain endpoint formula gives

\[
\boxed{
\begin{aligned}
B_{k,l}(v)
={}&t^{-2kl}
\frac{\theta(v)\theta(\tau^{k-l}v)}
{\theta(\tau^{-l}v)\theta(\tau^kv)}\\
&\times\prod_{b=1}^{l}
\frac{\theta(p\tau^{k-b}v)}
{\theta(p\tau^{-b}v)}
\prod_{b=1}^{l}
\frac{\theta(\tau^{1-b}v/p)}
{\theta(\tau^{k+1-b}v/p)}.
\end{aligned}
}
\tag{4}
\]

For \(k\ge l\), no numerator and denominator in a color product have overlapping exponent intervals. If one starts with \(k<l\), cancel those intervals or swap the blocks; the surviving count is governed by \(\min(k,l)\).

Up to the original incidence \(\varepsilon\) and Weyl factor \(1/N!\), the actual captured currents are

\[
\boxed{
\mathcal J_{k,l}^U[F]=G_kG_l\Psi_{k,l}[F],
\qquad
\mathcal J_{k,l}^{SU}[F]=c^{-1}G_kG_l\Psi_{k,l}[F],
}
\tag{5}
\]

\[
\Psi_{k,l}[F]
=\operatorname{CT}_{v,\mathrm{phys}}B_{k,l}(v)F(v).
\tag{6}
\]

The abelian inverse in (5) is complete and is applied before any coefficient or normal extraction.

## Generic pole and inherited separator

The pole representatives of (4) are

\[
\boxed{
\begin{aligned}
\alpha_0&=\tau^l,
&\alpha_a&=\tau^a/p,\qquad 1\le a\le l,\\
\beta_0&=\tau^{-k},
&\beta_a&=p\tau^{a-1-k},\qquad 1\le a\le l.
\end{aligned}
}
\tag{7}
\]

Their full families are the \(q^{\mathbb Z}\)-translates. For generic parameters these \(2l+2\) families are distinct and simple in the completed quotient. Several uncanceled original pair factors can meet at a colored location, but their zeros and poles have already been combined in (4); its surviving pole is simple. A finite Laurent insertion adds no gauge pole or derivative at that completed simple residue.

Begin in a defining chamber

\[
0<|\tau|<|p|<1,\qquad
0<|q|\ll|\tau|^{N+1}.
\tag{8}
\]

Every \(\alpha_a\) lies inside the unit circle, and every \(\beta_a\) lies outside it. The two internal chain flags can first be taken with generic nearby root radii. Once they are completed, (4) has no pole in an annulus around \(|v|=1\). Apparent intermediate coincidences between the chains have canceled in that exact quotient. Returning the relative root radius to one therefore crosses no surviving pole. This gives the inherited unit-circle period in (6) directly from the actual captured current.

Let \(\mathscr A=\{\alpha_0,\ldots,\alpha_l,\beta_0,\ldots,\beta_l\}\), and consider

\[
\boxed{
|q|\max_{a\in\mathscr A}|a|
<\min_{a\in\mathscr A}|a|.
}
\tag{9}
\]

Its logarithmic modulus conditions are linear inequalities, so this is a connected logarithmically convex modulus domain. It contains the defining subchamber (8). Choose any \(R\) with

\[
|q|\max_{a\in\mathscr A}|a|
<R<\min_{a\in\mathscr A}|a|.
\tag{10}
\]

The circle \(|v|=R\) contains every \(a q^n\) with \(n\ge1\) and excludes every one with \(n\le0\). In the defining chamber, deforming the physical unit contour to (10) crosses exactly \(\alpha_0,\ldots,\alpha_l\). Hence

\[
\boxed{
\Psi_{k,l}[F]
=\operatorname{CT}_{|v|=R}B_{k,l}(v)F(v)
+r_0F(\tau^l)
+\sum_{a=1}^{l}r_aF(\tau^a/p).
}
\tag{11}
\]

All \(l+1\) contacts are present. The base period is independent of \(R\) within (10), and its analytic germ together with the explicit residue terms continues meromorphically throughout (9). Equation (11) is therefore the continuation of the actual inherited period, not a contour chosen only after wall specialization. Coincident parameter values are interpreted through this complete meromorphic identity.

On the common coefficient contours

\[
|p|=e^{-\beta/M},\qquad |z|=e^{-\gamma/M},
\qquad |h|\le\frac{\eta}{NM},
\qquad \gamma\gg\beta\gg\eta>0,
\tag{12}
\]

all representatives have modulus \(e^{O((\beta+\eta)/M)}\). The fixed choice \(R=e^{-\gamma/(4M)}\) satisfies (10), provided the constants have the displayed separation. Thus the inherited formula is available on the very contours used in the companion norm proof.

## Complete residue formula

Ordinary positive logarithmic residue gives
\(\operatorname{Res}_{v=a}\theta(v/a)^{-1}dv/v=-Q^{-2}\).
The zero-color contact is

\[
\boxed{
\begin{aligned}
r_0={}&-\frac{t^{-2kl}}{Q^2}
\frac{\theta(\tau^l)\theta(\tau^k)}
{\theta(\tau^N)}\\
&\times\prod_{b=1}^{l}
\frac{\theta(p\tau^{N-b})}{\theta(p\tau^{l-b})}
\prod_{b=1}^{l}
\frac{\theta(\tau^{l+1-b}/p)}
{\theta(\tau^{N+1-b}/p)}.
\end{aligned}
}
\tag{13}
\]

For \(1\le a\le l\), define

\[
Z_a=
\frac{\theta(\tau^a/p)\theta(\tau^{k-l+a}/p)}
{\theta(\tau^{a-l}/p)\theta(\tau^{k+a}/p)},
\]

\[
U_a=
\frac{\displaystyle\prod_{b=1}^{l}\theta(\tau^{k+a-b})}
{\displaystyle\prod_{\substack{1\le b\le l\\b\ne a}}
\theta(\tau^{a-b})}
=\theta(\tau^k)
\prod_{\substack{1\le b\le l\\b\ne a}}
\frac{\theta(\tau^{k+a-b})}{\theta(\tau^{a-b})},
\]

\[
V_a=
\prod_{b=1}^{l}
\frac{\theta(\tau^{a+1-b}/p^2)}
{\theta(\tau^{k+a+1-b}/p^2)}.
\tag{14}
\]

Then every colored contact in (11) is exactly

\[
\boxed{r_a=-\frac{t^{-2kl}}{Q^2}\,Z_aU_aV_a.}
\tag{15}
\]

The negative signs in (13) and (15) come from the theta derivative. Every contact occurs with a positive residue-theorem sign in (11), before multiplying by its actual inherited flag incidence.

These formulas keep the full nome \(q=-sz\) and all normal dependence. In particular, neither the source nor the Ward coefficient of a transformed insertion is evaluated at a separate source pole.

## Exact chain join

The contact \(v=\tau^l\) places the first block immediately after the second:

\[
(Y,\tau Y,\ldots,\tau^{l-1}Y,\,
X,\tau X,\ldots,\tau^{k-1}X)
=(Y,\tau Y,\ldots,\tau^{N-1}Y).
\]

The completed internal residue therefore concatenates the two chains. Equivalently, multiplying (3) and (13) and canceling their theta products gives

\[
\boxed{G_kG_l\,r_0=G_N.}
\tag{16}
\]

The carrier is still evaluated with its original labels: the second block precedes the first in this concatenated chain. For a label-dependent Ward insertion, no symmetry replacement is made. Identity (16) includes the ordinary logarithmic residue normalization; separate contour incidences remain those in (5) and (11).

## Normal order of each contact

At the wall, \(\tau=-1\), and

\[
\theta(\tau^{2r};q)
=r h\,Q(0)^2+O(h^2)
\qquad(r\in\mathbb Z\setminus\{0\}),
\tag{17}
\]

where \(q(0)=-z\). Odd powers tend to the nonzero generic value \(\theta(-1;-z)\).

Equation (13) has two even zero factors over one, so \(r_0=O(h)\). In \(U_a\), there are \(L=l/2\) even numerator exponents and \(L-1\) even denominator exponents. The other parity counts agree. The even denominator exponents are nonzero because \(b=a\) has been removed; the numerator exponents are nonzero because \(k\ge l\). After canceling the exact powers of \(h\), \(U_a/h\) is holomorphic at zero.

All factors of \(Z_a,V_a\) are generic normal units. It follows that

\[
\boxed{r_a=O(h),\qquad 0\le a\le l,}
\tag{18}
\]

with a holomorphic quotient by \(h\). The apparent coalescence of many same-parity poles at \(v=\pm1/p\) introduces no negative normal power into an individually completed residue (15). This assertion uses the full quotient before taking its limit, not separate absolute values of the vanishing denominator factors.

The base period in (11) is holomorphic on its separator. At the wall,

\[
B_{k,l}(v)=p^{2kl}.
\]

For a normal-holomorphic finite Laurent insertion \(F\), the actual period therefore satisfies

\[
\boxed{
\Psi_{k,l}[F](0,p,z)
=p^{2kl}\operatorname{CT}_v F(v;0,p,z).
}
\tag{19}
\]

The current (5) has at most a double normal pole; its crossing contribution has at most a simple one. The contacts remain essential for that lower polar coefficient and every later normal jet.

## Physical coefficient chamber

For the original finite carrier and its batch-53 Ward transform, the separator formula also retains the physical Laurent/source expansion. Expand the positive-source theta products first. At any fixed \(z\)-degree, the insertion and those factors have finite negative \(v\)-bandwidth. The zero-source denominator factors of (4) have geometric expansions at \(v=0\), and only finitely many of their terms can contribute to the constant coefficient. The resulting base-period coefficient is a finite Laurent polynomial in \(p\), with the actual Ward coefficients and holomorphic normal coefficients retained. No new \(p\)-annulus expansion is selected by the separator.

For the contacts, first cancel the exact normal zero factors described above. Invert every zero-source denominator containing \(p^{-1}\) or \(p^{-2}\) into a monomial times a factor of the form \(1-p/\tau^d\) or \(1-p^2/\tau^d\). Denominators already containing \(p\) have the corresponding form \(1-p\tau^d\). Their exponents have size \(O(N)\), so every root lies outside the common \(p\)-circle in (12) when \(\beta\gg\eta\). The remaining \(\tau\)-only quotients are holomorphic after their exact \(h\)-cancellation. Fixed-source coefficients of all positive-source factors have finite Laurent bandwidth.

These expansions converge normally on the common \(p,z,v\) contours: \(\gamma\gg\beta\) supplies the required source margins, including those of the \(p^{-2}\) factors. The finite-gauge Ward multipliers are holomorphic for \(|q|<1\) and change no gauge pole or support. The internal factors (3) and the complete abelian quotient have the matched physical expansions used in the paired-chain theorem. Thus coefficient extraction from the entire right side of (11) computes the inherited physical coefficients, with both the base term and every contact retained.

## Summed first contact coefficient

The first contact coefficient has a short exact form. Set \(F_0(v)=F(v;0,p,z)\). For \(a=2c-1\) or \(a=2c\), \(1\le c\le L\), define

\[
A_c=
\frac{\displaystyle\prod_{j=1}^{L}(K+c-j)}
{\displaystyle\prod_{\substack{1\le j\le L\\j\ne c}}(c-j)}.
\tag{20}
\]

Taking the exact limits in (13)--(15) gives

\[
\boxed{
\frac{r_0}{h}\longrightarrow
-p^{2kl}\frac{kl}{2N},
\qquad
\frac{r_{2c-1}}h,\frac{r_{2c}}h
\longrightarrow-p^{2kl}A_c.
}
\tag{21}
\]

The \(p^{-1}\) endpoint quotient and the \(p^{-2}\) quotient tend to one. The remaining even theta zeros supply (20), and their nome factors cancel \(Q^{-2}\).

To sum (20), use

\[
P(x)=\prod_{j=1}^{L}(x+K-j),
\qquad S(x)=\prod_{j=1}^{L}(x-j).
\]

The polynomial \(P-S\) has degree \(L-1\) and leading coefficient \(KL\). Lagrange interpolation at \(1,\ldots,L\) identifies that coefficient with
\(\sum_cP(c)/S'(c)=\sum_cA_c\). Hence \(\sum_cA_c=KL\).

Since the odd colored contact points tend to \(-1/p\) and the even ones to \(1/p\), the entire crossing sum obeys

\[
\boxed{
\begin{aligned}
[h]\left(
r_0F(\tau^l)+\sum_{a=1}^{l}r_aF(\tau^a/p)
\right)
={}&-p^{2kl}
\left[
\frac{kl}{2N}F_0(1)\right.\\
&\left.\hspace{16mm}
+\frac{kl}{4}\{F_0(1/p)+F_0(-1/p)\}
\right].
\end{aligned}
}
\tag{22}
\]

This three-evaluation formula concerns only the first coefficient of the complete contact sum. Higher normal coefficients retain the whole sum (11).

Using \([h^{-1}]G_k=(-1)^{K+1}p^{k^2}/K\) and the corresponding formula for \(G_l\), the contact part of the actual unitary simple pole is consequently

\[
\boxed{
\begin{aligned}
[h^{-1}]
G_kG_l\left(
r_0F(\tau^l)+\sum_{a=1}^{l}r_aF(\tau^a/p)
\right)
={}&(-1)^{N/2+1}p^{N^2}\\
&\times\left[
\frac2N F_0(1)+F_0(1/p)+F_0(-1/p)
\right].
\end{aligned}
}
\tag{23}
\]

For the special-unitary contact contribution, divide this expression by \(c(0,p,z)\), as follows from applying the complete quotient first. Formula (23) does not include the simple-pole contribution from the normal derivatives of the base period or the internal chain factors.

## Scope for the reconstructed filter

Equations (11)--(18) apply to any finite original-label Laurent insertion after the exact batch-53 history operator. Such an operator changes no gauge pole, and its coefficients are holomorphic for \(|q|<1\). The complete residue formulas therefore require only the transformed insertion evaluated on the separating circle and at every displayed contact point. No derivative of the insertion is generated at the generic completed simple poles.

For the raw original filter before that operator, both even chains have vanishing first trace at \(h=0\), and \(X_N/N^2=O(h^2)\) on these configurations. Its central polar contribution vanishes for \(K-J_0\ge1\); a positive normalized \(X_N\) mark also removes the raw diffuse polar part. These raw evaluations are not substituted for the actual history-transformed insertion, whose earlier component rotations can change that cancellation.

The companion analytic note estimates the full base bath and every completed contact on (12), combines them with the paired internal chain factors, and then applies the assembled Ward-filter bound. This note supplies the exact inherited topology and contact identity for that argument. It leaves other capture geometries, arbitrary confluent packets, and the full signed reconstruction outside its scope.
