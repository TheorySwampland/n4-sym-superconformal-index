# Actual oscillatory core matching

## Result and scope

Let $W\to+\infty$, $K=tW^{1/3}$, with $t$ in a fixed compact real interval. For the actual negative central pencil, normalize $f_-(0)=1$ and write

\[
f_-(x)=a_-x^{-1}
+\left[b_-+\frac{Q^2a_-}{2}\log x\right]x^{-3}+\cdots,
\qquad Q^2=W^2+K^2.
\]

Define the regular oscillatory core solution by

\[
F_t''+y^{-1}F_t'+(y^4+t^2)F_t=0,
\qquad F_t(0)=1,
\]

and its complex amplitude $d(t)$ by

\[
F_t(y)=\sqrt{\frac6\pi}\,y^{-3/2}
\operatorname{Re}\!\left[d(t)e^{i(y^3/3-\pi/4)}\right]
+O_T(y^{-5/2}),
\qquad d(0)=1.
\tag{1}
\]

The definition includes the corresponding differentiated asymptotic. Standard oscillatory Volterra construction on $y\geq1$ gives this amplitude and the error uniformly on compact $t$ sets; there is no turning point on that positive real core ray.

Set

\[
\theta=\frac{\pi W}{2\sqrt2},\qquad
c_{\rm UV}(Q)=\frac{Q^2}{2}
\left[\log(Q/2)+\gamma_E-\frac12\right].
\]

Then actual finite-frequency matching gives

\[
\boxed{\begin{aligned}
a_-&=\frac{2\sqrt3}{\pi W}
\operatorname{Im}[d(t)e^{i\theta}]
+O_T(W^{-7/6}),\\
b_-+a_-c_{\rm UV}(Q)
&=-\frac{\sqrt3W}{2}
\operatorname{Re}[d(t)e^{i\theta}]
+O_T(W^{5/6}).
\end{aligned}}
\tag{2}
\]

The actual positive central response satisfies

\[
\boxed{m_+(W,K)-c_{\rm UV}(Q)=O_T(W^{-2}).}
\tag{3}
\]

These estimates concern polynomial-sized source/response quantities before insertion in the exact exponentially small quotient. They do not obtain an exponentially small answer by subtracting an algebraic approximation to the entire physical response. The positive-source normalization is a separate ingredient supplied by [kk-positive-core-normalization.md](kk-positive-core-normalization.md).

At $t=0$, these formulas and that positive normalization yield

\[
\boxed{
\frac{\mathcal G_{\rm odd}(W,0)}{W^2e^{-\pi W/\sqrt2}}
\longrightarrow\frac{\pi^3}{4}.
}
\tag{4}
\]

Thus the proposed comparison in equation (30) of [kk-passive-tail-envelope.md](kk-passive-tail-envelope.md), whose right-hand side at $t=0$ is $\pi^3/2$, does not hold as written for this exact quotient and its specified reflection-odd projection. This discrepancy is a normalization/observable identification result at classical order. It is not assigned a median-versus-lateral interpretation here, and it does not decide the finite-rank research proposition.

## Exact finite-interval equation

Introduce

\[
\tau(x)=\int_0^x\frac{u^2}{1+u^4}du,
\qquad T_0=\tau(\infty)=\frac\pi{2\sqrt2},
\qquad \Psi=x^{3/2}f.
\]

Direct substitution gives for the negative pencil

\[
\Psi_{\tau\tau}
+\left[W^2+K^2(1+x^{-4})-U(x)\right]\Psi=0,
\]

\[
U(x)=\frac34x^2-\frac3{2x^2}-\frac9{4x^6}.
\tag{5}
\]

The endpoint expansions are

\[
U=-\frac1{4\tau^2}+O(\tau^{-2/3})\quad(\tau\to0),
\qquad
U=\frac3{4z^2}+O(z^2)\quad(z=T_0-\tau\to0).
\tag{6}
\]

The positive pencil has the corresponding equation
$\Psi_{\tau\tau}-[W^2+K^2(1+x^{-4})+U]\Psi=0$.
The $\tau$ coordinate and the prefactor in (5) are exact, so they fix the finite outer phase and all endpoint normalizations used below.

## Core and middle matching

Put $y=W^{1/3}x$ and $\varepsilon=W^{-4/3}$. The exact negative equation in the core coordinate is

\[
F''+\left[\frac1y+\frac{4\varepsilon y^3}{1+\varepsilon y^4}\right]F'
+\left[\frac{y^4}{(1+\varepsilon y^4)^2}
+\frac{t^2}{1+\varepsilon y^4}
+\frac{3\varepsilon y^2}{1+\varepsilon y^4}\right]F=0.
\tag{7}
\]

After multiplication by $\sqrt{y(1+\varepsilon y^4)}$, the potential differs from $y^4+t^2+1/(4y^2)$ by
$O_T(\varepsilon(y^8+y^4+y^2))$ wherever $\varepsilon y^4\leq1/2$.
Choose the overlap $Y=W^{1/6}$, $x_m=W^{-1/3}Y$. On bounded $y$ intervals, the regular Frobenius integral equation has $O_T(\varepsilon)$ error. On $1\leq y\leq Y$, the unperturbed oscillatory solutions have amplitude $O_T(y^{-1})$ after the canonical transformation, with derivative amplitude $O_T(y)$. Their Green kernel and variation of constants give an interaction bound

\[
C_T\int_1^Y\frac{|\delta V(y)|}{y^2}dy
\leq C_T\varepsilon Y^7=O_T(W^{-1/6}).
\tag{8}
\]

This controls both oscillatory coefficients and their differentiated data. Equation (1) adds an $O_T(Y^{-1})$ error of the same size. The difference between $W\tau(x_m)$ and $Y^3/3$ is $O(\varepsilon Y^7)$, so it creates no additional finite phase.

In the middle interval, ending at $z=W^{-1/2}$, use the free frequency $W$. The momentum contribution has the exact integral simplification

\[
\int (1+x^{-4})d\tau=\int x^{-2}dx.
\]

Hence its interaction norm is bounded by

\[
\frac{K^2}{W}\int_{x_m}^{x_b}x^{-2}dx
\leq C_TY^{-1}=O_T(W^{-1/6}).
\tag{9}
\]

The remaining potential contributes $W^{-1}\int|U|d\tau=O(W^{-1/2})$, by (6). The oscillatory free transfer has bounded norm; its interaction-picture Volterra equation therefore preserves the two coefficients with $O_T(W^{-1/6})$ error. Consequently

\[
\Psi=\sqrt{\frac6{\pi W}}
\operatorname{Re}\!\left[d(t)e^{i(W\tau-\pi/4)}\right]
+O_T(W^{-2/3})
\tag{10}
\]

at the boundary overlap, with the derivative scaled by $W$ obeying the same error estimate.

## Boundary Bessel normalization

At the right endpoint the negative equation is the order-one Bessel equation with frequency $Q$, plus potential $O(z^2+K^2z^4)$. The canonical comparison pair is

\[
\sqrt z\,J_1(Qz),\qquad \sqrt z\,Y_1(Qz).
\]

At $z=W^{-1/2}$ their large-argument error is $O(W^{-1/2})$. The endpoint Volterra correction from the residual potential is smaller: after $v=Qz$, its interaction integral is bounded by $O_T(W^{-5/2})$. The source singularity of $Y_1$ causes no divergence because that residual starts at $z^2$. Both canonical endpoint coefficients, including the logarithmic finite term, are retained.

If the endpoint combination is $\alpha\sqrt zJ_1(Qz)+\beta\sqrt zY_1(Qz)$, matching (10) gives

\[
\alpha+i\beta
=-\sqrt3\,d(t)e^{i\theta}+O_T(W^{-1/6}).
\tag{11}
\]

Here $Q/W=1+O_T(W^{-4/3})$ and $(Q-W)W^{-1/2}=o(1)$, so replacing $Q$ by $W$ in the displayed leading oscillatory phase does not alter the stated error.

The small-argument Bessel expansions give exactly

\[
a_-=-\frac{2\beta}{\pi Q},\qquad
b_-+a_-c_{\rm UV}(Q)=\frac Q2\alpha
\tag{12}
\]

for the corresponding canonically initialized endpoint pair. Equations (11)–(12) prove (2). In particular, the boundary logarithm is canceled before estimating the response combination; a separate $O(W\log W)$ error is not inserted into (2).

## Actual positive response comparison

For (3), let $u$ be the positive central solution normalized to unit boundary source and expressed in the same Liouville variable. The positive ground-transform bound gives $|u(z)|\leq Cz^{-1/2}$ near the boundary, uniformly in $W,K$. Its flux bound also gives polynomial bounds for its derivative at $z=W^{-1/2}$.

Compare it with the unit-source solution

\[
u_K(z)=Q\sqrt z\,K_1(Qz)
\]

of the model positive Bessel equation. Its response is $c_{\rm UV}(Q)$. The actual potential differs by
$\widetilde V(z)=O(z^2+K^2z^4)$. Lagrange's identity gives the boundary response difference as a fixed half of the endpoint Wronskian and the integral of $\widetilde V u u_K$. The Wronskian at $z=W^{-1/2}$ is polynomially bounded times $e^{-c\sqrt W}$. The integral obeys

\[
\int_0^{W^{-1/2}}|\widetilde V u u_K|dz
\leq C\int_0^\infty(z^2+K^2z^4)QK_1(Qz)dz
\leq C(Q^{-2}+K^2Q^{-4}).
\tag{13}
\]

The Bessel moments converge at zero and infinity. The common source logarithm cancels in the boundary Wronskian, leaving $2(m_+-c_{\rm UV})$ up to the irrelevant orientation sign. Since $K=tW^{1/3}$ with compact $t$, (13) proves (3). This uses the exact positive solution and a bound on it, rather than an assumption that its resummed comparison is real or that an exponentially small admixture is absent.

## The zero-momentum consequence for the exact quotient

At $t=0$, $F_0(y)=J_0(y^3/3)$ and $d(0)=1$. Equations (2)–(3) imply

\[
i(b_-+a_-m_+)+\frac{\pi W^2}{4}a_-
=-\frac{i\sqrt3W}{2}e^{i\theta}+O(W^{5/6}).
\tag{14}
\]

The positive-source anchor from [kk-positive-core-normalization.md](kk-positive-core-normalization.md) is
$a(W,0)=\sqrt3e^\theta/(\pi W)[1+o(1)]$.
In the exact quotient of [kk-open-horizon-quotient.md](kk-open-horizon-quotient.md), $q_h=e^{-\theta-i\theta}$ and $|q_ha_-/a|=o(1)$. Thus

\[
m_{\rm in}-m_+
=-\frac{i\pi W^2}{2}e^{-2\theta}[1+o(1)].
\tag{15}
\]

The fast oscillatory phases cancel in (14) after multiplication by $q_h$. Since $\mathcal G_{\rm odd}=-\pi^2\operatorname{Im}(m_{\rm in}-m_+)/2$, (15) proves (4).

For compact nonzero $t$, the same calculation retains $d(t)$ and the positive determinant normalization in the quotient. Identifying that amplitude with a particular published Stokes normalization is a further explicit dictionary; the zero-momentum factor discrepancy already follows without it. No interpretation as a median or lateral completion is assumed.

All results here are classical. No claim is made about the finite first effective-order operator at its singular origin, a uniform string completion, or the original rank-polynomial proposition. The new matching derivation remains subject to separate review.
