# Exact theta pencil at a standard spectral zero

Date: 2026-10-28. Fourteenth analytic batch. Status: a new exact theta identity, an all-rank Bethe-pencil theorem, and a finite-degree branch certificate, awaiting independent review. The exploration entry and fourteenth coordination were read in full. No numerical scan or unchanged-proof review was used.

Every regular zero of an actual standard character eigenvalue produces an entire projective pencil whose regular members are genuine Bethe solutions. This is valid for every nontrivial character order, not only order three or the newly tested cyclic-six example. The decisive identity expresses the full nonlinear pencil defect as that eigenvalue times one explicit degree-six theta section.

The result concerns the complete Bethe equations and preserves all roots of the theta section. It does not by itself bound the full gamma source, the normal determinant along a large pencil, a nearby-flavour transported current, or original-cycle incidence. Those obligations remain separate.

## Complete theta section

Let $L_0=\mathbb Z+\tau\mathbb Z$, let $H\subset E_\tau$ be a standard subgroup of order $N$, and write

\[
L_H=L_0+H=\omega(\mathbb Z+\sigma\mathbb Z).
\tag{1}
\]

Choose a degree-$N$ theta section $Q_0(u)$ whose zero divisor is $H$, after a common translation fixing the original SU centre. The completed character trace from [the Kronecker calculation](kronecker-standard-spectrum.md) is

\[
T_\chi(u)=\sum_{h\in H}\chi(h)^{-1}
\widehat E_1(u+h;\tau),\qquad\chi\ne1.
\tag{2}
\]

It is elliptic on the original torus, has one simple pole at each point of $H$, and satisfies

\[
T_\chi(u+h)=\chi(h)T_\chi(u).
\tag{3}
\]

In particular, $\operatorname{Res}_{u=h}T_\chi=\chi(h)$. The completed trace is essential: the raw character sum without its period-carry constant does not generally obey (3).

The product

\[
Q_1(u)=Q_0(u)T_\chi(u)
\tag{4}
\]

is a holomorphic section of the same degree-$N$ line bundle. Its poles have been canceled by the simple zeros of $Q_0$, and it has the same original-period multipliers because $T_\chi$ is elliptic. Define the actual pencil

\[
\boxed{Q_a(u)=Q_0(u)-aQ_1(u)=Q_0(u)[1-aT_\chi(u)].}
\tag{5}
\]

For small $a$, it has exactly $N$ simple roots near the original standard roots, with

\[
u_h(a)=h+v(a\chi(h)),\qquad v(a)=a+O(a^2).
\tag{6}
\]

The unit residue at zero fixes the coefficient in (6). Every root is included. The Abel sum of the root divisor is fixed because all $Q_a$ belong to the same line bundle; after the initial common translation, the SU constraint therefore remains exact on the local pencil.

## Quotient coordinate and exact eigenvalue

Write the quotient-period character multipliers as $e^{2\pi i u_0}$ and $e^{2\pi i v_0}$, and set

\[
z=u/\omega,\qquad\beta=\alpha/\omega,
\qquad \eta=u_0\sigma-v_0,
\qquad \kappa=2\pi i u_0.
\tag{7}
\]

The nontriviality of $\chi$ means $\eta\notin\mathbb Z+\sigma\mathbb Z$. With $\theta(z)=\theta_1(z;\sigma)$ and

\[
\Phi(z,\eta)=
\frac{\theta'(0)\theta(z+\eta)}{\theta(z)\theta(\eta)},
\]

the exact completed trace is

\[
T_\chi(u)=\omega^{-1}e^{\kappa z}\Phi(z,\eta).
\tag{8}
\]

Up to a common nonzero Gaussian factor and constant rescaling of the pencil parameter, the two theta sections are therefore

\[
q_0(z)=\theta(z),\qquad
q_1(z)=e^{\kappa z}\theta(z+\eta).
\tag{9}
\]

A direct way to see the Gaussian factor is to compare the logarithmic derivative of $Q_0$ with that of $\theta(u/\omega)$. The completed trivial-character norm identifies their pole parts; after the matching antiholomorphic terms cancel by the covolume identity, their difference is an affine holomorphic function of $u$. Integration gives the stated common exponential of a quadratic polynomial.

A common factor $e^{Au^2+Bu+C}$ cancels from the balanced Bethe ratio, because
$(u+2\alpha)^2+2(u-\alpha)^2=(u-2\alpha)^2+2(u+\alpha)^2$ and the corresponding linear sums agree. No modular asymptotic or missing winding term enters (9).

The actual parent eigenvalue obeys

\[
2\pi i\omega\Lambda_\chi=:\lambda_\chi
=2E_1(2\beta)-4E_1(\beta)-S(2\beta)+2S(\beta),
\]
\[
S(v)=e^{\kappa v}\Phi(v,\eta)
+e^{-\kappa v}\Phi(v,-\eta),
\qquad E_1=\theta'/\theta.
\tag{10}
\]

Throughout the local theorem assume the actual standard point is regular and, in particular, $\theta(\beta)\theta(2\beta)\ne0$. This holds when the physical flavour and its double do not lie in $H$.

## Exact degree-six identity

For a shift $v$, define the reduced Wronskian

\[
w_v(z)=\theta(z+v)\theta(z+\eta)
-e^{\kappa v}\theta(z+v+\eta)\theta(z).
\tag{11}
\]

Set $r=e^{\kappa\beta}$ and form the full nonlinear defect

\[
\mathcal H(z)=
w_{2\beta}(z)w_\beta(z-\beta)^2
-w_{2\beta}(z-2\beta)w_\beta(z)^2.
\tag{12}
\]

The exact identity is

\[
\boxed{
\begin{aligned}
\mathcal H(z)
={}&\frac{r^2\theta(2\beta)\theta(\beta)^2\theta(\eta)}
{\theta'(0)}\,\lambda_\chi\,
\theta(z)\theta(z+\eta)\theta(2z+\eta).
\end{aligned}}
\tag{13}
\]

All parameters in (13) are finite-rank parameters. In particular, $\lambda_\chi$ is the complete actual eigenvalue in (10), including its winding and alias terms.

### Divisor proof

The theta quasi-periods give

\[
w_v(z+1)=w_v(z),\qquad
w_v(z+\sigma)=e^{-2\pi i(2z+v+\eta+\sigma)}w_v(z).
\]

Consequently $\mathcal H$ is a holomorphic degree-six theta section with

\[
\mathcal H(z+1)=\mathcal H(z),\qquad
\mathcal H(z+\sigma)
=e^{-2\pi i(6z+3\eta+3\sigma)}\mathcal H(z).
\tag{14}
\]

The exact reflection identity

\[
w_v(-z-v-\eta)=w_v(z)
\]

also gives

\[
\mathcal H(-z-\eta)=-\mathcal H(z).
\tag{15}
\]

Thus $\mathcal H$ vanishes at the four reflection-fixed points
$z=-\eta/2+E_\sigma[2]$. At the half-period representatives involving $\sigma$, the multiplier in (14) equals one, so these are actual zeros of the section, not a formal parity assertion on its cover.

Directly from (11),

\[
w_v(0)=\theta(v)\theta(\eta),\qquad
w_v(-v)=e^{\kappa v}\theta(v)\theta(\eta).
\tag{16}
\]

These identities imply $\mathcal H(0)=0$, and (15) implies $\mathcal H(-\eta)=0$. Since $\eta$ is not a period, the two endpoint zeros are distinct and are not among the four reflection-fixed zeros. They exhaust the six zeros of a nonzero section with multipliers (14). The product

\[
\theta(z)\theta(z+\eta)\theta(2z+\eta)
\]

has exactly those zeros and those multipliers. Their ratio is therefore constant. The degree count follows directly from the argument principle and (14); no assumed product formula for eigenvalue zeros is used.

To evaluate the constant, logarithmically differentiate (11) at its two endpoints:

\[
\frac{w_v'(0)}{w_v(0)}
=E_1(v)+E_1(\eta)-e^{\kappa v}\Phi(v,\eta),
\]
\[
\frac{w_v'(-v)}{w_v(-v)}
=E_1(\eta)-E_1(v)+e^{-\kappa v}\Phi(v,-\eta).
\tag{17}
\]

Subtracting the two formulas at $v=2\beta$ and twice at $v=\beta$ yields exactly $\lambda_\chi$. Equation (16) then gives

\[
\mathcal H'(0)
=r^2\theta(2\beta)\theta(\beta)^2\theta(\eta)^3\lambda_\chi.
\]

The derivative at zero of the product in (13) is $\theta'(0)\theta(\eta)^2$. This proves (13), including its normalization and sign. The identity extends across removable parameter singularities by analytic continuation; the regularity assumptions are retained when it is used for actual Bethe roots.

## Full Bethe-pencil theorem

For any degree-$N$ theta section with roots $u_j$, the self-factor $R_\alpha(0)=-1$ gives

\[
A_i=-\frac{Q(u_i+2\alpha)Q(u_i-\alpha)^2}
{Q(u_i-2\alpha)Q(u_i+\alpha)^2}.
\tag{18}
\]

Thus $A_i=1$ is precisely the vanishing at $u_i$ of the balanced Hirota expression

\[
\mathcal B(Q)(u)
=Q(u+2\alpha)Q(u-\alpha)^2
+Q(u-2\alpha)Q(u+\alpha)^2.
\tag{19}
\]

Let

\[
W_v(u)=Q_0(u+v)Q_1(u)-Q_1(u+v)Q_0(u).
\]

At a root of $Q_a$ with $Q_1(u)\ne0$, one has $a=Q_0(u)/Q_1(u)$ and

\[
Q_a(u+v)=W_v(u)/Q_1(u),\qquad W_{-v}(u)=-W_v(u-v).
\]

Therefore its actual row multiplier is

\[
\boxed{
A(u)=
\frac{W_{2\alpha}(u)W_\alpha(u-\alpha)^2}
{W_{2\alpha}(u-2\alpha)W_\alpha(u)^2}.}
\tag{20}
\]

The Gaussian and character exponent factors cancel from this ratio. Its numerator minus denominator is exactly the defect (12), times a nonzero common factor. Near the original standard root the denominator is nonzero by the stated regularity assumptions.

It follows from (13) that

\[
\boxed{\Lambda_\chi(\alpha)=0
\quad\Longleftrightarrow\quad
\text{every sufficiently small regular member of }Q_a
\text{ solves every original Bethe equation}.}
\tag{21}
\]

The reverse direction follows either from (13), or by differentiating the full branch at $a=0$: its nonzero tangent is the actual character $\chi$. The forward direction is an exact identity at every root of every small pencil member. No selected subset of equations or roots is used.

### Global regular projective pencil

The two sections have no common zero. At a zero $h$ of $Q_0$, one has

\[
Q_1(h)=Q_0'(h)\operatorname{Res}_{u=h}T_\chi
=Q_0'(h)\chi(h)\ne0.
\tag{21a}
\]

At every other point $Q_0$ is nonzero. Thus the projective pencil $[s:t]\mapsto sQ_0-tQ_1$ is basepoint-free and defines an unordered degree-$N$ root divisor at every point of $\mathbb P^1$. For a finite pencil parameter, no root can have $Q_1=0$, so the derivation of (20) applies at every regular root, not merely near the standard divisor. The point at infinity is the divisor of $Q_1$, a translated standard grid by (8)–(9).

Consequently (21) has the stronger global form

\[
\boxed{
\Lambda_\chi(\alpha)=0
\quad\Longrightarrow\quad
\text{every regular member of the full }\mathbb P^1
\text{ pencil satisfies all Bethe equations}.}
\tag{21b}
\]

The Abel class is fixed globally. Local lifts can impose the original SU sum exactly; changes of lifts, permutations, and common centre adjustments must be retained when following the family around the projective parameter sphere. Multiple-root, vector, flavour-contact, and infinity members are not silently discarded from a completed current. Equation (21b) asserts the Bethe equations on the regular locus and their meromorphic continuation, not an isolated-root formula at those singular members.

There is also a useful source statement on this physical zero-target branch. The exact gamma automorphy is

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\prod_i A_i(u)^{k_i}.
\tag{21c}
\]

On the branch, all $A_i=1$. Permutations and common translations preserve the full pair product, so (21c) makes the symmetric physical gamma source single-valued as a meromorphic function on the projective pencil. This does not make it holomorphic or constant: contact members can carry poles, and their full contributions remain necessary. No analogous boundedness or triviality of the complete normal residue density is inferred from this source descent alone.

For a nonzero eigenvalue, (13) still gives an explicit formula for the complete nonlinear pencil defect: it is proportional to $\lambda_\chi$ at every pencil point. This does not assert that the full multi-variable Bethe map away from the pencil has a common scalar factor.

## Finite-degree certificate and cyclic six

The theta defect has degree six independently of $N$ and the character order. A local row residual that vanishes to order at least seven along the exact pencil therefore vanishes identically. This gives a second, finite-jet certificate for an exact branch, although (21) is stronger.

There is an additional exact constraint. If $d=\operatorname{ord}\chi$, then (6) and ellipticity imply

\[
A_h(a)=A_0(a\chi(h)).
\]

The product of every original Bethe multiplier equals one by pair reciprocity. For local logarithms normalized at the standard point,

\[
\sum_{h\in H}\log A_0(a\chi(h))=0.
\tag{22}
\]

Thus every Taylor coefficient of $\log A_0$ whose positive degree is divisible by $d$ is exactly zero. In the cyclic-six case, vanishing of degrees one through five, together with (22), already forces order seven and hence the entire pencil identity. The newly computed cyclic-six jet certificate can consequently be promoted to an exact branch without extending that Taylor calculation. The universal formula (13) shows that a regular spectral zero alone is sufficient.

The [cyclic-six branch companion](cyclic-six-branch-current.md) supplies the explicit rational realization and the actual reduced critical current for the eight regular moving zeros of its auxiliary nonsingular curve. The present theorem supplies its structural identity; no duplicate computation of that certificate is needed.

## Translated critical polygon

There is a further exact projective consequence for a character of order $d$. In the quotient coordinate, consider the sections

\[
q_j(z)=e^{j\kappa z}\theta(z+j\eta),
\qquad j=0,\ldots,d-1,
\tag{23}
\]

with the common Gaussian factor restored on the original torus. These are sections of the same original degree-$N$ line bundle. Their zeros are the translated standard grids $H-j\omega\eta$. The sections have distinct character weights under the lifted $H$ translations and are therefore linearly independent. Because $\chi^d=1$, the theta quasi-periods make $q_d$ proportional to $q_0$.

Common translation preserves every Bethe eigenvalue. Applying (21b) at the $j$th translated standard grid shows that, when $\Lambda_\chi=0$, every adjacent projective line

\[
\boxed{\mathbb P\operatorname{span}(q_j,q_{j+1}),
\qquad j\pmod d,}
\tag{24}
\]

is a full critical Bethe pencil on its regular locus. For $d\ge3$, the branch locus therefore contains a projective $d$-gon of these exact lines. This does not identify the entire branch locus, exclude further components, or prove a smoothing of this polygon at nearby flavour. Each line still requires its own complete source, normal-density, contact, and cycle treatment.

## Coupled branch and current scope

For $\chi\ne\chi^{-1}$, the two pencils associated with $\chi$ and $\chi^{-1}$ are smooth and have transverse character tangents at the standard point. Suppose those are the only zero or retained soft directions and every other mode has been eliminated by its actual nonzero hard block. Both pencil curves lie in that exact hard graph. At the critical flavour, every retained component vanishes on their union and is therefore divisible by the product of their two local defining equations.

If the actual mixed cubic coefficient is nonzero, the quotient vector has an invertible linear part. This yields a critical common-factor form $G=C\,L$ with nodal $C$ and locally invertible $L$. The corresponding complete equal-target packet must retain the full hard density, the gamma period-carry correction, and all transported roots and branch pieces. Those current steps are addressed separately by the parent and cyclic-six companion.

Equation (21) does not establish persistence of that full common factor at nearby flavours with $\Lambda_\chi\ne0$. It also does not bound the normal determinant along a large pencil, separate simultaneous different-character singularities, or assign the original global cycle to a chosen pencil. The general multiple-soft and nearby-flavour current therefore remains an additional problem; no coefficient-window or full-index conclusion is asserted here.
