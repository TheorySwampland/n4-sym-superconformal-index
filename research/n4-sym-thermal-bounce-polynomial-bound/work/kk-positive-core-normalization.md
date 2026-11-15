# Absolute positive-source normalization in the core limit

The exact positive central source has a fixed absolute high-frequency normalization. Combining the zero-momentum endpoint calculation with the trace-class core limit gives

\[
\boxed{
\frac{\pi W}{\sqrt3}e^{-\pi W/(2\sqrt2)}
a(W,tW^{1/3})\longrightarrow D(-t^2),
\qquad W\to+\infty,
}
\tag{1}
\]

locally uniformly for complex $t$, with every fixed $t$ derivative. Here $D(E)=\det(1-EA_0^{-1})$ is exactly the radial quartic determinant already used in the inherited core connection,

\[
A_0=-\partial_y^2-y^{-1}\partial_y+y^4
\quad\text{on }L^2(\mathbb R_+,y\,dy).
\tag{2}
\]

The regular origin and square-integrable far endpoint fix its domain. Equation (1) controls an actual full-radial source, not merely a formal core solution. It fixes the denominator normalization needed in [the exact open horizon quotient](kk-open-horizon-quotient.md). The negative-pencil numerator and the identification of the exact reflection-odd projection require their own matching; the denominator alone does not supply a future-bounce coefficient.

## Exact zero-momentum Liouville equation

At $K=0$, the positive central equation is

\[
-(Pf')'+\left[\frac{W^2x^5}{1+x^4}-3x^3\right]f=0,
\qquad P=x(1+x^4).
\tag{3}
\]

Introduce the finite optical coordinate and Liouville field

\[
S(x)=\int_0^x\frac{v^2}{1+v^4}\,dv,
\qquad H_0=S(\infty)=\frac\pi{2\sqrt2},
\qquad U(S)=x^{3/2}f(x).
\tag{4}
\]

Direct differentiation gives

\[
\boxed{
U_{SS}=[W^2+V(S)]U,
\qquad
V(S(x))=\frac34x^2-\frac3{2x^2}-\frac9{4x^6}.
}
\tag{5}
\]

The exact source normalization is $f(0)=1$, while the boundary normalizable solution $N$ is normalized by $N(x)\sim x^{-3}$. Their Liouville normalizations are therefore

\[
U_{\rm reg}(S)\sim\sqrt3\,S^{1/2},
\qquad U_N(S)\sim(H_0-S)^{3/2}.
\tag{6}
\]

In (6), the regular solution is the one with no logarithm at the critical origin. The source coefficient is recovered by a Wronskian, so no finite boundary subtraction is needed to extract it.

The two endpoint residuals are integrable. At $S=0$,

\[
V(S)=-\frac1{4S^2}+R_0(S),
\qquad R_0(S(x))=\frac3{7x^2}+O(x^2)=O(S^{-2/3}).
\tag{7}
\]

At the far endpoint, put $\tau=H_0-S$. Then

\[
V(S)=\frac3{4\tau^2}+R_1(\tau),
\qquad R_1(\tau(x))=-\frac9{5x^2}+O(x^{-6})=O(\tau^2).
\tag{8}
\]

These estimates follow from $S=x^3/3-x^7/7+\cdots$ and $\tau=x^{-1}-x^{-5}/5+\cdots$. In particular, after their inverse-square terms are removed, neither endpoint requires a growing matching radius.

## Regular Bessel comparison at a fixed interior point

For $\nu=0,1$, use the model pair

\[
u_\nu(s)=\sqrt s\,I_\nu(Ws),\qquad
v_\nu(s)=\sqrt s\,K_\nu(Ws),
\qquad\operatorname{Wr}(u_\nu,v_\nu)=-1.
\tag{9}
\]

It solves the equation with potential $(\nu^2-1/4)/s^2$. For $0<t<s$, the regular Volterra kernel satisfies

\[
0\leq
\frac{[u_\nu(s)v_\nu(t)-v_\nu(s)u_\nu(t)]u_\nu(t)}{u_\nu(s)}
\leq u_\nu(t)v_\nu(t).
\tag{10}
\]

Indeed $I_\nu,K_\nu$ are positive on the positive real ray, and their ratio is monotone by their Wronskian. The small-argument limits and large-argument expansions used here are recorded in [DLMF §10.30](https://dlmf.nist.gov/10.30) and [§10.40](https://dlmf.nist.gov/10.40). For either fixed order,

\[
\sup_{z>0}zI_\nu(z)K_\nu(z)<\infty.
\tag{11}
\]

At $z=0$ this follows from $z|\log z|\to0$ for $\nu=0$ and $zI_1K_1\to0$ for $\nu=1$; at infinity the product tends to $1/2$. Continuity handles the intervening compact interval. Thus $u_\nu(t)v_\nu(t)\leq C/W$ everywhere.

Fix an interior point $S_*=H_0/2$. The residuals in (7)–(8) are integrable on their respective intervals from an endpoint to $S_*$. The Volterra series, with (10), gives relative error at most $e^{C/W}-1=O(W^{-1})$ compared with the regular Bessel solution. It preserves the endpoint coefficient exactly. Hence

\[
\begin{aligned}
U_{\rm reg}(S_*)&=\sqrt3\,\sqrt{S_*}I_0(WS_*)[1+O(W^{-1})],\\
U_N(S_*)&=\frac2W\sqrt{H_0-S_*}
I_1(W(H_0-S_*))[1+O(W^{-1})].
\end{aligned}
\tag{12}
\]

The factor $2/W$ in the second equation is fixed by the unit coefficient of $\tau^{3/2}$, since $I_1(W\tau)\sim W\tau/2$. The factor $\sqrt3$ in the first is fixed by $x^{3/2}\sim\sqrt{3S}$ at the regular origin. Neither factor is an adjustable WKB normalization.

The same relative estimate holds for first derivatives at the fixed matching point. To see this directly, differentiate the Volterra kernel in its outer argument. At fixed positive $s$, the large-$W$ Bessel expansions give $|v_\nu'(s)|/u_\nu'(s)\leq C v_\nu(s)/u_\nu(s)$. Monotonicity of $u_\nu/v_\nu$ bounds the additional differentiated term by another constant times $u_\nu(t)v_\nu(t)$. Applying the same integral majorant proves the derivative estimate; no derivative of an unspecified asymptotic remainder is assumed.

Using the large-argument expansions in (12) now gives

\[
\begin{aligned}
U_{\rm reg}(S_*)&=\sqrt{\frac3{2\pi W}}
e^{WS_*}[1+O(W^{-1})],
&U_{{\rm reg},S}(S_*)&=W U_{\rm reg}(S_*)[1+O(W^{-1})],\\
U_N(S_*)&=\frac2{W\sqrt{2\pi W}}
e^{W(H_0-S_*)}[1+O(W^{-1})],
&U_{N,S}(S_*)&=-W U_N(S_*)[1+O(W^{-1})].
\end{aligned}
\tag{13}
\]

The sign of the second derivative uses $d\tau/dS=-1$.

## Wronskian and absolute source

The Liouville transformation preserves the weighted Wronskian:

\[
\operatorname{Wr}_S(U,V)
=[x^{3/2}]^2\frac{dx}{dS}\operatorname{Wr}_x(f,g)
=P\operatorname{Wr}_x(f,g).
\tag{14}
\]

The canonical boundary pair has $P\operatorname{Wr}(S_{\rm bdry},N)=-2$. Therefore

\[
\operatorname{Wr}_S(U_{\rm reg},U_N)=-2a(W,0).
\tag{15}
\]

Substituting (13) gives the absolute normalization

\[
\boxed{
a(W,0)=\frac{\sqrt3}{\pi W}
e^{\pi W/(2\sqrt2)}[1+O(W^{-1})].
}
\tag{16}
\]

Both endpoint comparisons in this proof are regular growing solutions on their own positive intervals. The source is obtained from their Wronskian at one fixed interior point. The estimate consequently avoids extracting an exponentially small term by subtracting two large quantities.

## Exact source ratio and the radial quartic limit

For fixed positive $W$, let $H_W=H_0^{\rm central}+W^2b$ be the actual positive central operator on $L^2(x\,dx)$, with $b=x^4/(1+x^4)$. The normalized source determinant satisfies

\[
\frac{a(W,K)}{a(W,0)}=\det(1+K^2H_W^{-1}).
\tag{17}
\]

This follows either by a resolvent trace interpolation in $K^2$, or by factoring the trace-class determinant in [kk-central-ray-source.md](kk-central-ray-source.md). The identity includes complex $K$ by entire continuation and never divides by a negative-pencil source.

Scale $x=W^{-1/3}y$, $K=tW^{1/3}$ and $\varepsilon=W^{-4/3}$. Under the corresponding unitary change of the radial Hilbert space,

\[
H_W\cong W^{2/3}A_\varepsilon,
\]

\[
A_\varepsilon=-\frac1y\partial_y\left[y(1+\varepsilon y^4)\partial_y\right]
+\frac{y^4}{1+\varepsilon y^4}-3\varepsilon y^2.
\tag{18}
\]

Thus (17) is exactly

\[
\frac{a(W,tW^{1/3})}{a(W,0)}
=\det(1+t^2A_\varepsilon^{-1}).
\tag{19}
\]

The [central core trace theorem](kk-central-core-trace-limit.md) proves $A_\varepsilon^{-1}\to A_0^{-1}$ in trace norm. Its optical-coordinate comparison controls escaping spectral modes, so this conclusion is stronger than local ODE convergence or strong resolvent convergence alone. Continuity of the Fredholm determinant then gives

\[
\det(1+t^2A_\varepsilon^{-1})
\longrightarrow\det(1+t^2A_0^{-1})=D(-t^2)
\tag{20}
\]

locally uniformly in complex $t$. For example the standard determinant series, or its multilinear expansion, bounds the difference by a constant times $|t|^2\|A_\varepsilon^{-1}-A_0^{-1}\|_1$ on each compact $t$ disk, because the inverse traces are uniformly bounded. Cauchy's formula supplies every fixed $t$ derivative. Combining (16) and (20) proves (1).

For a real compact $t$ interval, $D(-t^2)>0$, so (1) may also be written as a relative asymptotic and inverted. On complex compact sets, a relative or inverse statement requires avoiding the zeros of $D(-t^2)$; the entire convergence itself has no such exclusion.

## Identification with the inherited determinant

The operator (2) is exactly the radial operator in equation (5) of [kk-core-decay-sector.md](kk-core-decay-sector.md), obtained from the inherited scalar core by its fixed rotation. There is no additional power of three or rescaling of the spectral parameter in (20). In particular, the denominator of the inherited canonical-ray multiplier is $D(-t^2)$.

Its zero-energy Wronskian makes the normalization explicit. In the one-dimensional Schrödinger form set

\[
F(y)=\sqrt y\,I_0(y^3/3),\qquad
G(y)=\sqrt{\frac2{3\pi}}\sqrt y\,K_0(y^3/3).
\tag{21}
\]

Then $F\sim\sqrt y$ at the origin, while $G\sim y^{-1}e^{-y^3/3}$ at infinity, matching the canonical normalization in [kk-moment-real-determinant.md](kk-moment-real-determinant.md). The exact Bessel Wronskian gives

\[
\operatorname{Wr}_y(F,G)=-\sqrt{\frac6\pi}.
\tag{22}
\]

The ratio of the corresponding energy-dependent Wronskian to (22) is $D(E)$, with $D(0)=1$. Equations (16)–(22) therefore fix both the absolute outer normalization and the precise inherited core determinant.

## Scope

This theorem is an exact classical source limit with a fixed zero-momentum error estimate and a locally uniform determinant ratio limit. It does not supply a rate for the trace-norm limit, frequency derivatives of that limit, or a uniform large-$t$ asymptotic prefactor. The previously proved global source and passive-tail bounds serve different purposes.

The actual negative-pencil connection must still be matched before using (1) in the full response. In particular the full reflection-odd wall projection must not be assigned the previously proposed lateral-bounce coefficient solely because their denominator agrees. The first effective-order operator has a singular origin and is not the positive family (18); its finite-detour variation and finite-rank completion remain separate.

The exact Liouville potential, endpoint residuals, and Wronskian normalization are checked by [kk-positive-core-normalization.py](kk-positive-core-normalization.py). The endpoint integral estimates and determinant passage are proved above and in the linked trace theorem.
