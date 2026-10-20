# Two-axis return current

Date: 2026-10-20. This note treats the smallest interacting pair of opposite scalar axes, each consisting of one original root and one attached auxiliary slot. Its exact four-colour rational packet has only the two pure-colour return poles. Their sum is one colour divided difference, including the original source. At fixed real Fourier parameter, differentiating this complete return current transfers its double pole to a source derivative and all four affine boundary faces. The resulting bound is logarithmic in the regulator. This is a local current calculation; it does not establish the complete dense-sector norm or the Fourier reconstruction of the real affine trace. The deduction awaits independent review.

The source-preserving contour completion is developed in [double-scalar-damped-endpoint-completion.md](double-scalar-damped-endpoint-completion.md). The distinction between a fixed-Fourier current and its real-trace reconstruction remains essential here.

## Exact four-slot packet

Write

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)}.
\tag{1}
$$

For \(s\in\{t,u\}\), let

$$
R_s=\operatorname*{Res}_{z=s} Q(z)\frac{dz}{z}.
\tag{2}
$$

Direct cancellation gives

$$
\begin{aligned}
R_t&=-\frac{(t-1)(u-1)(t^2u-1)}
{(t+1)(t-u)(tu-1)},\\
R_u&=\frac{(t-1)(u-1)(tu^2-1)}
{(u+1)(t-u)(tu-1)}.
\end{aligned}
\tag{3}
$$

Inversion of \(z\) changes the sign of the logarithmic residue, so the inverse-axis edge has residue \(-R_s\). Consider the two slot sets

$$
\{v,sv\},\qquad \{w,q^{-1}w\},
\qquad s,q\in\{t,u\},
\tag{4}
$$

The marked original roots are \(v,w\); the slots \(sv,q^{-1}w\) are auxiliary. Only the original roots enter the original affine trace. Put \(z=v/w\). Their four cross interactions are exactly

$$
K_{sq}(z)=Q(z)Q(sz)Q(qz)Q(sqz).
\tag{5}
$$

For an inherited symmetric holomorphic source \(F\), the ordered packet is

$$
W(z;t,u)=
\sum_{s,q\in\{t,u\}}
-R_sR_q K_{sq}(z)
F(v,sv,w,q^{-1}w;\mathcal X).
\tag{6}
$$

Here \(\mathcal X\) contains every remaining physical slot and original source field. No rank reduction is made. Any inherited Weyl factor or sector normalization multiplies (6) unchanged. Equation (6) is the complete four-colour sum within this specified ordered packet, not a claim that this packet alone is the complete physical \(D=2\) sector.

The rational products in (5) telescope to

$$
K_{tt}(z)=
\frac{(z-u)(z-tu)(tz-1)^2(t^2uz-1)(t^3uz-1)}
{(z-t)(tz-u)(t^2z-u)(t^3z-1)(uz-1)(tuz-1)}
\tag{7}
$$

and

$$
K_{tu}(z)=K_{ut}(z)=
\frac{(z-1)(z-tu)(tuz-1)(t^2u^2z-1)}
{(uz-t)(tz-u)(t^2z-1)(u^2z-1)}.
\tag{8}
$$

The expression for \(K_{uu}\) follows by interchanging \(t,u\). In particular, the mixed-colour terms do not have return poles \(t^2uz=1\) or \(tu^2z=1\). Their candidate final edges are killed by the adjacent mixed-colour wheel zero. The positive return chart of this packet contains only

$$
t^3z=1,\qquad u^3z=1.
\tag{9}
$$

Other divisors in (7)–(8), including those near the core diagonal, remain outside this local chart. The chart must be chosen with quantitative clearance from them.

## Return coefficient and source

At \(z=t^{-3}\), the final inverse edge in \(Q(t^2z)\) has logarithmic residue \(-R_t\). Consequently

$$
\operatorname*{Res}_{z=t^{-3}}
\left[-R_t^2 K_{tt}(z)\frac{dz}{z}\right]
=A_{4,t},
\qquad
A_{4,t}=R_t^3Q(t^2)^2Q(t^3).
\tag{10}
$$

The exact coefficient is

$$
A_{4,t}=
-\frac{(t-1)^3(u-1)^3(t^2u-1)(t^3u-1)(t^4u-1)}
{(t+1)(t-u)(t^2+1)(t^2-u)(t^3-u)(tu-1)^3}.
\tag{11}
$$

It has only one colour pole \(1/(t-u)\). The \(u\)-coefficient is its colour interchange. The original source on the return is, by symmetry,

$$
F_{4,s}(v;\mathcal X)=F(v,sv,s^2v,s^3v;\mathcal X).
\tag{12}
$$

Indeed, at \(w=s^3v\), the two sets in (4) become \(\{v,sv\}\) and \(\{s^3v,s^2v\}\). The four physical slots, remaining fields and collective filter are retained. Their original-root marks remain on \(v\) and \(s^3v\).

For \(T=tu\), define

$$
\Xi(s;t,u)=
-\frac{(t-1)^3(u-1)^3s^2
(Ts-1)(Ts^2-1)(Ts^3-1)}
{(T-1)^3(s+1)(s^2+1)(s^3-T)(s^4-T)}.
\tag{13}
$$

This is a common holomorphic node extension near the physical cubic phase, provided the nonreturn divisors in its denominator have their fixed-scale clearance. Direct substitution in (11) gives

$$
A_{4,t}=\frac{\Xi(t;t,u)}{t-u},
\qquad
A_{4,u}=\frac{\Xi(u;t,u)}{u-t}.
\tag{14}
$$

Hence the exact polar projection of (6) on the return chart is

$$
\boxed{
W_{\mathrm{pole}}=
[t,u]_s
\left\{
\frac{\Xi(s;t,u)F_{4,s}(v;\mathcal X)}
{s^3z-1}
\right\},
}
\qquad
[t,u]g=\frac{g(t)-g(u)}{t-u}.
\tag{15}
$$

This projection acts on the meromorphic amplitude with the raw Fourier phase kept outside. Moving the source to (12) is part of the exact polar coefficient; it does not authorize replacing the original real affine trace by the trace of a new complex configuration.

## Regular part on the return chart

The full four-colour source dependence also has a useful exact divided-difference representation. Set

$$
C(t,u)=\frac{(t-1)(u-1)}{tu-1},
\qquad
f(s;t,u)=\frac{tu\,s-1}{s+1},
\tag{16}
$$

and let \(K(s,q;z)\) denote the right side of (5), with its four \(Q\) factors and free node parameters \(s,q\). Then

$$
W=-C(t,u)^2[t,u]_s[t,u]_q
\left\{
f(s;t,u)f(q;t,u)K(s,q;z)
F(v,sv,w,q^{-1}w;\mathcal X)
\right\}.
\tag{17}
$$

This formula preserves all four distinct source evaluations. It is not an estimate obtained by taking absolute values of the separate colour coefficients.

Choose a small complex return disc containing \(z=t^{-3},u^{-3}\), whose boundary and a surrounding source tube have clearance \(c\beta\) from every other divisor. Equations (7)–(15) imply that

$$
W_{\mathrm{reg}}=W-W_{\mathrm{pole}}
\tag{18}
$$

has no return divisor. Away from the return points, (17) makes the colour singularity removable by ordinary holomorphic divided differences. The remaining possible failure of removability is the intersection of colour confluence and the return divisor, a complex subset of codimension two. Holomorphic extension across that subset yields a jointly regular remainder on the disc.

A quantitative version follows by bounding on the disc boundary. There, all four \(Q\) factors and their two colour derivatives have only fixed-order denominators with \(c\beta\) clearance. Normalized Cauchy estimates for the inherited source, followed by the maximum principle in \(z\), give

$$
\|W_{\mathrm{reg}}\|
\le C\beta^{-C_0}\|F\|_{\rho},
\qquad \rho=c_0\beta,
\tag{19}
$$

with at most two normalized source derivatives. The constants depend on the stated local clearance and the fixed four-slot geometry; they do not contain a negative power of the exterior regulator. The same conclusion applies after including other holomorphic kernel factors in \(F\), with their actual norm included.

Equation (19) is an amplitude estimate. The original-root trace is \(x+y\) in every colour term, so the actual Fourier factor is \(e^{-i\ell(x+y)}\). The auxiliary offsets do not enter this trace. In particular, colour differentiation of this packet introduces no scalar Fourier offset, including in its regular part.

## Complete affine face identity

Use real root coordinates \(v=e^{2\pi ix}\), \(w=e^{2\pi iy}\) and a fixed branch

$$
\Delta_s=\frac{\log s}{2\pi i},
\qquad
r_s=1-3\Delta_s.
\tag{20}
$$

For exterior detuning \(|s|>1\), \(\operatorname{Im}r_s>0\). The exact periodic simple kernel is

$$
\mathcal K_{r_s}(x-y)
=\frac{1}{e^{2\pi i(x-y-r_s)}-1}
=\frac{1}{s^3z-1}.
\tag{21}
$$

Take a real rectangular cell

$$
\mathcal R=[A_x,B_x]\times[A_y,B_y]
\tag{22}
$$

inside the return chart. Additional roots and their real Fourier phases may be held fixed. Put

$$
H_s(x,y)=\Xi(s;t,u)F_{4,s}(e^{2\pi ix};\mathcal X),
\qquad
J(s)=\int_{\mathcal R}
e^{-i\lambda(x+y)}H_s(x,y)\mathcal K_{r_s}(x-y)\,dx\,dy.
\tag{23}
$$

Here \(\lambda=\ell\) for the original two-root trace. The auxiliary slots in (4) contribute to the source but not to this Fourier phase. A more general inherited holomorphic amplitude \(H_s(x,y)\) satisfies the same identity.

The vector field

$$
V=\frac12(\partial_x-\partial_y)
\tag{24}
$$

satisfies

$$
V(x-y)=1,\qquad
V(x+y)=0,\qquad
\partial_r\mathcal K_r=-V\mathcal K_r.
\tag{25}
$$

Differentiation at fixed positive regulator, followed by integration by parts, gives the exact current identity

$$
\boxed{
\begin{aligned}
J'(s)={}&
\int_{\mathcal R}e^{-i\lambda(x+y)}
\left(\partial_sH_s+r_s'VH_s\right)
\mathcal K_{r_s}(x-y)\,dx\,dy\\
&-r_s'\int_{\partial\mathcal R}
e^{-i\lambda(x+y)}H_s
\mathcal K_{r_s}(x-y)(V\cdot n)\,d\sigma,
\qquad
r_s'=-\frac{3}{2\pi is}.
\end{aligned}
}
\tag{26}
$$

Every face appears, with its orientation:

$$
\begin{aligned}
\int_{\partial\mathcal R}e^{-i\lambda(x+y)}H_s
\mathcal K_{r_s}(x-y)(V\cdot n)\,d\sigma
={}&\frac12\int_{A_y}^{B_y}
e^{-i\lambda(B_x+y)}H_s(B_x,y)
\mathcal K_{r_s}(B_x-y)\,dy\\
&-\frac12\int_{A_y}^{B_y}
e^{-i\lambda(A_x+y)}H_s(A_x,y)
\mathcal K_{r_s}(A_x-y)\,dy\\
&-\frac12\int_{A_x}^{B_x}
e^{-i\lambda(x+B_y)}H_s(x,B_y)
\mathcal K_{r_s}(x-B_y)\,dx\\
&+\frac12\int_{A_x}^{B_x}
e^{-i\lambda(x+A_y)}H_s(x,A_y)
\mathcal K_{r_s}(x-A_y)\,dx.
\end{aligned}
\tag{27}
$$

Thus the colour derivative of a simple wall does produce a double pole pointwise, but its integrated current equals a simple-kernel bulk term and four simple-kernel face terms. There is no Fourier power in (26), because \(V\) annihilates the original raw trace \(x+y\).

If \(\mathcal R\) is one cell in a subdivision, its internal faces cancel only after the adjacent cells, with the same source and prescription, are included. Formula (27) cannot be truncated to the two faces closest to the return corner.

## Exterior colour interpolation

An affine segment joining two points outside the unit circle can pass inside it. Colour interpolation must preserve the physical side of the divisor. Use instead

$$
s_\theta=
\exp\!\left((1-\theta)\log u+\theta\log t\right),
\qquad 0\le\theta\le1,
\tag{28}
$$

within the chosen logarithm chart. Then \(|s_\theta|>1\) when \(|t|,|u|>1\), and

$$
\boxed{
[t,u]J=
\int_0^1
\frac{s_\theta(\log t-\log u)}{t-u}
J'(s_\theta)\,d\theta.
}
\tag{29}
$$

The scalar interpolation weight is bounded near the physical phase and tends to one at confluence. Equation (29), with the whole right side of (26), is the colour-confluent relative current. It does not change the exterior boundary prescription.

Let

$$
E_{\min}=\min_{\theta\in[0,1]}\operatorname{Im}r_{s_\theta}>0.
\tag{30}
$$

On a return chart shorter than one period, the simple kernel obeys

$$
|\mathcal K_{r_{s_\theta}}(d)|
\le
\frac{C}{|d-\operatorname{Re}r_{s_\theta}|+E_{\min}}.
\tag{31}
$$

If both side lengths of \(\mathcal R\) are at most \(L\), integration in one difference coordinate bounds its bulk \(L^1\) norm by

$$
\int_{\mathcal R}|\mathcal K_{r_{s_\theta}}(x-y)|\,dx\,dy
\le CL\log\!\left(2+\frac{L}{E_{\min}}\right),
\tag{32}
$$

and each of the four face \(L^1\) norms is bounded by

$$
C\log\!\left(2+\frac{L}{E_{\min}}\right).
\tag{33}
$$

These bounds allow the return to meet either endpoint or the cell interior. The resonant corner itself admits a sharper bulk bound, but that improvement is not needed to control (26).

For

$$
H_0=\sup_\theta\|H_{s_\theta}\|_\infty,
\qquad
H_1=\sup_\theta
\|\partial_sH_{s_\theta}+r_{s_\theta}'VH_{s_\theta}\|_\infty,
\tag{34}
$$

equations (26)–(33) give, uniformly in real \(\lambda\),

$$
\boxed{
|[t,u]J|
\le C(LH_1+H_0)
\log\!\left(2+\frac{L}{E_{\min}}\right).
}
\tag{35}
$$

The unchanged source has a holomorphic tube of width \(\rho=c_0\beta\) by hypothesis. Its first normalized derivative, the fixed coefficient \(\Xi\), and the nonreturn clearances therefore yield the local estimate

$$
|[t,u]J|
\le C\beta^{-C_1}\|F\|_\rho
\log\!\left(2+\frac{L}{E_{\min}}\right).
\tag{36}
$$

The inverse regulator has disappeared from this fixed-Fourier current estimate. If the exterior detuning is of order \(N^{-2}\), the remaining logarithm is \(O(\log N)\), so its contribution to the logarithm of a norm is \(O(\log\log N)\). A product of \(O(D)\) such independently justified factors would cost \(O(D\log\log N)\); equation (36) alone does not establish that product structure for the actual dense current.

## Real trace and remaining scope

All differentiations and boundary transfers above occur at fixed real Fourier parameter. They retain the original real affine trace and use complex captured source values only inside that Fourier representation. Directly imposing the trace on this isolated two-root current first lowers its real dimension and can change the regulator power. In the elementary corner model, a wall derivative then has a one-dimensional integral proportional to \(\int_0^L(2P+iE)^{-2}\,dP\), which can be of order \(E^{-1}\).

Accordingly, (35) is not by itself an absolute Fourier-integrable estimate. The analytic core tail, or another justified physical cancellation, must dominate the remaining Fourier integral. That requirement belongs to the full packet, with the inherited source and every endpoint face.

The proved local mechanism is the exact reduction of the four-slot return to one colour divided difference, followed by the complete trace-preserving bulk-to-face identity. It replaces a pointwise double-pole estimate by a logarithmic relative-current estimate without discarding an affine face or changing the physical source. General overlapping return strata, their endpoint incidence, the complete sector normalization and the final real-trace bound remain outside this calculation.
