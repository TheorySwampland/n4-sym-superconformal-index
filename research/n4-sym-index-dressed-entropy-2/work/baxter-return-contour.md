# Closed Baxter contour and complete wall return

Date: 2026-10-28. Tenth analytic batch. Status: exact contour involution, evaluated ordinary dual-index pressure, and a complete signed wall-difference reduction. The original unstable-family pressure remains unevaluated.

The endpoint and every ordered Baxter corner contact can be kept together on one closed dual contour. Cell inversion exchanges the Macdonald parameters and sends the original length restriction to a width restriction; it also transforms the complete source into another physical source. The endpoint becomes an inner contour around an accumulation of dual poles, not a removable stable contribution.

For the resulting ordinary dual SU index, a full-mode coercivity identity proves zero quadratic pressure uniformly over three independent phases at a legal slow regulator. This family includes the dual image of the requested unstable quarter-root point at $t=1/4$ and $2/9$. The original trace, however, has a different width restriction and a different multiplier. Their complete signed difference, including both tails and every return term, carries exactly the original family's added-one quadratic pressures. That difference has not been estimated below the required allowance.

The [unit entry](../ENTRY.md) and [ninth continuation](../output/ninth-continuation.md) were reread in full. The [completed finite-rank residue formula](baxter-residue-assembly.md), [physical inverse kernel](baxter-finite-inverse.md), and [actual-kernel norm obstruction](baxter-actual-norm.md) remain inputs. No positive-norm replacement, tighter shape cutoff, numerical scan, report edit, or commit is used.

## Exact physical involution

For general content parameter $y$, retain

\[
d_{y,\lambda}(p,x)
=\prod_{(i,j)\in\lambda}
\frac{1-yp^{j-1}x^{1-i}}{1-yp^jx^{-i}},
\qquad
a_\lambda(p,x;H)=[P_\lambda]T_HP_\lambda.
\tag{1}
\]

Inverting the numerator and denominator in each cell and then transposing the partition gives

\[
\boxed{
d_{y,\lambda}(p,x)
=\left(\frac xp\right)^{|\lambda|}
d_{1/y,\lambda'}(x,p).}
\tag{2}
\]

The standard Macdonald involution acts by

\[
\omega_{p,x}p_m=(-1)^{m-1}\frac{1-p^m}{1-x^m}p_m,
\qquad
\omega_{p,x}P_\lambda(p,x)=Q_{\lambda'}(x,p).
\]

Its normalization and duality are [Macdonald, Section 3, equations (3.3)–(3.5)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). Since $T_H$ commutes with this power-sum-diagonal involution, the scalar change from $P$ to $Q$ cancels in a diagonal matrix entry. Hence

\[
a_\lambda(p,x;H)=a_{\lambda'}(x,p;H).
\tag{3}
\]

Put $J_m=(x/p)^mH_m$. With the actual physical balance $q=xuv/p$,

\[
\boxed{
J_m=
\frac{(xu/p)^m+(xv/p)^m-(x^2uv/p^2)^m-q^m}{1-q^m}.}
\tag{4}
\]

Indeed the two negative letters exchange places under this scaling. Thus the physical change of variables is

\[
\boxed{
x^{\rm d}=p,\quad u^{\rm d}=xu/p,\quad
v^{\rm d}=xv/p,\quad p^{\rm d}=x,\quad q^{\rm d}=q.}
\tag{5}
\]

It is an involution and preserves the physical balance relation. It is not asserted to leave the finite-rank index invariant.

For a change of variables in the original four-charge Cauchy integral, its logarithmic Jacobian has determinant $-1$ and the charge covector transforms as

\[
(a_1,a_2,a_3,a_4)\longmapsto
(a_2+a_3+a_4,\ a_2,\ a_3,\ a_1-a_2-a_3).
\]

In particular, $(r,t,t,t)$ maps to dual radii $(t,r,r,r)$, and the inverse-monomial modulus is unchanged after this charge transformation. This is a coordinate identity; it does not equate the original index with the ordinary dual index or turn a three-phase bound into a four-charge coefficient theorem.

The original trace, specialized at $y=x^N$ before any continuation over longer shapes, becomes exactly

\[
\boxed{
\mathcal T_N^{\rm width}
=\sum_{\mu_1\le N}
d_{x^{-N},\mu}(x,p)\,a_\mu(x,p;J).}
\tag{6}
\]

The zero numerator at cell $(1,N+1)$ is the dual width restriction. Equation (6) is the transpose of the already convergent original finite-rank series, so no unrestricted all-length convergence is assumed.

## Endpoint and contacts on one closed contour

Write

\[
F_N(y)=\sum_{\ell(\lambda)\le N}
d_{y,\lambda}(p,x)a_\lambda(p,x;H),
\qquad y_0=x^N,
\]
\[
G_N(w)=\sum_{\mu_1\le N}
d_{w,\mu}(x,p)a_\mu(x,p;J),
\qquad w_0=x^{-N}.
\tag{7}
\]

Equations (2)–(4) give the meromorphic identity $F_N(y)=G_N(1/y)$. The finite-rank poles

\[
y_{i,k}=x^ip^{-k},\qquad 1\le i\le N,\quad k\ge1,
\]

become

\[
w_{i,k}=p^kx^{-i}.
\tag{8}
\]

They accumulate at $w=0$. All satisfy $|w_{i,k}|\le |p|\,|w_0|$.

Choose any $s$ with $|p|<s<1$, and let $\Gamma$ be the positively oriented circle $|w|=s|w_0|$. The complete original trace is

\[
\boxed{
F_N(y_0)
=\frac1{2\pi i}\oint_\Gamma
G_N(w)\left(\frac1w-\frac1{w-w_0}\right)dw.}
\tag{9}
\]

This follows directly by inverting an original Cauchy circle that contains $y_0$ and lies inside the first original pole. It retains the entire signed finite-width kernel on the contour.

To identify the earlier endpoint and residues within (9), let $\varepsilon_M\downarrow0$ be the inverted pole-avoiding circles of the ninth-batch construction. At each finite rank, on the stated physical families, the source remains summable after multiplication by $(|x|/|p|)^{|\lambda|}$: at equal transverse radii its largest resulting electric letter has modulus $r<1$. Thus the fixed-rank endpoint argument still applies, although its bound need not be uniform as $r\to1$. Put

\[
L_{w_0}(w)=\frac1w-\frac1{w-w_0}.
\]

The exact ordered decomposition of the same closed contour is

\[
\begin{aligned}
F_N(y_0)=\lim_{M\to\infty}\Bigg\{&
\frac1{2\pi i}\oint_{|w|=\varepsilon_M}
G_N(w)L_{w_0}(w)\,dw\\
&+\sum_{\varepsilon_M<|w_{i,k}|<s|w_0|}
\operatorname*{Res}_{w=w_{i,k}}
\bigl(G_N(w)L_{w_0}(w)\bigr)\Bigg\}.
\end{aligned}
\tag{10}
\]

The inner integral tends to the finite-length endpoint $F_N(\infty)$. It is an inner-contour limit around an accumulation of poles; $G_N$ is not declared holomorphic or removable at zero. The contact residues in (10) are exactly the complete coupled corner currents of the earlier formula, with the change-of-variable sign retained. In fact

\[
\operatorname*{Res}_{w=w_{i,k}}
\bigl(G_NL_{w_0}\bigr)
=-\operatorname*{Res}_{y=y_{i,k}}
\frac{F_N(y)}{y-y_0}.
\tag{11}
\]

Equations (9)–(11) group endpoint, corners, and return terms without estimating them separately. They are exact contour identities, not an evaluated small-pressure bound. A modulus estimate of $G_N$ on $\Gamma$ would require additional signed information.

## An evaluated ordinary dual family

Fix $t\in\{1/4,2/9\}$, let $|p_0|=t$, and take arbitrary real phases $\phi,\psi$. The original family is

\[
x=r e^{2i\phi},\qquad
u=p_0e^{-i\phi+i\psi},\qquad
v=p_0e^{-i\phi-i\psi},\qquad
p=p_0,\qquad q=rp_0.
\tag{12}
\]

It has three free phases and obeys the original balance relation. The unstable quarter-root point is included by $p_0=te^{-i\pi/4}$, $\phi=-3\pi/4$, and $\psi=0$.

Its ordinary dual physical variables are

\[
x^{\rm d}=p_0,\quad
u^{\rm d}=r e^{i(\phi+\psi)},\quad
v^{\rm d}=r e^{i(\phi-\psi)},\quad
p^{\rm d}=r e^{2i\phi},\quad
q^{\rm d}=rp_0.
\tag{13}
\]

Let $I_N^{\rm d}$ denote the ordinary SU$(N)$ index at (13). This is a different finite-rank observable from (6). Its full modes are

\[
f_m^{\rm d}-1=-A K,
\quad
A=\frac{1-T}{1-RT},\quad
K=\frac{1-2Rzc+R^2z^2}{1-Rz^2},
\tag{14}
\]

where $R=r^m$, $T=p_0^m$, $z=e^{im\phi}$, and $c=\cos(m\psi)\in[-1,1]$.

The key full-mode coercivity identity is

\[
\boxed{\operatorname{Re}K
\ge\frac{1-R}{(1+R)^2}|K|^2.}
\tag{15}
\]

Here is a direct proof. Write $C=\operatorname{Re}z$ and

\[
B=(1+R)^2-2R(C^2+cC).
\]

Then $\operatorname{Re}K=(1-R)B/|1-Rz^2|^2$. The difference

\[
(1+R)^2B-|1-2Rzc+R^2z^2|^2
\]

is a concave quadratic in $c$. At $c=1$ it equals

\[
2R(1+C)\left[(1-R)^2(2-C)+6R(1-C)\right]\ge0,
\]

and the $c=-1$ value is obtained by replacing $C$ with $-C$. Concavity therefore makes the difference nonnegative throughout $[-1,1]$, proving (15).

Since

\[
|A-1|\le\frac{(1-R)t^m}{1-t^m},
\]

completion of the square in $|K|$ gives

\[
\begin{aligned}
[\operatorname{Re}(f_m^{\rm d}-1)]_+
&\le\frac{(1-R)(1+R)^2t^{2m}}{4(1-t^m)^2}\\
&\le m\delta\,\frac{t^{2m}}{(1-t^m)^2},
\qquad \delta=-\log r.
\end{aligned}
\tag{16}
\]

All modes, including the approaching derivative resonances, are included. Consequently

\[
\boxed{
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m^{\rm d}-1)]_+}{m}
\le C_t\delta,\qquad
C_t=\frac{t^2}{(1-t)^2(1-t^2)}.}
\tag{17}
\]

In particular $C_{1/4}=16/135$ and $C_{2/9}=324/3773$.

## Complete dual integral and slow-radius cost

The entire mode tail and SU subtraction are controlled uniformly in the same three phases. From (14),

\[
|K-1|\le\frac{4R}{1-R},\qquad
|(A-1)K|\le\frac{4t^m}{1-t^m},
\]

so

\[
|f_m^{\rm d}|\le\frac{4r^m}{1-r^m}+\frac{4t^m}{1-t^m},
\qquad
\sum_m\frac{|f_m^{\rm d}|}{m}
\le\frac{2\pi^2}{3\delta}
+4\sum_m\frac{t^m}{m(1-t^m)}.
\tag{18}
\]

Use a separate Haar regulator $s_N=e^{-\epsilon_N}$, with

\[
\epsilon_N=\delta/N,\qquad
M_N=\left\lceil3\log(N+e)/\delta\right\rceil.
\]

Weyl integration and the regularized Vandermonde give the exact upper bound

\[
\begin{aligned}
\log|I_N^{\rm d}|\le{}&
N^2\sum_m\frac{[\operatorname{Re}f_m^{\rm d}-s_N^m]_+}{m}
+\frac{N(N-1)}2\epsilon_N\\
&-N\log(1-s_N)-\operatorname{Re}\sum_m\frac{f_m^{\rm d}}m-\log N!.
\end{aligned}
\tag{19}
\]

The original SU subtraction is explicit in the last line. The difference between the mode sum in (19) and (17) is at most

\[
\sum_m\frac{\min\{1-s_N^m,|f_m^{\rm d}|\}}m.
\]

The modes through $M_N$ cost at most $\epsilon_NM_N$. Beyond $M_N$, (18) and $r^{M_N}\le(N+e)^{-3}$ give a vanishing complete geometric tail. No physical mode is deleted. Hence

\[
\boxed{
\log|I_N^{\rm d}|
\le C_t\delta N^2
+O_t\!\left(N\log(N/\delta)+\delta^{-1}\right).}
\tag{20}
\]

At the legal slow radius $\delta_N=1/\log(N+e)$, this proves the evaluated uniform result

\[
\boxed{
\limsup_N\frac1{N^2}
\log\left(1+\sup_{\arg p_0,\phi,\psi}|I_N^{\rm d}|\right)=0.}
\tag{21}
\]

It is a complete signed-index bound for the ordinary dual family. It makes no nonvanishing or stable-amplitude claim.

The exact original and dual scalar-reference prefactors are

\[
F_N^{\rm o}=\frac{R_N(p,x)e^{-G_H}}{D_N(x)},\qquad
F_N^{\rm d}=\frac{R_N(x,p)e^{-G_J^{\rm d}}}{D_N(p)}.
\tag{22}
\]

Both have two-sided logarithmic bounds $O_t(1+\delta^{-1})$, uniformly over (12). For the original factor, the source is uniformly geometric and the scalar product costs $O(\delta^{-1})$. For the dual factor, (18) and
$b_m^{\rm d}=(p^m-x^m)/(1-x^m)$ give $\sum_m|A_m^{\rm d}J_m|/m=O_t(\delta^{-1})$; its reference infinite products have the same bound, while $D_N(p)$ stays bounded in both directions. Thus no quadratic normalization cost is hidden in (21).

## The complete signed difference that remains

On the one dual Macdonald space with parameters $(x,p)$, define the two distinct diagonal insertions

\[
\mathscr W_N P_\mu
=\mathbf1_{\{\mu_1\le N\}}d_{x^{-N},\mu}(x,p)P_\mu,
\]
\[
\mathscr R_N P_\mu
=\mathbf1_{\{\ell(\mu)\le N\}}d_{p^N,\mu}(x,p)P_\mu.
\tag{23}
\]

The first is exactly the original finite-rank insertion after (2)–(5). The second is the ordinary dual rank insertion. Define their completed signed source difference by

\[
\boxed{
\mathcal D_N
=\operatorname{Tr}\bigl((\mathscr W_N-\mathscr R_N)T_J\bigr).}
\tag{24}
\]

This is the difference of two already completed finite-wall traces. It is not a probability, an unrestricted source trace, or a difference of positive norms. The two multipliers as well as the two walls are retained.

The exact original identity is

\[
\boxed{
I_N^{\rm o}
=\frac{F_N^{\rm o}}{F_N^{\rm d}}I_N^{\rm d}
+F_N^{\rm o}\mathcal D_N.}
\tag{25}
\]

Equations (20)–(22) put the first term at zero quadratic pressure uniformly over all three phases. Therefore

\[
\boxed{
\frac1{N^2}\log(1+|I_N^{\rm o}|)
-\frac1{N^2}\log(1+|F_N^{\rm o}\mathcal D_N|)
\longrightarrow0}
\tag{26}
\]

uniformly on (12). This follows from the two triangle inequalities and the bound on the completed first term in (25). Thus both added-one quadratic slice pressures, and the corresponding phase-family suprema, are exactly those of the signed current (24).

No four-dimensional original coefficient conclusion is inferred from this three-phase family. The ordinary dual bound does not control $\mathcal D_N$.

## Finite-square complement with both tails retained

The common finite square makes one part of (24) explicit without discarding the return. For $\mu\subseteq(N^N)$ let

\[
\mu^c=(N-\mu_N,\ldots,N-\mu_1),\qquad
\mathfrak d_N=d_{p^N,(N^N)}(x,p).
\]

Cell complementation gives

\[
\boxed{
d_{x^{-N},\mu}(x,p)
=\left(\frac px\right)^{|\mu|}
\frac{d_{p^N,\mu^c}(x,p)}{\mathfrak d_N}.}
\tag{27}
\]

Since $a_\mu(x,p;J)=(x/p)^{|\mu|}a_\mu(x,p;H)$, the degree factors cancel before the source sum. Thus the square part of the original dual trace is

\[
\frac1{\mathfrak d_N}
\sum_{\nu\subseteq(N^N)}
d_{p^N,\nu}(x,p)\,a_{\nu^c}(x,p;H).
\tag{28}
\]

The rectangular scalar factor itself is harmless:

\[
\boxed{
\mathfrak d_N
=\frac{(p;p)_N\,(p^Nx;x)_{N-1}}
{(x;x)_N\,(x^Np;p)_{N-1}},\qquad
\max\{\log|\mathfrak d_N|,\log|\mathfrak d_N^{-1}|\}
=O_t(1+\delta^{-1}).}
\tag{29}
\]

The equality follows by cancellation of the common interior grid factors. On the slow radius, the two end products tend to one; $(p;p)_N$ is bounded, and the whole $(x;x)_N$ costs only $O(\delta^{-1})$.

The complete difference (24) is, explicitly,

\[
\begin{aligned}
\mathcal D_N={}&
\sum_{\nu\subseteq(N^N)}d_{p^N,\nu}(x,p)
\left[\mathfrak d_N^{-1}a_{\nu^c}(x,p;H)
-a_\nu(x,p;J)\right]\\
&+\sum_{\substack{\mu_1\le N\\\ell(\mu)>N}}
d_{x^{-N},\mu}(x,p)a_\mu(x,p;J)\\
&-\sum_{\substack{\ell(\mu)\le N\\\mu_1>N}}
d_{p^N,\mu}(x,p)a_\mu(x,p;J).
\end{aligned}
\tag{30}
\]

Both infinite tails are complete, signed currents with the stated physical completions. No tail is replaced by its smallest shape.

Finite-variable complementation is $(\det Z)^N P_\mu(Z^{-1})=P_{\mu^c}(Z)$ inside the square. In (28)–(30), however, $a_{\nu^c}$ is the diagonal of the actual stable source, or equivalently its correctly sectioned finite compression. Replacing it by a naive determinant substitution would discard the long-shape return exhibited in the [previous residue proof](baxter-residue-assembly.md). That correction remains inside the whole first line of (30). The already evaluated nonzero degree-two return shows why it cannot be silently canceled against finitely many corner terms.

## Remaining contour estimate

The closed contour (9) and its ordered inner decomposition (10) preserve the endpoint and every corner together. The physical involution and square complement do not introduce a positive norm. The evaluated new pressure theorem is (21), for the ordinary dual index, and the exact consequence for the original family is the complete signed-difference identity (26).

What remains is a bound on (24), equivalently the full expression (30) or its closed-contour form. The square source return and both unequal-wall tails can still contribute or cancel at quadratic scale. No below-allowance bound for their completed sum has been obtained, including on the original unstable quarter-root point. The ordinary dual family is controlled; the original family's pressure and the universal entropy proposition remain unresolved.
