# Macdonald root selection and distant transition

This note extends the root selection mechanism in [the Hall–Littlewood all-mode estimate](ward-hall-allmode.md) to ordinary Macdonald polynomials at every fixed \(|q|<1\). The selection rule, including its leading coefficient, is independent of \(q\). An explicit family of mode-two transitions shows that contiguous column support fails when \(q\ne0\), while the normalized transition decays geometrically with the gap. These are rigorous ingredients for a possible extension of the [one-box mixed-boundary estimate](ward-macdonald-onebox.md); the general mixed-boundary operator bound is not proved here. The deductions are new and await independent review.

## Convention

Write \(P_\lambda(X;q,t)\) and \(Q_\lambda=b_\lambda P_\lambda\) for the ordinary Macdonald bases, with

\[
c_\lambda=\prod_{s\in\lambda}(1-q^{a(s)}t^{\ell(s)+1}),
\qquad
c'_\lambda=\prod_{s\in\lambda}(1-q^{a(s)+1}t^{\ell(s)}),
\qquad
b_\lambda=c_\lambda/c'_\lambda.
\]

The transformed basis

\[
Q'_\lambda(X;q,t)
=Q_\lambda\!\left[\frac{1-q}{1-t}X;q,t\right]
\]

is dual to \(P_\lambda\) for the ordinary Hall scalar product. Define

\[
M^{(m)}_{\lambda\mu}
=[P_\lambda]p_mP_\mu,
\qquad
D^{(m)}_{\mu\lambda}
=[P_\mu]\,m\partial_{p_m}P_\lambda.
\]

Hall duality and Macdonald adjointness give, respectively,

\[
M^{(m)}_{\lambda\mu}
=[Q'_\mu]\,m\partial_{p_m}Q'_\lambda,
\qquad
D^{(m)}_{\mu\lambda}
=\frac{1-t^m}{1-q^m}\frac{b_\mu}{b_\lambda}
M^{(m)}_{\lambda\mu}.
\]

These conventions and the root factorization used below are from [Descouens–Morita, *Factorization formulas for Macdonald polynomials*, §2 and Theorems 3.1 and 5.1](https://arxiv.org/html/math/0611522v2).

## Regular specialization

Fix a primitive \(l\)-th root \(\zeta\) and \(|q|<1\). Put

\[
a_r(\lambda)=\left\lfloor\frac{m_r(\lambda)}l\right\rfloor,
\qquad
j_\lambda=\sum_{r\ge1}a_r(\lambda),
\qquad
m_r(\bar\lambda)=m_r(\lambda)\bmod l.
\]

Only the arm-zero factors of \(c_\lambda\) can vanish at \(t=\zeta\), so

\[
\operatorname{ord}_{t=\zeta}b_\lambda=j_\lambda.
\]

Both \(P_\lambda\) and \(Q'_\lambda\) remain regular bases at this specialization. Here is a determinant proof which also excludes exceptional values of \(q\) inside the open unit disk.

The transformed integral form

\[
F_\nu(X;q,t)=J_\nu\!\left[\frac{X}{1-t};q,t\right]
=\sum_\rho K_{\rho\nu}(q,t)s_\rho(X)
\]

has polynomial coefficients. Since

\[
Q'_\nu=\frac{F_\nu[(1-q)X;q,t]}{c'_\nu(q,t)}
\]

and \(c'_\nu(q,\zeta)\ne0\), every \(Q'_\nu\) is regular. To prove independence, split

\[
b_\nu=C_\nu(t)U_\nu(q,t),
\qquad
C_\nu(t)=\prod_{i\ge1}(t;t)_{m_i(\nu)},
\qquad
U_\nu(q,t)
=\frac{\prod_{s\in\nu:\,a(s)>0}(1-q^{a(s)}t^{\ell(s)+1})}{c'_\nu(q,t)}.
\]

Every \(U_\nu(q,\zeta)\) is nonzero. Monic triangularity of \(P\), followed by the diagonal plethystic substitution in the power-sum basis, gives the degree-\(n\) transition determinant

\[
\det(Q'\to m)
=\left(\prod_{\nu\vdash n}b_\nu\right)
\prod_{\rho\vdash n}\prod_{r\ge1}
\left(\frac{1-q^r}{1-t^r}\right)^{m_r(\rho)}.
\]

The finite product identity

\[
\prod_{\nu\vdash n}C_\nu(t)
=\prod_{\rho\vdash n}\prod_{r\ge1}(1-t^r)^{m_r(\rho)}
\]

cancels all displayed \(t\)-denominators. For a fixed \(r\), equality of the exponents follows by comparing \(\sum_\nu\#\{i:m_i(\nu)\ge r\}\) with \(\sum_\rho m_r(\rho)\): their generating functions in the partition degree are both \(Z(z)\sum_{i\ge1}z^{ir}\), where \(Z(z)=\prod_{i\ge1}(1-z^i)^{-1}\). Consequently

\[
\det(Q'\to m)\big|_{t=\zeta}
=\left(\prod_{\nu\vdash n}U_\nu(q,\zeta)\right)
\prod_{\rho\vdash n}\prod_{r\ge1}(1-q^r)^{m_r(\rho)}
\ne0.
\]

The specialized \(Q'\) basis is therefore invertible. Its Hall-dual basis \(P\) is regular and invertible as well. In particular, both multiplication and differentiation coefficients above are regular at every \(t\) on the unit circle.

## Selection theorem

The Descouens–Morita factorization states

\[
Q'_\lambda(X;q,\zeta)
=Q'_{\bar\lambda}(X;q,\zeta)
\prod_{r\ge1}H_r(X)^{a_r(\lambda)},
\qquad
H_r=(-1)^{(l-1)r}h_r[p_l].
\]

Here \(h_r[p_l]=h_r(X_1^l,X_2^l,\ldots)\). The block factors \(H_r\) are independent of \(q\).

If \(l\nmid m\), then

\[
M^{(m)}_{\lambda\mu}(q,\zeta)\ne0
\quad\Longrightarrow\quad
j_\mu\ge j_\lambda.
\]

If \(m=lk\), then

\[
M^{(m)}_{\lambda\mu}(q,\zeta)\ne0
\quad\Longrightarrow\quad
j_\mu\ge j_\lambda-1.
\]

In the sector \(j_\lambda-j_\mu=1\), the coefficient is exactly

\[
\boxed{
M^{(lk)}_{\lambda\mu}(q,\zeta)
=
\begin{cases}
l(-1)^{(l-1)k}a_k(\lambda),
&\lambda=\mu\cup(k^l),\\
0,&\text{otherwise}.
\end{cases}
}
\]

The union means adding \(l\) complete rows of length \(k\) to the partition. Thus every transition preserving the number of rows vanishes in this sector.

For the proof, set \(\varepsilon=(-1)^{l-1}\), \(H_0=1\), and \(H_s=0\) for \(s<0\). The generating function of \(H_r\) gives

\[
m\partial_{p_m}H_r=0\quad(l\nmid m),
\qquad
lk\partial_{p_{lk}}H_r=l\varepsilon^kH_{r-k}.
\]

Differentiate the factorization of \(Q'_\lambda\). A derivative of its residual factor can be expanded in the regular \(Q'\) basis. Multiplication by the existing \(j_\lambda\) block factors then yields only basis elements with block count at least \(j_\lambda\), by the same factorization. A derivative of \(H_r\) with \(r>k\) replaces it by another positive-index block and preserves the block count; \(r<k\) contributes zero. Only \(r=k\) deletes a block. There are \(a_k(\lambda)\) such factors, and their common coefficient is \(l\varepsilon^k\). Hall duality gives the stated formula.

## Consequence for the paired coefficient

Set

\[
V^{(m)}_{\lambda\mu}
=\left(M^{(m)}_{\lambda\mu}\right)^2\frac{b_\mu}{b_\lambda}.
\]

For a transition preserving the number of rows, \(V^{(m)}_{\lambda\mu}\) has no pole on the unit circle. Indeed, write \(v=\operatorname{ord}_{\zeta}M^{(m)}_{\lambda\mu}\) and \(\Delta=j_\lambda-j_\mu\). Regularity of \(M,D\) implies

\[
v\ge0,
\qquad
v+\mathbf1_{l\mid m}-\Delta\ge0,
\qquad
\operatorname{ord}_{\zeta}V=2v-\Delta.
\]

These inequalities give \(2v-\Delta\ge0\) except possibly when \(l\mid m\) and \(\Delta=1\). The selection theorem gives \(v\ge1\) in that remaining case for a transition preserving row count. For an arbitrary transition the same argument allows at most a simple pole, and a nonzero simple-pole contribution requires \(\lambda=\mu\cup((m/l)^l)\).

Consequently

\[
\mathcal F^{(m)}_{\lambda\mu}
=\left(\frac{1-t^m}{1-q^m}\right)^2
V^{(m)}_{\lambda\mu}
\]

has at least a double zero at each \(m\)-th root of unity for a transition preserving row count, and at least a simple zero for an arbitrary transition. This extends the root cancellation used in the Hall–Littlewood proof. For \(q\ne0\), the function is generally rational in \(t\), so a polynomial degree estimate cannot be transferred without controlling its remaining poles.

## Geometric gap family

For every integer \(L\ge2\), take

\[
\mu=(L),\qquad \lambda=(L+1,1),\qquad m=2.
\]

The added boxes occupy columns \(1\) and \(L+1\). Their separation is arbitrary, yet

\[
\boxed{
M^{(2)}_{(L+1,1),(L)}
=\frac{q^{L-1}(1+q)(t-q)(1-t)}
{(1-q^{L-1}t)(1-q^{L+1}t)}.
}
\]

To derive this, specialize to two variables, which retains the coefficients of every partition of length at most two. Let

\[
F(L)=[P_{(L,1)}]p_1P_{(L)}
=\frac{(1-q^L)(1-q^{L-1}t^2)}
{(1-q^{L-1}t)(1-q^Lt)}.
\]

This is the one-box Pieri coefficient. The identity \(p_2=p_1^2-2e_2\), together with \(e_2P_{(L)}=P_{(L+1,1)}\) in two variables, gives the desired coefficient as \(F(L)+F(L+1)-2\). Simplification gives the displayed expression. The smallest example is \((2)\to(3,1)\), whose coefficient equals \(-4/3\) at \(q=1/2,t=-1\).

The hook product gives

\[
\frac{b_{(L+1,1)}}{b_{(L)}}
=\frac{(1-q^Lt^2)(1-t)}
{(1-q^{L+1}t)(1-q)}.
\]

Pairing with differentiation removes the apparent pure-\(t\) denominator:

\[
\boxed{
M^{(2)}_{\lambda\mu}D^{(2)}_{\mu\lambda}
=\frac{q^{2L-2}(1+q)(t-q)^2(1-t)(1-t^2)}
{(1-q^{L-1}t)^2(1-q^{L+1}t)(1-q^Lt^2)}.
}
\]

Thus the modulus of the corresponding normalized matrix entry, defined by \(|T_{2,\lambda\mu}|^2=|M^{(2)}_{\lambda\mu}D^{(2)}_{\mu\lambda}|\), satisfies

\[
|T_{2,(L+1,1),(L)}|
\le\frac{2(1+Q)^{3/2}}{(1-Q)^2}Q^{L-1},
\qquad |q|\le Q<1,\quad |t|=1.
\]

This estimate includes all roots of unity by continuity. Finite column locality fails, but this family has summable geometric tails even after normalization.

## All-mode extension

For \(\mu\subset\lambda\), let \(d_j=\lambda'_j-\mu'_j\), and let \(g(\lambda/\mu)\) be the number of zero \(d_j\) strictly between the first and last positive \(d_j\). The companion [connected-heap proof](ward-macdonald-gap.md) now establishes the replacement for Hall–Littlewood connected support:

\[
\operatorname{ord}_{q=0}M^{(m)}_{\lambda\mu}
\ge g(\lambda/\mu).
\]

The proof includes inactive helper rows and intermediate points outside the partition chamber. It also shows that a nonzero coefficient of \(q^a\) has added-column hull width at most \(m+a\). The explicit family above attains equality in the valuation bound.

The proof uses the connected row expansion in [the Macdonald cycle estimate](macdonald-cycle.md), whose pair correction contains the factor

\[
F(\delta,d)-1
=-\frac{(q-t)(1-t)q^{\delta-1}t^{d-1}}
{(1-q^\delta t^d)(1-q^{\delta-1}t^d)}.
\]

A connected contribution must cross every empty-column cut, and the sum of its interaction valuations pays for all such columns. Pairing and estimating the remaining factors before taking absolute values is a separate analytic task.

The valuation estimate alone does not prove \(\|T_m\|\le C(Q)^m\sqrt{n+m}\). The companion [normalized skew estimate](ward-macdonald-skew.md) supplies the missing coefficient bound, and [ward-macdonald-allmode.md](ward-macdonald-allmode.md) completes the operator estimate by expanding in \(q\) before root division. Each Taylor coefficient has polynomial degree controlled by local occupations. This handles the nonzero-arm denominators whose poles can approach the unit circle as their leg exponents grow. The resulting all-cycle joint coefficient bound holds at every fixed strict pair of parameter radii; its exponential base is not uniform as both radii approach one.
