# Clipped complement

## Result and scope

This note derives the exact quadrature and particle–hole normalization for a bounded-width electric completion that may exclude massive Bethe roots.

For physical masses, a suitable cutoff has a common complement factor bounded by

\[
\log |\mathcal C_S|\le C N f(1+a_*^2),
\qquad a_*:=\max_\alpha |a_\alpha|,
\]

uniformly in the occupied rank and without a minimum separation between roots. Here \(f\) is the number of chiral flavors, so \(f=3h_0\) for \(h_0\) physical flavor triples. The proof below assumes \(1\le f\le N/4\) and a bounded FI parameter \(|L|\le L_0\); its constants may depend on \(L_0\). It does not bound the remaining inserted hole functional or perform the unrestricted FI integral. Those are separate obligations.

The cutoff is chosen from a prescribed interval whose lower endpoint exceeds a bulk-root width of order \(1+f a_*/N\). The selected completion is a different cycle from a standard completion that retains every root. No equality between those cycles is asserted.

## One-body identity

Use \(\Gamma_h(u)=\Gamma_h(u;i,i)\), with

\[
\Gamma_h(u+i)=-2i\sinh(\pi u)\Gamma_h(u),
\qquad
\Gamma_h(u)\Gamma_h(2i-u)=1.
\]

Let \(p\) fundamental and \(q\) antifundamental flavors satisfy \(f=p+q\), and put

\[
K=N-\frac f2,
\qquad
w(x)=e^{-\pi iKx^2-\pi iLx}
\prod_{\alpha=1}^p\Gamma_h(x+\mu_\alpha)
\prod_{\beta=1}^q\Gamma_h(\nu_\beta-x).
\]

All masses have the physical form

\[
\mu_\alpha=-a_\alpha+i\left(\frac23+\frac{a_\alpha}{\sqrt3}\right),
\qquad
\nu_\beta=-a_\beta+i\left(\frac23+\frac{a_\beta}{\sqrt3}\right),
\]

with real, possibly signed, \(a_\alpha,a_\beta\). Define

\[
\begin{gathered}
z=e^{2\pi x},\quad b_\alpha=e^{-2\pi\mu_\alpha},\quad
c_\beta=e^{2\pi\nu_\beta},\quad
P_+(z)=\prod_\alpha(z-b_\alpha),\quad
P_-(z)=\prod_\beta(z-c_\beta),\\
R_-:=\prod_\beta c_\beta,\qquad
C=(-1)^{N-p}e^{\pi(L+\sum\mu_\alpha+\sum\nu_\beta)},\\
H(z):=\frac{w(x+i)}{w(x)}
=Cz^{N-p}\frac{P_+(z)}{P_-(z)},\qquad
Q(z):=z^{N-p}P_+(z)-C^{-1}P_-(z).
\end{gathered}
\]

The polynomial \(Q\) is monic of degree \(N\), with nonzero constant coefficient. Set

\[
\mathcal B(x):=w(x)\frac{P_-(e^{2\pi x})}{R_-}.
\]

The useful regularization is

\[
\Gamma_h(u)(e^{-2\pi u}-1)
=-i e^{-\pi u}\Gamma_h(u+i).
\]

Consequently,

\[
\mathcal B(x)=(-i)^q e^{-\pi\sum\nu_\beta}z^{q/2}
e^{-\pi iKx^2-\pi iLx}
\prod_\alpha\Gamma_h(x+\mu_\alpha)
\prod_\beta\Gamma_h(i+\nu_\beta-x).
\tag{1}
\]

## Clipped quadrature

Let \(\gamma_A\) have central segment \(x=r-ir/\sqrt3\), \(-A\le r\le A\), an upper vertical tail at \(\Re x=-A\), and a lower vertical tail at \(\Re x=A\). Orient it from upper left to lower right. Assume

\[
\sup_{|z|=e^{-2\pi A}}|H(z)|<1,
\qquad
\inf_{|z|=e^{2\pi A}}|H(z)|>1.
\tag{2}
\]

Inequalities involving poles or zeros of \(H\) are interpreted through the equivalent numerator–denominator inequalities. They give uniform geometric decay on the vertical tails through the one-step recurrence. In particular, \(A<a\) alone would not prove convergence for a far fundamental mass.

Put

\[
g(x):=\frac{w(x)}{1-H(e^{2\pi x})}
=-\frac{R_-\mathcal B(x)}{C Q(e^{2\pi x})}.
\]

Then \(g(x)-g(x+i)=w(x)\). The boundary between \(\gamma_A\) and \(\gamma_A+i\) is the positively oriented tilted parallelogram

\[
-A<\Re x<A,
\qquad
-\frac{\Re x}{\sqrt3}<\Im x<1-\frac{\Re x}{\sqrt3}.
\tag{3}
\]

Fundamental poles are below this strip. Its first antifundamental poles are canceled by \(P_-\), including coincident masses. There are no additional matter poles of \(g\) in (3).

Let \(T\) be the multiset of all \(N\) roots of \(Q\), and let

\[
S_A:=\{z\in T:e^{-2\pi A}<|z|<e^{2\pi A}\}.
\]

For simple roots, each root in \(S_A\) has exactly one lift \(x_z\) in (3). For every Laurent polynomial \(F\), contour subtraction gives

\[
\boxed{
\int_{\gamma_A}w(x)F(e^{2\pi x})\,dx
=\sum_{z\in S_A}W_z F(z),
\qquad
W_z=-\frac{iR_-\mathcal B(x_z)}{CzQ'(z)}.
}
\tag{4}
\]

At a root, \(w(x+i)=w(x)\), so the value used in (4) is independent of the logarithmic lift. Roots on the central boundary can be avoided by an infinitesimal contour deformation; this does not alter the functional. Repeated roots give the corresponding residue jets.

It follows that a rank-\(m\) integral with hyperbolic squared Vandermonde and a periodic analytic insertion vanishes when \(m>|S_A|\), assuming the insertion is admissible on the contour. At repeated roots this follows from the dimension of the selected local quotient algebra, not from a distinct-node argument alone.

For three equal fundamentals with \(a>A+\eta\), bounded \(a,L\), and sufficiently large \(N\), outer and inner Rouché estimates give \(|S_A|=N-3\). The rank \(N-1\) and \(N-2\) clipped functionals therefore vanish. This statement concerns the clipped cycle.

## Exact complement normalization

For a finite root set \(A\), write

\[
f(u,v)=\frac{(u-v)^2}{uv},\qquad
D_A^2=\prod_{\{u,v\}\subset A}f(u,v),\qquad
\mathcal C_A=D_A^2\prod_{u\in A}W_u,
\]

and define the dual weight

\[
U_u(A)=\frac1{W_u\prod_{v\in A\setminus\{u\}}f(u,v)}.
\]

For \(I\subset S\) and \(J=S\setminus I\), direct cancellation gives

\[
D_I^2\prod_{u\in I}W_u
=\mathcal C_S D_J^2\prod_{v\in J}U_v(S).
\tag{5}
\]

There is no extra sign in (5). If \(T=S\sqcup E\), \(r=|E|\), \(M=|S|=N-r\), \(Q_E(z)=\prod_{e\in E}(z-e)\), and \(R_E=\prod_{e\in E}e\), then

\[
U_s(S)=U_s(T)\frac{Q_E(s)^2}{s^rR_E},
\qquad
\mathcal C_S=\mathcal C_TD_E^2\prod_{e\in E}U_e(T).
\tag{6}
\]

Thus the clipped complement is the full complement conditioned to occupy every excluded node.

The full root product is

\[
R_T=(-1)^{N+q+1}C^{-1}R_-.
\]

Substituting (4) gives

\[
U_z(T)=\kappa\frac{z^{N-1}}{\mathcal B(x_z)Q'(z)},
\qquad \kappa=i(-1)^{N+q+1}.
\tag{7}
\]

Since \(\prod_{e\in E}Q_E'(e)=(-1)^{r(r-1)/2}\Delta(E)^2\), the excluded discriminant cancels exactly:

\[
\boxed{
D_E^2\prod_{e\in E}U_e(T)
=\kappa^r(-1)^{r(r-1)/2}
\prod_{e\in E}\frac{e^M}{\mathcal B(x_e)Q_S(e)}.
}
\tag{8}
\]

In particular, no separation between two excluded roots is needed. The remaining cross denominator is

\[
\frac{e^M}{Q_S(e)}=\prod_{s\in S}(1-s/e)^{-1}.
\]

The full filled factor also simplifies:

\[
\mathcal C_T=\kappa^{-N}(-1)^{N(N-1)/2}
\prod_{z\in T}\mathcal B(x_z).
\]

Combining it with (8),

\[
\boxed{
|\mathcal C_S|
=\prod_{s\in S}|\mathcal B(x_s)|
\prod_{e\in E,s\in S}|1-s/e|^{-1}.
}
\tag{9}
\]

This formula contains neither a root discriminant nor the occupied rank \(m\). It extends across collisions internal to \(S\) or \(E\). A split collision is avoided by choosing an admissible cutoff.

## Bound for the regularized product

Write a physical-strip lift as

\[
x=r+i(-r/\sqrt3+t),\qquad 0\le t\le1.
\]

The fundamental arguments in (1) have the form

\[
u+i(2/3+t-u/\sqrt3),
\]

and the regularized antifundamental arguments have the form

\[
u+i(5/3-t-u/\sqrt3).
\]

Both cross \(\Re u=0\) at imaginary height in \([2/3,5/3]\), away from every zero and pole. Uniformly for \(c\in[2/3,5/3]\),

\[
\left|\log\left|\Gamma_h(u+i(c-u/\sqrt3))\right|\right|
\le C(1+u^2).
\tag{10}
\]

For \(|u|\le1\), this is compactness. For \(|u|\ge1\), shift the imaginary part by \(O(|u|)\) integer steps to a fixed horizontal strip. Each recurrence factor has logarithm of modulus \(O(|u|)\), and the usual horizontal hyperbolic-gamma asymptotic supplies the remaining bound. The recurrence and asymptotic normalization agree with [Benini–Closset–Cremonesi, Section 5, especially (5.10)](https://arxiv.org/abs/1108.5373).

The polynomial coefficient norm gives a useful aggregate root bound. Let

\[
F_0=f+\sum_\alpha|a_\alpha|+|\Re L|.
\]

Indeed,

\[
\|Q\|_1\le\prod_\alpha(1+|b_\alpha|)
+|C|^{-1}\prod_\beta(1+|c_\beta|),
\]

so \(\log\|Q\|_1\le CF_0\). Also

\[
\log|Q(0)|=-\pi\Re L
+\pi\sum_{\rm fund}a_\alpha-\pi\sum_{\rm anti}a_\beta.
\]

Jensen's formula for \(Q\) and its reversed polynomial therefore gives

\[
\sum_{z\in T}|\log|z||\le CF_0.
\tag{11}
\]

For \(f\le N/4\), an outer and inner Rouché comparison beyond all matter moduli gives

\[
\max_{z\in T}|\log|z||
\le C\left(1+a_*+\frac{|\Re L|}{N}\right).
\tag{12}
\]

For example, choose \(|z|=\exp[C_0(1+a_*+|\Re L|/N)]\) and its reciprocal. Every matter factor is then separated from its circle, and the degree-\(N\) term dominates on the outer circle while the nonzero constant-side polynomial dominates on the inner circle. Increasing the absolute constant \(C_0\) proves (12).

Equations (11)–(12) imply

\[
\sum_{z\in T}(\Re x_z)^2
\le C\left(1+a_*+\frac{|\Re L|}{N}\right)F_0.
\tag{13}
\]

Using (1), (10), and \(|\Im x_z|\le1+|\Re x_z|/\sqrt3\), one obtains, for \(|L|\le L_0\) and \(f\ge1\),

\[
\boxed{
\sum_{z\in T}\left|\log|\mathcal B(x_z)|\right|
\le C_{L_0}Nf(1+a_*^2).
}
\tag{14}
\]

The Gaussian contribution uses the aggregate bound (13); bounding every root by (12) separately would incorrectly introduce an unnecessary \(N^2a_*^2\) estimate. Equation (14) bounds the product over any selected subset as well.

## Bulk root and cutoff

Define the integrable function

\[
\ell(t)=-\log(1-e^{-2\pi|t|}),
\qquad
\int_{\mathbb R}\ell(t)\,dt=\frac\pi6.
\]

Uniformly in the angular variable,

\[
\begin{aligned}
\log|H(e^{2\pi B+i\theta})|
&\ge2\pi(N-f)B-3\pi\sum|a_\alpha|-\pi|\Re L|-Cf-L_+(B),\\
\log|H(e^{-2\pi B+i\theta})|
&\le-2\pi(N-f)B+3\pi\sum|a_\alpha|+\pi|\Re L|+Cf+L_-(B),
\end{aligned}
\tag{15}
\]

where \(L_+\) sums \(\ell(B-a_\alpha)\) over fundamentals and \(L_-\) sums it over antifundamentals. These inequalities follow from

\[
|Re^{i\theta}-b|\ge\bigl|R-|b|\bigr|,
\qquad
|Re^{i\theta}-b|\le R+|b|.
\]

Take \(B_0=C_0F_0/(N-f)+1\). Averaging \(L_++L_-\) over \([B_0,B_0+1]\) gives a point \(B\) with \(L_+(B)+L_-(B)\le Cf\). For sufficiently large absolute \(C_0\), (15) implies the two strict tail inequalities at \(B\).

Rouché's theorem then counts at least \(N-p\) roots inside the outer circle and at most \(q\) roots inside the inner circle. Hence

\[
\boxed{
\#\{z\in T:e^{-2\pi B}<|z|<e^{2\pi B}\}\ge N-f,
\qquad
B\le C\left(1+\frac{F_0}{N-f}\right).
}
\tag{16}
\]

Call these roots bulk roots; at most \(f\) roots remain outside this annulus.

Now prescribe a cutoff interval \(I=[A_0,A_1]\), of length at least \(c_0>0\), with \(A_0>B+1\) and sufficiently large compared with \(F_0/(N-f)+1\). For \(A\in I\), let \(E_A\) be the roots outside the \(A\)-annulus and \(S_A=T\setminus E_A\). Every excluded root is one of the at most \(f\) nonbulk roots.

The excluded-to-bulk contribution satisfies

\[
\sum_{e\in E_A,\ s\text{ bulk}}
\log^+|1-s/e|^{-1}\le CNf.
\tag{17}
\]

For a pair of nonbulk roots with radial logarithms \(u=\log|e|\), \(v=\log|s|\),

\[
\log^+|1-s/e|^{-1}
\le C+\log^+\frac1{|u-v|}.
\]

The radial cutoff separates the pair only over an \(A\)-interval of length at most

\[
\frac{\bigl||u|-|v|\bigr|}{2\pi}
\le\frac{|u-v|}{2\pi}.
\]

If the radial logarithms agree, the pair is never separated except at a null set of cutoffs. Since \(d\log^+(1/d)\) is bounded, averaging over \(I\) gives

\[
\frac1{|I|}\int_I
\sum_{\substack{e\in E_A,\ s\in S_A\\s\text{ nonbulk}}}
\log^+|1-s/e|^{-1}\,dA
\le C_{c_0}f^2.
\tag{18}
\]

The tail obstruction \(L_+(A)+L_-(A)\) has average at most \(Cf/|I|\). Applying Markov's inequality to this obstruction and to (18), with thresholds larger than twice their respective averages, selects one cutoff \(A\in I\) at which both tail convergence and

\[
\sum_{e\in E_A,s\in S_A}\log^+|1-s/e|^{-1}
\le C_{c_0}(Nf+f^2)\le C_{c_0}Nf
\tag{19}
\]

hold simultaneously. No minimum root gap is imposed.

Finally, (9), (14), and (19) prove the normalization bound stated at the beginning. This construction does not yet establish a convenient finite partition of the mass parameter space for the chosen cutoff; such a partition is an additional issue if later operations differentiate the cutoff-dependent family.

## Remaining analytic step

The rank-\(m\) clipped functional is exactly its common factor \(\mathcal C_S\) times a rank-\((|S|-m)\) complement functional with weights (6). The common factor now has the required \(Nf a_*^2\) scale, independently of the number of released rows. To complete a minor estimate one still needs a uniform bound for this complement functional with its actual insertion and trace constraint.

The FI restriction matters. A direct absolute bound for unbounded \(\Re L\) introduces terms such as \(N|\Re L|\), so (14) cannot simply be inserted into an unrestricted FI integral. When \(\Re L=0\), root moduli are unchanged and the additional direct cost is only \(C|\Im L|f(1+a_*)\), but a valid deformation to that FI contour must be proved in the application. Exact contact/FI algebra remains an alternative.
