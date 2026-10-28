# Complete normal spectrum of the cyclic Bethe curve

Date: 2026-10-28. Status: analytic full-source normal-determinant result, awaiting independent review. The entry and current report were reread for this batch. The original coefficient-window entropy remains unresolved.

Every nonzero cyclic Fourier block has the same exact dependence on the continuous Bethe fiber. At the regulated fifth-root parameters, its remaining coefficient is nonzero and has polynomial upper and lower bounds uniformly over all Fourier labels, including the edge labels. The complete product therefore has only $O(N\log N)$ logarithmic cost. This does not evaluate the residual zero-mode current or assign its original contour incidence.

## Physical notation

Use the full balanced kernel of [the cyclic lift](residue-noncancellation.md), with $N=3m$ and

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
\delta=\frac{\beta}{9m^2},
\]
\[
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a.
\tag{1}
\]

Set

\[
P=p^m,\qquad A=a^m,\qquad
u_r=p^r,\qquad y_r=a^r,\qquad 1\le r<m.
\tag{2}
\]

The reduced multiplier is the complete elliptic function

\[
R_A(Z)
=\frac{\theta_P(A^2Z)\theta_P(Z/A)^2}
{\theta_P(Z/A^2)\theta_P(AZ)^2}.
\tag{3}
\]

For a generic fiber $R_A(X)=R_A(Y)=R_A(Z)=\xi$, choose representatives with $XYZ=1$. The three reduced gauge points may be taken as $(1,XY,X)$; each is lifted to a full orbit of $m$th roots. The full logarithmic Bethe Jacobian then has the three-by-three Fourier blocks $L_r$ of the cyclic-lift note. Write $B_r$ for a diagonal conjugate of $L_r/m$; this conjugation does not change its determinant.

Let

\[
\mathfrak n(\xi)=\frac{(\xi+1)^2}{\xi}.
\tag{4}
\]

**Theorem.** For the physical parameters (1), there are constants $c,C>0$ and $m_0$ such that, for every $m\ge m_0$ and every $1\le r<m$,

\[
\boxed{
\det L_r(\xi)=m^3 d_{m,r}\,\mathfrak n(\xi),
\qquad
c\,m^{-16}\le |d_{m,r}|\le C\,m^3.
}
\tag{5}
\]

The first equality is an exact meromorphic identity in the full elliptic fiber coordinate $\xi$. The bounds hold uniformly over every Fourier label, with

\[
d_{m,m-r}=d_{m,r}.
\tag{6}
\]

In particular,

\[
\boxed{
\prod_{r=1}^{m-1}\det L_r(\xi)
=m^{3(m-1)}
\left(\prod_{r=1}^{m-1}d_{m,r}\right)
\mathfrak n(\xi)^{m-1},
\qquad
\left|\log\left|\prod_{r=1}^{m-1}d_{m,r}\right|\right|
=O(m\log m).
}
\tag{7}
\]

Zeros and poles at $\xi=-1,0,\infty$ are retained exactly in (5)–(7), rather than hidden in an estimate on a compact smooth subset.

## Exact Fourier theta quotient

Put

\[
\mathcal L_p(z)=z\partial_z\log\theta_p(z),\qquad
F_P(Z,u)=
\frac{\theta_P'(1)\theta_P(uZ)}
{\theta_P(u)\theta_P(Z)}.
\tag{8}
\]

For $1\le r<m$ and $\omega=e^{2\pi i/m}$,

\[
\boxed{
\sum_{j=0}^{m-1}\omega^{-rj}\mathcal L_p(z\omega^j)
=mz^r F_P(z^m,p^r).
}
\tag{9}
\]

Both sides have the same simple poles and logarithmic residues. They are invariant under $z\mapsto pz$, and transform by $\omega^r$ under $z\mapsto\omega z$. Their difference is a holomorphic elliptic function and hence constant; the nontrivial character forces that constant to vanish. This proves (9) without truncating either theta product. At $r=0$, ordinary multiplication gives
$\sum_j\mathcal L_p(z\omega^j)=m\mathcal L_P(z^m)$.

The complete physical multiplier can be rewritten as

\[
\mathcal R_p(z)
=\frac{\theta_p(a^2z)\theta_p(z/a)^2}
{\theta_p(z/a^2)\theta_p(az)^2}.
\]

Applying (9) and removing the common gauge factor $x^r$ gives the exact reduced kernel

\[
\boxed{
S_r(X)=
y_r^2F_P(A^2X,u_r)
+2y_r^{-1}F_P(X/A,u_r)
-y_r^{-2}F_P(X/A^2,u_r)
-2y_rF_P(AX,u_r).
}
\tag{10}
\]

The zero-mode kernel is

\[
K_A(X)=
\mathcal L_P(A^2X)+2\mathcal L_P(X/A)
-\mathcal L_P(X/A^2)-2\mathcal L_P(AX).
\tag{11}
\]

For reduced gauge points $Z_0,Z_1,Z_2$, the exact conjugated block is

\[
(B_r)_{aa}=\sum_{c=0}^2K_A(Z_a/Z_c)-S_r(1),
\qquad
(B_r)_{ac}=-S_r(Z_a/Z_c)\quad(a\ne c).
\tag{12}
\]

All $m$ original Fourier modes are retained by (10)–(12).

## Exact dependence on the complete fiber

The argument in this section can first be made with three distinct generic electric fugacities $t_1,t_2,t_3$, satisfying $t_1t_2t_3=p^2$. The repeated-flavor result follows by meromorphic continuation. Put $T_i=t_i^m$.

Permuting the three points of a reduced fiber changes its gauge configuration by a gauge relabeling, common translation, and possibly inversion. Changes of the chosen $m$th roots only conjugate the Fourier block. Inversion exchanges $r$ and $m-r$, and the evenness of the interaction derivative gives

\[
L_{m-r}=L_r^{\mathsf T}
\]

in compatible cyclic coordinates. Thus $\det L_r$ is symmetric in the fiber and descends to a meromorphic function of $\xi$. It also satisfies

\[
\det L_r(1/\xi)=\det L_r(\xi).
\tag{13}
\]

Its only possible poles in the fiber coordinate are $\xi=0,\infty$, corresponding to electric divisors.

Here is the pole-order calculation. Near $\xi=0$, choose the three oriented reduced edge values in the form

\[
X_e=P^{n_e}/T_{i(e)},\qquad \sum_e n_e=2.
\tag{14}
\]

The last equality follows from $\prod_eX_e=1$ and $\prod_iT_i=P^2$. If $x_e^m=X_e$ are the original edge ratios, the ratio of the weighted and unweighted pole residues in Fourier mode $r$ is

\[
\lambda_e=
\left(\frac{x_e t_{i(e)}}{p^{n_e}}\right)^r.
\tag{15}
\]

Equation (9) gives this formula directly, including the factor $u_r^{-n_e}$ from the theta quasi-period. It has

\[
\lambda_e^m=1,\qquad
\prod_e\lambda_e=1.
\tag{16}
\]

The reverse edge has the reciprocal factor. Therefore the leading singular three-by-three matrix is diagonally conjugate to the ordinary reduced graph Laplacian.

Let $k_i$ be the three leading unweighted edge coefficients. Differentiating the exact fiber identity $XYZ=1$ gives

\[
\frac1{K_A(X)}+\frac1{K_A(Y)}+\frac1{K_A(Z)}=0.
\]

At leading order this implies

\[
k_1k_2+k_2k_3+k_3k_1=0.
\tag{17}
\]

The three-vertex Laplacian consequently has rank one. A matrix of the form $\xi^{-1}M_{-1}+M_0+\cdots$, with $\operatorname{rank}M_{-1}=1$, has determinant with at most a simple pole. The same argument at $\xi=\infty$ uses edge values $X_e=P^{n_e}T_{i(e)}$, $\sum_en_e=-2$, and again has unit Fourier flux. Thus the determinant has at most a simple pole at each of zero and infinity.

At $\xi=-1$, one fiber point is the elliptic identity because $R_A(1)=-1$; the other two are reciprocal. Two reduced gauge orbits therefore coincide. The fiber derivative identity gives $2K_A(1)+K_A(Y)=0$, so the corresponding rows and columns of every Fourier block coincide. Its determinant vanishes. The inversion symmetry (13) then forces the derivative at $\xi=-1$ to vanish as well. Hence this zero has order at least two.

A meromorphic function on the $\xi$ sphere with these pole and zero orders must be a constant times (4). This proves the exact factorization in (5), initially in the generic-flavor domain and then at (1). It leaves open whether the constant is zero; the quantitative calculation below proves that it is nonzero at all sufficiently large regulated ranks.

This argument also excludes extra normal-determinant zeros split exponentially close to $\xi=-1$: the entire fiber dependence is already the exact factor (4).

## Rational determinant and the edge parameter

Let $P\to0$, keeping $A,y,u$ in the displayed formulas. The correct rational theta quotient is

\[
F_P(Z,u)\longrightarrow
\frac1{Z-1}-\frac{u}{1-u}.
\tag{18}
\]

The constant term in (18) is essential for Fourier labels near the edge. Define

\[
S_y(X)=
\frac{y^2}{A^2X-1}
+\frac{2y^{-1}}{X/A-1}
-\frac{y^{-2}}{X/A^2-1}
-\frac{2y}{AX-1},
\qquad
K_A^{(0)}=S_1.
\tag{19}
\]

The rational reduced multiplier is

\[
R_A^{(0)}(X)
=\frac{(1-A^2X)(A-X)^2}
{(A^2-X)(1-AX)^2}.
\tag{20}
\]

Its continuous fiber is described by

\[
XY+X+Y+\frac1X+\frac1Y+\frac1{XY}
=C_A,\qquad
C_A=A^2+A^{-2}+2(A+A^{-1}).
\tag{21}
\]

Take gauge points $(1,XY,X)$ and form $B_y$ from (12), replacing $K_A,S_r$ by $K_A^{(0)},S_y$. On (21), with $\xi=R_A^{(0)}(X)$, exact algebra gives

\[
\det B_y
=-\mathfrak n(\xi)
\frac{(y-A^2)^2(y-A)^4(y-1)^4(Ay-1)^2}
{y^6(A^2-1)^3(A^2+1)^2}.
\tag{22}
\]

The associated adjugate contraction is

\[
\begin{aligned}
\mathbf1^{\mathsf T}\operatorname{adj}(B_y)\mathbf1
={}&\mathfrak n(\xi)
\frac{(A^2+A+1)(y-A)^2(y-1)^2(Ay-1)^2}
{y^4(A^2-1)^2(A^2+1)^2}\\
&\times\bigl[(A^2-A+1)(y^2+1)-2Ay\bigr].
\end{aligned}
\tag{23}
\]

For a direct algebraic proof, clear the displayed denominators and reduce by

\[
X(X+1)Y^2+(X^2-C_AX+1)Y+X+1=0.
\]

Both sides then have degree at most one in $Y$. Their two coefficients agree identically as rational functions of $A,X,y$. The accompanying [exact verification](cyclic_bethe_spectrum_identity.py) performs this reduction in $\mathbb Q(A,X)[Y]$ and verifies every Laurent coefficient; it uses no numerical evaluation.

The omitted constant in (18) changes the full rational block by a rank-one matrix:

\[
B_{y,u}=B_y+\frac{u}{1-u}C_y\,\mathbf1\mathbf1^{\mathsf T},
\qquad
C_y=\frac{(y-1)^3(y+1)}{y^2}.
\tag{24}
\]

Combining (22)–(23) gives the simple complete formula

\[
\boxed{
\det B_{y,u}
=
\mathfrak n(\xi)
\frac{(y-A)^2(y-1)^4(Ay-1)^2}
{y^6(A^2-1)^3(A^2+1)^2}
\frac{
u(Ay-1)^2(A^2y-1)^2
-(y-A^2)^2(y-A)^2
}{1-u}.
}
\tag{25}
\]

The cancellation used here is the exact polynomial identity

\[
\begin{aligned}
&(y-A^2)^2(y-A)^2\\
&\quad +(A^2+A+1)(A^2-1)(y^2-1)
\bigl[(A^2-A+1)(y^2+1)-2Ay\bigr]\\
&=(Ay-1)^2(A^2y-1)^2.
\end{aligned}
\]

Formula (25) retains the edge parameter $u=p^r$ and is not a bulk-mode approximation.

## Uniform noncancellation at the physical regulator

It suffices to treat $1\le r\le m/2$, because of (6). Set $A=a^m$, $y=a^r$, $u=p^r$, and

\[
Q_{m,r}=
\left[
\frac{(a^r-a^{2m})(a^r-a^m)}
{(a^{m+r}-1)(a^{2m+r}-1)}
\right]^2.
\tag{26}
\]

The last numerator in (25) equals
$(Ay-1)^2(A^2y-1)^2(u-Q_{m,r})$.
Every factor here is nonzero at the positive regulator.

Put

\[
z=-\frac{4\pi i}{5}-\frac{\beta}{18m^2},
\qquad a=e^z.
\]

The phase comparison is particularly transparent in the exact expression

\[
Q_{m,r}=
\left[
\frac{\sinh((r-2m)z/2)\sinh((r-m)z/2)}
{\sinh((r+2m)z/2)\sinh((r+m)z/2)}
\right]^2.
\tag{27}
\]

The following alternatives cover every integer $m,r$.

* If $5\nmid m$ and $5\nmid r$, exactly one of $r-2m,r-m,r+2m,r+m$ is divisible by five. Its hyperbolic sine is real. The other three have imaginary parts bounded away from zero relative to their modulus and arguments within $O(m^{-1})$ of $\pm\pi/2$. Hence $Q_{m,r}$ lies within angular distance $O(m^{-1})$ of the negative real ray. The phase of $u=e^{-\beta r-i\pi r/5}$ stays at least $\pi/5$ from that ray. For sufficiently large $m$, this gives $|u-Q_{m,r}|\ge c(|u|+|Q_{m,r}|)$.
* If $5\nmid m$ and $5\mid r$, all relevant nonzero fifth-root phases stay separated from zero and $Q_{m,r}=1+O(m^{-1})$, uniformly for $r\le m/2$. Meanwhile $|u|\le e^{-5\beta}<1/32$.
* If $5\mid m$ and $5\nmid r$, the same estimate $Q_{m,r}=1+O(m^{-1})$ holds. Here $|u|\le e^{-\beta}<1/2$.
* If $5\mid m$ and $5\mid r$, expression (27) is positive real. Uniformly for $r\le m/2$,
  \[
  Q_{m,r}
  =
  \left[
  \frac{(2m-r)(m-r)}{(2m+r)(m+r)}
  \right]^2[1+O(m^{-2})]
  \ge1/30
  \]
  at sufficiently large $m$. If $r/5$ is odd, $u<0$. If $r/5$ is even, $r\ge10$ and $|u|\le e^{-10\beta}<1/1000$.

Thus a uniform constant gives

\[
|u-Q_{m,r}|\ge c|Q_{m,r}|
\tag{28}
\]

for every $1\le r\le m/2$. This is a phase-sensitive bound for the full rational block, including all fifth-root resonances and the edge labels.

For $1\le k\le3m$,

\[
|1-a^k|\ge1-|a|^k
\ge c\,k/m^2.
\tag{29}
\]

The factors with offsets $m-r$, $2m-r$, and $m+r$ in (25) therefore have uniform polynomial lower bounds. Also $|A^2+1|$ stays bounded below, and $|A^2-1|\ge c/m$. On any fixed compact set of $\xi$ away from $0,-1,\infty$, equations (25), (28), and (29) imply

\[
c\,m^{-16}\le
\left|\frac{\det B_{y_r,u_r}}{\mathfrak n(\xi)}\right|
\le C\,m^3.
\tag{30}
\]

The exponents are deliberately nonoptimal. Their uniformity in every Fourier label is the relevant point.

## Transfer to the exact elliptic curve

The exact fiber factorization permits evaluation at one fixed ordinary value, for example $\xi=2$. At this value all three effective fiber points have representatives in a fixed bounded annulus, with polynomial separation from the effective flavor divisors.

For $5\nmid m$, this follows from the nondegenerate rational limit at the corresponding nontrivial fifth root $A$. The fiber value two is separated from the zero, pole, identity, and puncture values. For $5\mid m$, $A=1+O(m^{-1})$ and all three fiber points lie at distance $O(m^{-1})$ from one. Rescaling $Z=1+(A-1)w$ gives the finite rational limit

\[
R_A^{(0)}(Z)\longrightarrow
\frac{(w+2)(w-1)^2}{(w-2)(w+1)^2}.
\]

Its fiber at two is bounded and separated from the zero and pole locations. This supplies polynomial, rather than rank-independent, clearance. The exponentially small elliptic product corrections preserve those root neighborhoods.

For $1\le r\le m/2$, the infinite products in (8) give, on these polynomial-clearance sets,

\[
F_P(Z,p^r)
=
\frac1{Z-1}-\frac{p^r}{1-p^r}
+O(m^C e^{-c m}),
\tag{31}
\]

with constants independent of $r$. Indeed $|p^r|\le|p|<1$ and
$|P/p^r|=|p|^{m-r}\le e^{-\beta m/2}$.
The denominators $1-p^r$ are uniformly separated from zero. Every additional loss comes from a fixed number of polynomial-clearance factors.

The exact effective fiber differs from the rational fiber by exponentially small amounts times a polynomial in $m$. This follows from the normally convergent theta products and the degree-three rational equation; a multiple rational root can be treated by a small Rouché circle and a fixed root-exponent loss. No rank-independent separation between distinct fiber roots is required.

Consequently each exact three-by-three determinant at $\xi=2$ differs from (25) by $O(m^C e^{-cm})$. This error is smaller than the lower bound in (30), uniformly over all $r\le m/2$. Equations (5)–(6) follow. There is no unestimated band of $O(\log m)$ edge modes in this conclusion.

## Consequence and limit

The complete nonzero-mode determinant has no additional fiber zeros or poles beyond the exact factor in (7), and its remaining rank-dependent coefficient has no $N^2$ logarithmic cost. If the full numerator is written as its exact fiber norm to the $m$th power, division by these normal blocks leaves only one power of that norm, multiplied by a subquadratic coefficient.

This is a statement about the complete normal determinant on the cyclic family. The Fourier-zero block still contains the common-translation direction and the continuous tangent, and its nonzero normal direction must enter the actual excess-residue construction. The residual component period, its physical cap completion, and its incidence in the original index are not evaluated here. No coefficient lower bound is inferred by dividing an isolated numerator by a normal determinant.

## Source and calculation

The full kernel, cyclic lift, and Fourier block are inherited from [residue-noncancellation.md](residue-noncancellation.md). The theta quotient (9), the exact fiber factor (5), the rational identities (22)–(25), and the all-label regulator bound are derived here. The rational identities were checked by exact symbolic reduction using [cyclic_bethe_spectrum_identity.py](cyclic_bethe_spectrum_identity.py), with both reported equalities passing. This was algebraic verification within the derivation, not a numerical entropy experiment or a separately commissioned independent review. No report, old source, or global contour prescription was modified.
