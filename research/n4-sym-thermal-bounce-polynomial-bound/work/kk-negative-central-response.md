# Polynomial coefficient bound for the negative central pencil

## Result

Let $W,K\geq0$ and $Q=\sqrt{W^2+K^2}\geq1$. For the origin-regular solution of the negative central pencil

\[
\mathcal L_-f_-=
-[x(1+x^4)f_-']'
-\left[K^2x+\frac{W^2x^5}{1+x^4}+3x^3\right]f_-=0,
\qquad f_-(0)=1,
\tag{1}
\]

define its boundary coefficients in the fixed logarithmic convention by

\[
f_-(x)=\frac{a_-}{x}
+\frac{Q^2a_-\log x/2+b_-}{x^3}
+o(x^{-3}).
\tag{2}
\]

For the positive central pencil, write the corresponding expansion as

\[
f_+(x)=\frac{a_+}{x}
+\frac{-Q^2a_+\log x/2+b_+}{x^3}
+o(x^{-3}),
\qquad m_+=b_+/a_+.
\tag{3}
\]

The positivity and finiteness of $a_+$ are supplied by [kk-central-ray-source.md](kk-central-ray-source.md). The following bounds are uniform, including $K=0$:

\[
\boxed{
|a_-|\leq C_g(Q):=e^{\pi/(4\sqrt2Q)},
\qquad
|b_-|\leq C_g(Q)\mathcal B(Q),
\qquad |m_+|\leq\mathcal B(Q),
}
\tag{4}
\]

where

\[
\mathcal B(Q)=\left(\frac54+\frac12\log Q\right)Q^2
+\frac7{16Q^2}.
\tag{5}
\]

In particular,

\[
|b_-|\leq3Q^2(1+\log Q),\qquad
|m_+|\leq2Q^2(1+\log Q).
\tag{6}
\]

The negative source $a_-$ may vanish; no division by it is used. These are bounds for the actual two scalar pencils and their stated boundary convention. They are not an estimate of an independently defined thermal state.

## Ground transform and global negative energy

Set

\[
\chi=(1+x^4)^{-1/4},\qquad f_\pm=\chi g_\pm,
\qquad p=x\sqrt{1+x^4},
\]

\[
u_0=\frac{x^3}{(1+x^4)^{3/2}},\qquad
V=\frac{K^2x}{\sqrt{1+x^4}}
+\frac{W^2x^5}{(1+x^4)^{3/2}}.
\tag{7}
\]

Then $(pg_\pm')'=(u_0\pm V)g_\pm$. Define

\[
Z=\sqrt{pV}
=\sqrt{K^2x^2+\frac{W^2x^6}{1+x^4}},
\qquad q_0=Z/p,
\qquad v_-=pg_-'/Z.
\tag{8}
\]

For $x>0$, $Z>0$ and $Z'$ is nonnegative. The negative equation gives

\[
g_-'=q_0v_-,\qquad
v_-'=(u_0/Z-q_0)g_--(Z'/Z)v_-.
\]

Consequently $E_-=g_-^2+v_-^2$ obeys

\[
E_-'
=2\frac{u_0}{Z}g_-v_--2\frac{Z'}Z v_-^2
\leq\frac{u_0}{Z}E_-.
\tag{9}
\]

There is a bound that remains uniform in the radial limit $K\to0$:

\[
Z\geq\frac{Qx^3}{\sqrt{1+x^4}},\qquad
\frac{u_0}{Z}\leq\frac1{Q(1+x^4)}.
\tag{10}
\]

Regularity at zero gives $g_-(0)=1$ and $v_-(0)=0$. For $K>0$, $v_-\sim-Kx/2$. At $K=0$, $W=Q>0$ and $v_-=x/(4W)-Wx^3/6+o(x^3)+O(x^5/W)$, which still tends to zero. Thus no rank- or momentum-dependent origin cutoff is required in (9).

Since $\int_0^\infty(1+x^4)^{-1}dx=\pi/(2\sqrt2)$, integration gives the global estimate

\[
\boxed{|g_-|^2+|v_-|^2\leq e^{\pi/(2\sqrt2Q)}=C_g(Q)^2.}
\tag{11}
\]

This estimate crosses all zeros of the oscillating solution; it never divides by $g_-$.

## Source limit and tail control

The elementary inequalities

\[
Z\leq Qx,\qquad
q_0=Z/p\leq\frac Q{\sqrt{1+x^4}}
\tag{12}
\]

imply, for $x\geq1$,

\[
|pg_-'(x)|\leq C_gQx,
\qquad |g_-'(x)|\leq C_gQ/x^2.
\]

Therefore $a_-:=\lim_{x\to\infty}g_-(x)$ exists and

\[
|a_-|\leq C_g,\qquad
|a_--g_-(x)|\leq C_gQ/x.
\tag{13}
\]

As $x\chi(x)\to1$, this is exactly the source coefficient in (2).

To extract the response, let $j_-=pg_-'$ and define

\[
J_-:=\lim_{x\to\infty}
\bigl[j_-(x)+Q^2a_-\log x\bigr].
\tag{14}
\]

For any $R\geq1$, its exact tail expression is

\[
\begin{aligned}
J_-={}&j_-(R)+Q^2a_-\log R\\
&+\int_R^\infty
\left[u_0g_-+(Q^2/x-V)a_-+V(a_--g_-)\right]dx.
\end{aligned}
\tag{15}
\]

The integral converges absolutely. Indeed, for $x\geq1$,

\[
u_0\leq x^{-3},\qquad
0\leq Q^2/x-V\leq\frac{3Q^2}{2x^5},
\qquad V\leq Q^2/x.
\tag{16}
\]

Using (13), equations (15)–(16) give

\[
|J_-|\leq C_g\left[
QR+Q^2\log R+\frac1{2R^2}
+\frac{3Q^2}{8R^4}+\frac{Q^3}{R}\right].
\tag{17}
\]

Since $p=x^3[1+O(x^{-4})]$, integrating $g_-'=j_-/p$ back from infinity gives

\[
g_-(x)=a_-+
\frac{Q^2a_-\log x/2+Q^2a_-/4-J_-/2}{x^2}
+o(x^{-2}).
\]

The factor $\chi=x^{-1}[1+O(x^{-4})]$ does not change the displayed response coefficient. Hence

\[
b_-=Q^2a_-/4-J_-/2.
\tag{18}
\]

Putting $R=Q$ in (17) proves the negative bounds in (4).

## Positive response ratio

For the positive equation, $g_+>0$ is increasing and tends to $a_+>0$. Write $v_+=pg_+' /Z$ and $w=v_+/g_+$. Its differential equation is

\[
w'=q_0(1-w^2)+u_0/Z-(Z'/Z)w.
\tag{19}
\]

The ratio $Z/x=\sqrt{K^2+W^2x^4/(1+x^4)}$ is increasing, so $Z'/Z\geq1/x$. Equations (10) and $x\leq1+x^4$ imply $u_0/Z\leq1/x$ for $Q\geq1$. At the barrier $w=1$, the right-hand side of (19) is therefore nonpositive. With $w(0)=0$ and $w\geq0$, this proves

\[
0\leq v_+\leq g_+.
\tag{20}
\]

Normalize $H=g_+/a_+$. Then $0<H\leq1$ and

\[
0\leq pH'\leq Z\leq Qx,\qquad
0\leq1-H(x)\leq\min(1,Q/x),\quad x\geq1.
\tag{21}
\]

The positive renormalized flux

\[
J_+:=\lim_{x\to\infty}[pH'(x)-Q^2\log x]
\]

has the exact representation

\[
\begin{aligned}
J_+={}&pH'(R)-Q^2\log R\\
&+\int_R^\infty
\left[u_0H+(V-Q^2/x)+V(H-1)\right]dx.
\end{aligned}
\tag{22}
\]

Equations (16) and (21) bound its absolute value by the bracket in (17), now without $C_g$. Integration back from infinity gives

\[
m_+=-Q^2/4-J_+/2.
\tag{23}
\]

The choice $R=Q$ proves $|m_+|\leq\mathcal B(Q)$ and completes (4)–(6).

## Use in the open connection

The estimates control the coefficients of the reflected regular-origin solution and the central comparison response by explicit polynomials and a logarithm. They retain the exact dimension-three boundary logarithm and hold uniformly at $K=0$. No boundary Bessel approximation or high-frequency source phase is used.

In an exact open-connection identity involving these coefficients, they can supply numerator bounds once the relevant solution and its logarithm branch have been identified. The positive source denominator and the horizon-loop weight are separate inputs. This note does not infer a semiclassical sector from an algebraic approximation to the full response.
