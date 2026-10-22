# Two-center integral from an exterior square

This note gives an all-rank evaluation of the rational two-center integral by a differential equation. It is a complete analytic derivation, subject to independent review. No low-rank extrapolation or summation identity is used.

## Result

For real $x$ and $b\geq0$, with $I_0(x)=1$, define

$$
I_b(x)=\int_{\mathbb R^b}
\prod_{j=1}^b\frac{1}{(y_j^2+1/4)((y_j-x)^2+1/4)}
\prod_{j<k}\frac{(y_j-y_k)^2}{1+(y_j-y_k)^2}
\prod_{j=1}^b\frac{dy_j}{2\pi}.
\tag{1}
$$

Then

$$
\boxed{
I_b(x)=\frac{\binom{2b}{b}}{b!}
\prod_{j=1}^b\frac{1}{x^2+j^2}.
}
\tag{2}
$$

Equivalently, its exponential generating function is

$$
\mathcal D_x(z)=\sum_{b\geq0}\frac{I_b(x)}{b!}z^b
={}_1F_4\!\left(\frac12;1,1,1+ix,1-ix;4z\right).
\tag{3}
$$

## Fredholm reduction

Put $w_x(y)=[(y^2+1/4)((y-x)^2+1/4)]^{-1}$. The Cauchy determinant identity gives

$$
\det\left[\frac{1}{1+i(y_j-y_k)}\right]_{j,k=1}^b
=\prod_{j<k}\frac{(y_j-y_k)^2}{1+(y_j-y_k)^2}.
\tag{4}
$$

Factor the positive integral operator on $L^2(\mathbb R,dy/(2\pi))$ with kernel $\sqrt{w_x(y)w_x(y')}/[1+i(y-y')]$ through

$$
\mathcal A(s,y)=e^{-s/2}e^{iys}\sqrt{w_x(y)},\qquad s\geq0.
$$

Its Fredholm determinant equals the determinant of $\mathcal A\mathcal A^*$ on $L^2(\mathbb R_+,ds)$, whose kernel is $e^{-(s+t)/2}F_x(s-t)$, where direct Fourier transformation gives

$$
F_x(u)=\frac{2}{1+x^2}e^{-|u|/2}e^{ixu/2}
\left(\cos\frac{xu}{2}+\frac{\sin(x|u|/2)}{x}\right).
\tag{5}
$$

The $x=0$ value is defined by continuity. Fredholm expansion using (4) proves that this determinant is exactly (3)'s left side. The operators are positive and trace class, with trace $F_x(0)=2/(1+x^2)$.

Remove $e^{ixu/2}$ by unitary conjugation. Set

$$
a=\frac{1+ix}{2},\quad b_*=\frac{1-ix}{2},\quad
c=ab_*=\frac{1+x^2}{4},\quad
A=a^2+b_*^2=\frac{1-x^2}{2},\quad B=c^2.
\tag{6}
$$

The resulting translation-invariant part of the kernel is the full-line Green kernel of

$$
L=(\partial_s^2-a^2)(\partial_s^2-b_*^2)
=\partial_s^4-A\partial_s^2+B.
\tag{7}
$$

Indeed its Fourier multiplier is $[(\xi^2+a^2)(\xi^2+b_*^2)]^{-1}$, equal to $w_x(\xi+x/2)$. On the half line the restriction of this Green kernel has the transparent left boundary condition

$$
Qy(0)=\partial_sQy(0)=0,\qquad
Q=(\partial_s-a)(\partial_s-b_*)=\partial_s^2-\partial_s+c.
\tag{8}
$$

This follows by extending a homogeneous solution to $s<0$ as a combination of $e^{as}$ and $e^{b_*s}$, both decaying at $-\infty$.

## Boundary determinant

For $x\ne0$, let $y_a(s;z)$ and $y_{b_*}(s;z)$ solve

$$
(L+ze^{-s})y=0
\tag{9}
$$

with Jost normalization $y_a(s;z)\sim e^{-as}$ and $y_{b_*}(s;z)\sim e^{-b_*s}$ as $s\to+\infty$. More precisely each mode is $e^{-as}$ or $e^{-b_*s}$ times an entire power series in $ze^{-s}$ with constant term one; this specification removes any ambiguity in the normalization. Their boundary determinant is

$$
\mathcal B(s,z)=
\det\begin{pmatrix}
Qy_a&Qy_{b_*}\\
\partial_sQy_a&\partial_sQy_{b_*}
\end{pmatrix}(s,z).
\tag{10}
$$

The normalized Evans determinant equals the Fredholm determinant:

$$
\mathcal D_x(z)=\frac{\mathcal B(0,z)}{ix(1+x^2)}.
\tag{11}
$$

Here is a direct normalization argument. For $L_z=L+ze^{-s}$ use the bilinear concomitant

$$
\mathcal C[f,g]
=fg'''-f'g''+f''g'-f'''g-A(fg'-f'g),
\qquad
\partial_s\mathcal C[f,g]=fL_zg-gL_zf.
\tag{12}
$$

Where $L_z$ is invertible, choose two left solutions $\ell_i$ satisfying (8), dual to the right solutions $y_j$ through $\mathcal C[\ell_i,y_j]=\delta_{ij}$. Their Green kernel has diagonal $G_z(s,s)=\sum_i\ell_i(s)y_i(s)$. Differentiating (9) gives $L_z\partial_z y_j=-e^{-s}y_j$. Integrating (12), and using the fixed Jost normalization at infinity, gives

$$
\mathcal C[\ell_i,\partial_z y_j](0)
=\int_0^\infty e^{-s}\ell_i(s)y_j(s)\,ds.
\tag{13}
$$

The left boundary space is isotropic for $\mathcal C$. Hence duality identifies the trace of the left side of (13) with $\partial_z\log\mathcal B(0,z)$. Consequently

$$
\partial_z\log\mathcal B(0,z)
=\int_0^\infty e^{-s}G_z(s,s)\,ds
=\partial_z\log\det(1+z e^{-s/2}L^{-1}e^{-s/2}).
\tag{14}
$$

At $z=0$, direct substitution gives $\mathcal B(s,0)=ix(1+x^2)e^{-s}$. This proves (11) near zero, and then everywhere by analytic continuation. It also excludes an unspecified exponential normalization factor.

## Exterior-square equation

Write $u=y_a$, $v=y_{b_*}$ and

$$
w_{ij}=u^{(i)}v^{(j)}-u^{(j)}v^{(i)},\qquad
w=w_{01},\qquad r=ze^{-s},\qquad q=B+r.
$$

Equation (9) is $y''''=Ay''-qy$. The six exterior-square coordinates satisfy

$$
\begin{aligned}
w_{01}'&=w_{02},&
w_{02}'&=w_{12}+w_{03},\\
w_{03}'&=w_{13}+Aw_{02},&
w_{12}'&=w_{13},\\
w_{13}'&=w_{23}+Aw_{12}+qw_{01},&
w_{23}'&=qw_{02}.
\end{aligned}
\tag{15}
$$

In particular $w_{03}-w_{12}-Aw_{01}$ is constant. Decay at infinity makes it zero. Eliminating the remaining coordinates gives

$$
w^{(5)}-2Aw'''+(A^2-4q)w'-2q'w=0.
\tag{16}
$$

Since $A^2-4B=-x^2$ and $q'=-r$, this is

$$
\left[\partial_s(\partial_s^2-1)(\partial_s^2+x^2)
-4r\left(\partial_s-\frac12\right)\right]w=0.
\tag{17}
$$

Expanding the determinant (10) and using (15) expresses it in this one coordinate:

$$
\mathcal B
=\frac12\partial_s(\partial_s-1)(\partial_s^2+x^2)w-rw.
\tag{18}
$$

Applying $\partial_s+1$ to (18), then using (17), yields the useful first-order identity

$$
(\partial_s+1)\mathcal B=r(\partial_s-1)w.
\tag{19}
$$

Let $t=ze^{-s}$ and $\theta=t\partial_t$. Jost normalization and the dependence of (9) on $ze^{-s}$ imply

$$
w(s,z)=ix e^{-s}f(t),\qquad f(0)=1,\qquad
\mathcal B(s,z)=ix(1+x^2)e^{-s}\mathcal D_x(t).
\tag{20}
$$

Equations (17) and (19) become

$$
\theta(\theta+1)(\theta+2)((\theta+1)^2+x^2)f
=2t(2\theta+3)f,
\tag{21}
$$

$$
\mathcal D_x'(t)=\frac{(\theta+2)f(t)}{1+x^2}.
\tag{22}
$$

If $f(t)=\sum_{n\geq0}f_nt^n$, equation (21) fixes

$$
n(n+1)(n+2)((n+1)^2+x^2)f_n
=2(2n+1)f_{n-1},\qquad n\geq1.
\tag{23}
$$

Writing $\mathcal D_x(t)=\sum_{n\geq0}d_nt^n$, (22) gives $d_0=1$ and $nd_n=(n+1)f_{n-1}/(1+x^2)$. Combining this relation with (23), including $d_1=2/(1+x^2)$, proves

$$
\boxed{
n^3(n^2+x^2)d_n=2(2n-1)d_{n-1},\qquad n\geq1.
}
\tag{24}
$$

Thus the Fredholm determinant itself satisfies

$$
\theta^3(\theta^2+x^2)\mathcal D_x
=2t(2\theta+1)\mathcal D_x.
\tag{25}
$$

Solving (24) gives

$$
d_n=\frac{(2n)!}{(n!)^4\prod_{j=1}^n(j^2+x^2)}.
\tag{26}
$$

Finally $I_n=n!d_n$, proving (2). All expressions in (1), (3), and (24) are continuous at $x=0$, so the restriction $x\ne0$ needed to distinguish the two Jost modes disappears by continuity. In particular

$$
I_b(0)=\frac{(2b)!}{(b!)^5}.
$$

The evaluation concerns the finite rational two-center integral (1). It does not by itself establish any exchange with a coupled Abel limit or a sum over contact sectors.
