# The actual rank-six packet collision

Date: 2026-10-20. At the physical \(N=6\) regulator, the horizontal two-packet collision at \(\lambda=-1\) has two distinct labeled Bethe branches. After three regular even equations are eliminated, its exact local ideal is

$$
\boxed{
I=\bigl(d_0(d_0^2-d_1^2),\,d_1(d_0^2-d_1^2)\bigr).
}
\tag{1}
$$

Thus the original collision contains both a reduced node and a length-one embedded point. The squared-difference quotient \(x_r=d_r^2\), with the odd equations divided by \(d_r\), has the smooth ideal \((x_0-x_1)\). The nonzero coefficients needed for this statement are certified below using the full physical theta multiplier. The complete elliptic-gamma source is a nonzero holomorphic unit times \(d_0^2d_1^2\).

Combined with [the complete-orbit Koszul quotient](finite-beta-packet-collision-quotient.md), this resolves this actual collision into a smooth quotient curve carrying the full proper source class. There is no separate point-supported homology summand in the quotient model. This does **not** mean that a labeled branch is isolated, that the original embedded structure can be discarded, or that its trace is obtained by continuing only the restricted ratio \(\mathcal W_6/\Delta_2\). In particular, the full source jet must be transported through the quotient. This note settles the local horizontal \(N=6\) geometry; it does not settle general \(k\), the vertical collision, or the complete continuous-group trace. These deductions await independent review.

## Physical function

Keep

$$
\beta=\frac{\pi}{\sqrt{15}},\quad
p=e^{-\beta-i\pi/5},\quad
\delta=\frac{\beta}{36},\quad
t=e^{-\delta+2\pi i/5},\quad
v=pe^{\delta/2+4\pi i/5},\quad tv^2=p^2.
\tag{2}
$$

The complete source and its multiplier are

$$
W(x)=
\frac{\Gamma(tx;p,p)\Gamma(t/x;p,p)
\Gamma(vx;p,p)^2\Gamma(v/x;p,p)^2}
{\Gamma(x;p,p)\Gamma(1/x;p,p)},
$$
$$
R(x)=-x\frac{\theta(tx;p)}{\theta(t/x;p)}
\left[\frac{\theta(vx;p)}{\theta(v/x;p)}\right]^2,
\qquad
D(x)=x\partial_x\log R(x).
\tag{3}
$$

A prime on \(D\) means a derivative with respect to \(\log x\). The \(N=6\) equations are \(A_i=\prod_{j\ne i}R(z_i/z_j)=1\). All logarithms of \(A_i\) used below are their local branches vanishing at the collision.

The effective two-packet multiplier satisfies

$$
R_*(c^2)=R(c)R(-c)=-1.
\tag{4}
$$

Choose the nonidentity inverse pair in this fiber. A representative certified below is

$$
\log c\simeq
-0.853856864118098518
+1.364047702120987058\,i.
\tag{5}
$$

The six particle positions at the collision are \((1,1,-1,-1,c,-c)\). Since \(R(1)=-1\), \(R(-1)=1\), and (4) holds, these positions solve the full physical equations. The effective fiber has the three distinct points \(1,c^2,c^{-2}\), modulo \(p^{2\mathbb Z}\).

Define

$$
\begin{gathered}
a=D(1),\quad b=D(-1),\quad c_D=D(c),\quad d_D=D(-c),\\
h=c_D+d_D,\qquad
S=D'(c)+D'(-c),\qquad
J=D'(c)-D'(-c).
\end{gathered}
\tag{6}
$$

The degree-three fiber identity gives the exact relation

$$
\boxed{h=-2(a+b).}
\tag{7}
$$

Indeed, the three logarithmic inverse derivatives of the effective fiber sum to zero. The inverse pair has equal derivative, so \(D_*(c^2)=-2D_*(1)\); the multiplication identity \(D(x)+D(-x)=2D_*(x^2)\) gives (7).

## Even equation

Use additive coordinates with the mean of the third pair fixed as the translation gauge:

$$
\begin{array}{ll}
u_1=B+E+d_0,&u_2=B+E-d_0,\\
u_3=i\pi+B-E+d_1,&u_4=i\pi+B-E-d_1,\\
u_5=\log c+Z,&u_6=\log c+i\pi-Z.
\end{array}
\tag{8}
$$

Write \(\ell_i=\log A_i\), and introduce the three even target coordinates

$$
\begin{aligned}
H_{\rm m}&=\frac{\ell_1+\ell_2+\ell_3+\ell_4}{4},\\
H_{\rm d}&=\frac{\ell_1+\ell_2-\ell_3-\ell_4}{4},\\
H_{\rm t}&=\frac{\ell_5-\ell_6}{2},
\end{aligned}
\qquad
g_0=\frac{\ell_1-\ell_2}{2},\quad
g_1=\frac{\ell_3-\ell_4}{2}.
\tag{9}
$$

These are five independent coordinates on \(\sum_i\ell_i=0\). Each \(H\) is even under the two independent pair swaps. Each \(g_r\) is odd in \(d_r\) and even in the other difference. Consequently, exactly and to all orders,

$$
g_r=d_rL_r(B,E,Z,x_0,x_1),\qquad x_r=d_r^2,
\tag{10}
$$

with the functions on the right holomorphic.

Put \(m=(x_0+x_1)/2\), \(n=(x_0-x_1)/2\). Direct differentiation of the complete functions (3) gives

$$
H_{\rm m}=hB-\frac S2m+O_2,
$$
$$
\begin{pmatrix}H_{\rm d}\\H_{\rm t}\end{pmatrix}
=K\begin{pmatrix}E\\Z\end{pmatrix}
+\begin{pmatrix}-S/2\\J\end{pmatrix}n+O_2,
\qquad
\boxed{
K=
\begin{pmatrix}
4b+h&d_D-c_D\\
2(d_D-c_D)&2(h+b)
\end{pmatrix}.}
\tag{11}
$$

Here \(O_2\) has degree at least two in the analytic variables \(B,E,Z,x_0,x_1\). At the actual parameter, \(h\det K\ne0\), as certified below. The implicit function theorem therefore eliminates \(H_{\rm m},H_{\rm d},H_{\rm t}\), with

$$
B=\frac{S}{2h}m+O(x^2),\qquad
\begin{pmatrix}E\\Z\end{pmatrix}
=K^{-1}\begin{pmatrix}S/2\\-J\end{pmatrix}n+O(x^2).
\tag{12}
$$

This is elimination of three actual Bethe equations, without using an inverse of a singular packet block.

## Odd equation

For compact formulas put

$$
\alpha=\frac{4D''(1)+D''(-1)}3
+\frac{D''(c)+D''(-c)}6,
\qquad
\gamma=D''(-1).
\tag{13}
$$

The complete odd equations, before (12), have the first jets

$$
\begin{aligned}
L_0&=-S(B+E)+JZ+\alpha x_0+\gamma x_1+O_2,\\
L_1&=-S(B-E)-JZ+\gamma x_0+\alpha x_1+O_2.
\end{aligned}
\tag{14}
$$

For example, the interaction of the two members of pair zero contributes
\(2ad_0+\tfrac43D''(1)d_0^3\) to \(g_0\). Its interaction with pair one contributes \(2bd_0+D''(-1)(d_0^3/3+d_0d_1^2)\). The third pair supplies the remaining terms in (14). The linear coefficient \(2a+2b+h\) vanishes by (7); this is the actual origin of the cubic degeneracy.

After eliminating the even equations, the mean linear coefficient vanishes:

$$
\alpha+\gamma-\frac{S^2}{2h}=0.
\tag{15}
$$

The remaining coefficient is

$$
\boxed{
\nu=\alpha-\gamma+
\begin{pmatrix}-S&J\end{pmatrix}
K^{-1}\begin{pmatrix}S/2\\-J\end{pmatrix}.}
\tag{16}
$$

Thus

$$
L_0=\frac{\nu}{2}(x_0-x_1)+O(x^2),\qquad
L_1=-\frac{\nu}{2}(x_0-x_1)+O(x^2).
\tag{17}
$$

The factorization in (17) is exact beyond the displayed jet. To see this, set \(x_0=x_1=x\). The actual inherited packet branch has \(E=Z=0\), \(d_0=d_1=d\), and \(B=B(d^2)\). The last dependence is even because exchanging the two packet centers sends \(d\) to \(-d\). Its existence follows from the effective rank-three branch and its nonzero even normal derivative \(h\). Uniqueness of the even solution identifies this branch with (12). For \(d\ne0\), the equations \(g_r=0\) imply \(L_r=0\), hence they do so for every small \(x\) by holomorphic continuation.

Therefore the two eliminated \(L_r\) are divisible by \(x_0-x_1\). Since the actual \(\nu\ne0\),

$$
\boxed{
L_0=(x_0-x_1)U_0(x),\qquad
L_1=(x_0-x_1)U_1(x),\qquad
U_0(0)=\nu/2,\quad U_1(0)=-\nu/2,
}
\tag{18}
$$

where \(U_0,U_1\) are units. Multiplying target equations by their inverses proves (1).

The coefficient also connects to the packet determinant. On the branch \(d_0=d_1=d\),

$$
\det M_1=2\nu\det K\,d^2+O(d^4),\qquad
\lambda+1=hd+O(d^2).
$$

Thus the exact factor \(\det M_1=c_1(\lambda+1)^2/\lambda\) of [the determinant calculation](finite-beta-packet-determinant-factorization.md) has

$$
c_1=-\frac{2\nu\det K}{h^2}
\simeq-2756.12722703719+369.598160533737\,i.
\tag{19}
$$

The local proof of (1) uses (16), not an assumption that this determinant factor is nonzero.

## Full source

Let

$$
\mathcal I_1=(p;p)_\infty^2\Gamma(t;p,p)\Gamma(v;p,p)^2.
$$

The vector zero of the complete pair factor is

$$
W(e^{2d})=-4\mathcal I_1^2d^2[1+O(d^2)].
$$

The other thirteen pairs are nonsingular at (5). Counting all fifteen pairs gives

$$
\boxed{
\mathcal W_6=d_0^2d_1^2\,\mathcal U(B,E,Z,x_0,x_1),\qquad
\mathcal U(0)=
16\mathcal I_1^4W(-1)^5[W(c)W(-c)]^4\ne0.
}
\tag{20}
$$

The gamma expression fixes the complex phase. No flavor factor has been suppressed. The even elimination divides this source by a holomorphic determinant unit and retains its square factors. Fixed coordinate determinants and the units changing \(1-A_i\) to \(\log A_i\) must also accompany the source when computing its trace; they do not affect (1), (18), or source divisibility.

The first normal source jet is not specified by (20) alone. It is obtained by differentiating the complete \(\mathcal U\), the even-elimination determinant, and the units \(U_r\) in (18), within the quotient Koszul class.

## Certified coefficient

The [standalone calculation](finite_beta_packet_collision.py) uses 384-bit Arb arithmetic with 340 terms in every theta and gamma product. Its [recorded certificate](finite_beta_packet_collision.json) includes all tail bounds and gives

| Quantity | Certified lower bound for its modulus |
| --- | ---: |
| \(h\) | \(10.87\) |
| \(\det K\) | \(238.86\) |
| \(\nu\) | \(688.12\) |
| \(\mathcal U(0)\) | \(0.0001568\) |

The seed for (5) comes from the tangent-line model of the effective degree-three map. For effective modulus \(\tau_*=-1/5+i/\sqrt{15}\) and zero \(\alpha_*=1/5+i\delta/(2\pi)\), write \(x_a=\wp(\alpha_*)\), \(y_a^2=4x_a^3-g_2x_a-g_3\). The finite inverse pair over \(-1\) has

$$
x_*=
x_a-\frac{y_a^2}{6x_a^2-g_2/2}.
$$

An inverse-\(\wp\) value only supplies a seed. The proof that the selected collision exists uses the full theta function

$$
f(w)=R(e^w)R(-e^w)+1.
$$

For the printed center \(w_0\), the disk radius is \(r=10^{-45}\). The certificate gives \(|f(w_0)|<3.88\times10^{-99}\), while

$$
r|f'(w_0)|>1.087\times10^{-44},
\qquad
|f(w_0)|+\frac12r^2\sup_{|w-w_0|\le r}|f''(w)|
<2.758\times10^{-89}.
$$

Rouché's theorem therefore gives exactly one root in this disk. All entries in (6), (11), (16), and (20) are then evaluated on a rectangular enclosure containing the disk, rather than merely at the seed.

For reproducibility, if \(\rho=|p|\), \(n=340\), and \(z\) is any product argument, set

$$
q=\max(\rho^n|z|,\rho^{n+1}/|z|),\qquad
T_z=\frac{\rho^n(|z|+\rho/|z|)}{1-\rho}.
$$

The tails of the first three logarithmic theta derivatives are bounded by
\(T_z/(1-q)\), \(T_z/(1-q)^2\), and \(T_z(1+q)/(1-q)^3\), respectively. The theta product has relative error at most \(\exp(T_z/(1-q))-1\). The paired gamma logarithm uses

$$
\frac{(|z|+\rho^2/|z|)\rho^n[(n+1)-n\rho]}
{(1-\rho)^2(1-\max(\rho^n|z|,\rho^{n+2}/|z|))}.
$$

These are geometric-series bounds on the defining products. The result is a certificate for this actual rank and collision, not a floating-point nonvanishing observation.

## Proper group

Let \(\mathcal O=\mathbb C\{d_0,d_1\}\), \(\mathfrak m=(d_0,d_1)\), and \(r=d_0^2-d_1^2\). The reduced local zero set has the two branches \(d_0=d_1\) and \(d_0=-d_1\), which are exchanged by a Weyl pair swap. The original quotient ring fits into

$$
0\longrightarrow (r)/(r\mathfrak m)\simeq\mathbb C
\longrightarrow \mathcal O/(r\mathfrak m)
\longrightarrow\mathcal O/(r)\longrightarrow0.
\tag{21}
$$

For the remaining two-equation Koszul complex, its homology is

$$
H^0=\mathcal O/(r\mathfrak m),\qquad
H^{-1}\simeq\mathcal O/(r),\qquad H^{-2}=0.
\tag{22}
$$

The source zero alone does not justify dropping the embedded term in (21). A blowup or source-class transformation must retain its effect.

The exact transformation in [the source-weighted quotient](finite-beta-packet-collision-quotient.md) does retain it: dividing \(g_r=d_rL_r\) is accompanied by the Koszul comparison map, and the two square substitutions have finite degree four with the matching differential Jacobian. It sends the **complete** local Weyl orbit, with source (20), to the quotient equations (18). Three even equations and one quotient equation are regular there; the final equation is their holomorphic redundancy. The quotient has a single smooth curve, and both its remaining Koszul homology sheaves are supported on that curve without a punctual torsion summand.

This is the precise local answer: the labeled branches really intersect, the original ideal really has an embedded collision, and the full source-weighted proper group admits a smooth quotient description. No additional isolated collision group has to be appended to that quotient. A numerical value cannot be assigned to this open curve chart without a relative boundary or a complete proper group, and a global period calculation still requires the transported normal jet and physical descent.
