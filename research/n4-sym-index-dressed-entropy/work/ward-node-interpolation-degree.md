# Interpolation degree at the original node

Continuation (2026-10-20): [all-degree regularity](ward-node-interpolation-regularity.md) now removes the complete groups' mixed poles and gives their axis limits. The [actual fixed-rank source asymptotic](ward-node-fixed-rank-source-obstruction.md) disproves the prospective uniform \(\exp(C\sqrt{Dr})\) group envelope discussed below. The weaker universal exponential source-base target remains open.

Date: 2026-10-20. The complete original-node operator admits an exact expansion by the size of an interpolation Macdonald partition. At native rank \(N\), only interpolation degrees \(D\le N\) contribute. The first two complete degree groups can be written without mixed-parameter poles and have explicit joint-axis limits in the original source frame. The all-degree regularity and source norm estimate are not established here. In particular, the Gaussian factors in the interpolation normalization are not separately available as a source bound. The new deductions below await independent review.

## Complete eigenvalue and interpolation convention

Use the ordinary-frame operator \(\mathsf B_N\) from [the row-source note](ward-node-row-source.md). Its coherent source matrix is \(\Phi_N=\mathsf B_NJ\), where \(Jp_m=-p_m\). Put

\[
\mathsf B(\xi)=\sum_{N\ge0}\xi^N\mathsf B_N,
\qquad
G(\xi;q,u)=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\tag{1}
\]

At generic parameters, \(\mathsf B_N\) is diagonal in the ordinary basis \(P_\lambda(\,\cdot\,;q,u^{-1})\), with complete eigenvalue

\[
\mathcal A_\lambda(\xi)
=G(\xi;q,u)
\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
\tag{2}
\]

Let \(I_\mu(X;p,t)\) be the interpolation symmetric function normalized to have top homogeneous component \(P_\mu(X;p,t)\), with nodes
\[
X(\lambda;p,t)=(p^{-\lambda_i}t^{i-1})_{i\ge1}.
\]
This is the convention in [Olshanski, Section 2](https://arxiv.org/html/1712.08018v2#S2). In this note use
\[
p=q^{-1},\qquad t=u,\qquad
X_\lambda=(q^{\lambda_i}u^{i-1})_{i\ge1}.
\tag{3}
\]
Simultaneous inversion of the ordinary Macdonald parameters leaves \(P_\lambda\) unchanged, so the top component in this interpolation convention is also \(P_\lambda(\,\cdot\,;q,u^{-1})\).

For a cell \(s\in\mu\), let \(a(s)\) and \(l(s)\) be its arm and leg lengths. Set
\[
d_\mu(q,u)=\prod_{s\in\mu}\bigl(u^{l(s)}-q^{a(s)+1}\bigr),
\qquad
V_\mu(\xi;q,u)=
\prod_{(i,j)\in\mu}\frac{1-q^ju^i}{1-\xi q^ju^i}.
\tag{4}
\]
The empty products equal one.

## Exact extraction by interpolation degree

The complete eigenvalue can also be written

\[
\mathcal A_\lambda(\xi)
=
\operatorname{Exp}\!\left[
\xi\frac{1-qu}{1-q}X_\lambda
\right].
\tag{5}
\]

Indeed, its logarithm has \(m\)-th coefficient
\[
\frac1m\frac{1-(qu)^m}{1-q^m}
\sum_{i\ge1}q^{m\lambda_i}u^{m(i-1)}.
\]
The row products in (5) telescope to (2).

Applying [Olshanski, Lemma 5.8](https://arxiv.org/html/1712.08018v2#S5.SS4) with base parameters \((p,t)=(q^{-1},u)\), \(a=\xi/q\), \(b=u\xi\), and initial partition empty gives

\[
\boxed{
\mathcal A_\lambda(\xi)
=G(\xi;q,u)
\sum_{\mu\subseteq\lambda}
\xi^{|\mu|}
\frac{I_\mu(X_\lambda;q^{-1},u)}{d_\mu(q,u)}
V_\mu(\xi;q,u).
}
\tag{6}
\]

Here is the scalar normalization explicitly. The specialization in that lemma has alphabet
\[
\frac{b-a}{1-u}.
\]
The principal evaluation of \(Q_\mu(\,\cdot\,;q^{-1},u)\) at this alphabet is
\[
\xi^{|\mu|}
\frac{\prod_{(i,j)\in\mu}(1-q^ju^i)}
{d_\mu(q,u)}.
\]
In the remaining product in the lemma, changing from base \(q^{-1}\) to base \(q\) gives
\[
\prod_{i\ge1}
\frac{(\xi q^{\mu_i+1}u^i;q)_\infty}
{(\xi u^{i-1};q)_\infty}
=
\frac{G(\xi;q,u)}
{\prod_{(i,j)\in\mu}(1-\xi q^ju^i)}.
\]
These two factors prove (6). The restriction \(\mu\subseteq\lambda\) is the interpolation extra-vanishing property. Formula (6) is initially a generic rational identity and a formal series in \(\xi\); it does not require an absolute estimate of separate interpolation summands.

Let \(\widehat X\) denote the commuting spectral alphabet whose power sums act on \(P_\lambda\) with eigenvalues \(p_m[X_\lambda]\). Define the complete degree group

\[
\mathsf C_D(\xi;q,u)
=
\sum_{\mu\vdash D}
\frac{V_\mu(\xi;q,u)}{d_\mu(q,u)}
I_\mu(\widehat X;q^{-1},u).
\tag{7}
\]

Then (6) gives the exact all-shape extraction

\[
\boxed{
\mathsf B(\xi)
=G(\xi;q,u)\sum_{D\ge0}\xi^D\mathsf C_D(\xi;q,u),
\qquad
\mathsf C_0=\mathsf I.
}
\tag{8}
\]

At fixed source degree \(r\), extra vanishing also kills the groups \(D>r\). Extracting native rank gives

\[
\boxed{
\mathsf B_N\big|_{\Lambda_r}
=
\sum_{D=0}^{\min(N,r)}
[\xi^{N-D}]
\bigl(G(\xi;q,u)\mathsf C_D(\xi;q,u)\bigr)
\big|_{\Lambda_r}.
}
\tag{9}
\]

The cutoff \(D\le N\) is exact. It concerns the interpolation size in (7), and does not identify \(D\) with an inverse-Pieri transfer length.

The observables in (7) can be recovered from the original operators without a separate change of basis:

\[
\boxed{
p_m[\widehat X]
=
\frac{1-q^m}{1-(qu)^m}\,
m[\xi^m]\log\mathsf B(\xi).
}
\tag{10}
\]

In particular,
\[
p_1[\widehat X]=\frac{1-q}{1-qu}\mathsf B_1,
\qquad
p_2[\widehat X]
=\frac{1-q^2}{1-q^2u^2}
\bigl(2\mathsf B_2-\mathsf B_1^2\bigr).
\tag{11}
\]
The logarithm in (10) is formal with constant term \(\mathsf B_0=\mathsf I\).

## Normalized interpolation factor

The own-node normalization in this convention is

\[
I_\mu(X_\mu;q^{-1},u)
=(-1)^D q^{n(\mu')}u^{n(\mu)}d_\mu(q,u),
\qquad D=|\mu|.
\tag{12}
\]

This follows by converting the usual shifted-Macdonald own-node product; see [Okounkov, equation (1.5)](https://arxiv.org/pdf/q-alg/9608021). Thus (7) is equivalently

\[
\mathsf C_D
=(-1)^D
\sum_{\mu\vdash D}
q^{n(\mu')}u^{n(\mu)}
V_\mu(\xi;q,u)\,\mathsf E_\mu,
\qquad
\mathsf E_\mu=
\frac{I_\mu(\widehat X;q^{-1},u)}
{I_\mu(X_\mu;q^{-1},u)}.
\tag{13}
\]

The factors \(q^{n(\mu')}u^{n(\mu)}\) resemble the row-packet weights in [the summed-packet note](ward-node-summed-packet.md). However, \(\mathsf E_\mu\) has both axis denominators and mixed resonance denominators. Equation (13) therefore supplies no estimate by dropping \(\mathsf E_\mu\) or assigning it a uniform norm. Cancellation must be retained within the complete group.

## Degree one and degree two

Write \(p_m=p_m[\widehat X]\), \(e_2=(p_1^2-p_2)/2\), and set
\[
v=qu,\qquad
L=\frac{1-v}{1-\xi v},\qquad
R_q=\frac{1-vq}{1-\xi vq},\qquad
R_u=\frac{1-vu}{1-\xi vu}.
\tag{14}
\]
The interpolation polynomials needed at the first two degrees are

\[
\begin{aligned}
I_{(1)}&=p_1-\frac1{1-u},\\
I_{(1,1)}&=
e_2-\frac{u}{1-u}p_1
+\frac{u^2}{(1-u)(1-u^2)},\\
I_{(2)}&=
A+\frac{(1-u)(1+q)}{q-u}I_{(1,1)},\\
A&=
p_2-(1+q)p_1+\frac{q+u+qu}{1-u^2}.
\end{aligned}
\tag{15}
\]

They follow directly from their ordinary Macdonald top components and vanishing at the smaller interpolation nodes. In (15), \(A\) is a polynomial observable and is unrelated to the complete scalar eigenvalue \(\mathcal A_\lambda\).

The first group is

\[
\boxed{
\mathsf C_1
=\frac{L}{1-q}
\left(p_1-\frac1{1-u}\right).
}
\tag{16}
\]

At degree two, \(d_{(2)}=(1-q)(1-q^2)\) and \(d_{(1,1)}=(u-q)(1-q)\). Keeping the two summands together gives

\[
\boxed{
\begin{aligned}
\mathsf C_2
={}&\frac{L R_q}{(1-q)(1-q^2)}\,A\\
&+
\frac{L\bigl[(1-v)+\xi v(1-q-u+v^2)\bigr]}
{(1-q)^2(1-\xi vu)(1-\xi vq)}
\,I_{(1,1)}.
\end{aligned}
}
\tag{17}
\]

The mixed pole cancels through the elementary identity

\[
\frac{(1-q)R_u-(1-u)R_q}{u-q}
=
\frac{(1-v)+\xi v(1-q-u+v^2)}
{(1-\xi vu)(1-\xi vq)}.
\tag{18}
\]

All denominators in (15)–(17), after using the grouped expression (17), are nonzero on \(|q|,|u|,|\xi|<1\). Equations (11), (16), and (17) consequently make \(\mathsf C_1\) and \(\mathsf C_2\) holomorphic there on every finite source-degree space. This assertion includes the coordinate axes and the mixed diagonal \(q=u\).

Let \(\mathsf T\) be the Bernstein zero mode denoted \(B_0\) in [the Frobenius-dressing note](ward-node-frobenius-dressing.md). The distinction from the rank-zero coefficient \(\mathsf B_0=\mathsf I\) is intentional. At \(q=u=0\), that note gives
\[
\mathsf B_N=\mathsf T^N,
\qquad
p_1[\widehat X]=\mathsf T,\qquad
p_2[\widehat X]=\mathsf T^2.
\]
Thus (16)–(17) have the joint limits

\[
\boxed{
\mathsf C_1(\xi;0,0)=\mathsf T-\mathsf I,
\qquad
\mathsf C_2(\xi;0,0)=\mathsf T^2-\mathsf T.
}
\tag{19}
\]

These two limits are independent of \(\xi\). The second follows because \(I_{(1,1)}\to(p_1^2-p_2)/2=0\), while \(A\to\mathsf T^2-\mathsf T\).

## Remaining estimate

Equation (8) supplies an exact size grading of the complete source, and (17) demonstrates a mixed-pole cancellation inside one nontrivial grade. It does not establish that every \(\mathsf C_D\) is jointly holomorphic through all parameter resonances, or that its coefficient-majorant source norm is controlled uniformly in \(D\) and \(r\). No all-degree axis limit is claimed.

In particular, the total origin identity
\[
G(\xi;0,0)^{-1}\mathsf B(\xi;0,0)
=(1-\xi)(1-\xi\mathsf T)^{-1}
\]
cannot alone determine the limit of each group in (8): residual \(\xi\)-dependence of the groups could mix different interpolation degrees.

A useful next result would control the complete operator group on \(\Lambda_r\), including its resonance cancellations, by a bound of the form \(\exp(C\sqrt{Dr})\), with the remaining strict-radius and rank costs stated explicitly. Together with \(D\le N\), this type of bound would have the subquadratic-rank source growth needed by [the thermal skew-trace criterion](ward-node-thermal-skew-trace.md). Such a bound is not obtained from the scalar interpolation weights, the individual normalized operators in (13), or the displayed low-degree formulas alone.
