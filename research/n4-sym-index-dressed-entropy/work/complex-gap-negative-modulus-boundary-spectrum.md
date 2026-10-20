# Higher-target spectrum on the negative modulus boundary

Date: 2026-10-20. The finite negative-real modulus boundary is not free of higher-target characters. On the upper lip \(m=-\mu+i0\), \(\mu>0\), there is an infinite sequence of real accessory parameters attaining the character \((3,1,3)\). Its modulus values decrease to zero. A positive Dirichlet Sturm problem describes the sequence exactly and gives one transverse target point for each spectral index. The lower lip carries the conjugate sequence with character \((3,1,2)\).

These are boundary points of the necessary Fuchsian matching problem. They are not regular straight-gap solutions in the interior \(\operatorname{Re}a>0\), and no moment normalization or physical contour is asserted. The result does show why an argument that assumes all finite slit-boundary targets are absent would fail.

The canonical determinant normalization and product are inputs from [the spectral product construction](complex-gap-real-spectral-product.md). The marked higher conditions and the determinant identity are recorded in [the sheet braid](complex-gap-sheet-braid.md) and [the real marking calculation](complex-gap-real-marking.md). The new coordinate, spectral crossing, and finite-lip continuation arguments below await independent review. The separate [collision energy argument](complex-gap-collision-energy-pinning.md) uses the same fixed-interval coordinate to control nearby nonreal modulus values; its exclusion result is not reproved here.

## Boundary target

Set

$$
\kappa=\frac1{4\pi^2},\qquad
\gamma=\frac{\operatorname{arsinh}(1/2)}{\pi}.
\tag{1}
$$

There are unique numbers \(\mu_n>0\), one for each \(n\ge1\), such that

$$
\mu_1>\mu_2>\cdots\longrightarrow0,
\qquad
h_n=-r(\mu_n)\longrightarrow-\gamma^2,
\tag{2}
$$

and the upper-lip canonical determinants obey

$$
\Delta_{-\mu_n}(h_n)^2=C_{-\mu_n+i0}(h_n)^2,
\qquad
h_n C_{-\mu_n+i0}(h_n)^2=-\kappa.
\tag{3}
$$

Their complete marked character is

$$
(x,y,z)=(3,1,3).
\tag{4}
$$

Every real-\(h\) higher-target point on the upper negative lip occurs in this sequence. Each is a transverse zero of the two analytic target equations in the local lip germ. The lower-lip sequence has the same \((\mu_n,h_n)\), with the reflected character \((3,1,2)\).

The real function \(r(\mu)\) and the spectral numbers defining \(\mu_n\) are constructed below. They satisfy

$$
\gamma^2<r(\mu)<\kappa,\qquad
0<r'(\mu)<\frac{r(\mu)}{1+\mu},
\qquad \mu>0.
\tag{5}
$$

## Exact fixed-interval coordinate

Use the \(h\)-gauge connection

$$
\frac{d\phi}{du}
=
\begin{pmatrix}
0&F_1(u;q)\\ hF_2(u;q)&0
\end{pmatrix}\phi,
$$
$$
F_1=\frac1{u-1}-\frac1{u+q},
\qquad
F_2=\frac1{u-q}-\frac1{u+1}.
\tag{6}
$$

Write \(k=(1-q)/(1+q)\), so \(m=k^2\), and introduce the Möbius coordinate

$$
t=k\frac{1-u}{1+u}.
\tag{7}
$$

The labeled poles become

$$
\begin{array}{c|rrrr}
\text{label}&C&D&B&A\\
u&q&1&-q&-1\\
t&m&0&1&\infty.
\end{array}
\tag{8}
$$

The logarithmic one-forms transform exactly:

$$
F_1\,du=
\left(\frac1t-\frac1{t-1}\right)dt,
\qquad
F_2\,du=\frac{dt}{t-m}.
\tag{9}
$$

Consequently

$$
\boxed{
\phi_1'=\frac{\phi_2}{t(1-t)},
\qquad
\phi_2'=\frac{h\phi_1}{t-m}.}
\tag{10}
$$

There is no gauge transformation or rescaling of \(h\) in (9)–(10).

For the upper negative lip, set \(m=-\mu+i0\), \(k=i\sqrt\mu\). Then

$$
q=\frac{1-i\sqrt\mu}{1+i\sqrt\mu}
\tag{11}
$$

lies on the lower unit semicircle. The inverse of the real interval \(0<t<1\) under (7) is the upper unit-circle arc from \(D:1\) to \(B:-q\). The cusp \(C:q\) is below this arc, and \(A:-1\) lies beyond its \(B\)-endpoint.

This is exactly the canonical \(B\)–\(D\) path used in

$$
S=D_{\rm s}=\det[f_{-q},f_1].
\tag{12}
$$

One can fix the marking before taking the boundary limit. For real \(0<m<1\), (7) is a real Möbius map with negative determinant, so the prescribed upper \(u\)-detour around \(C:q\) maps to a lower \(t\)-detour around \(C:m\). Move \(m\) into the upper half-plane. Its moving cusp then lies above the fixed interval \([0,1]\), and that lower-detour path deforms to the interval without crossing a cusp. Thus (12) is represented by the fixed interval throughout \(\operatorname{Im}m>0\), not only at its negative-real boundary. The reflected interval represents the second higher condition on the lower side, as recorded in [the collision coordinate and matching argument](complex-gap-collision-energy-pinning.md).

## Positive Dirichlet problem

Let \(m=-\mu\), \(\mu>0\), and \(h=-r\). Eliminating \(\phi_1\) from (10), with \(v=\phi_2\), gives

$$
\boxed{
-\bigl((t+\mu)v'\bigr)'
=r\,\frac{v}{t(1-t)},
\qquad 0<t<1.}
\tag{13}
$$

The analytic lines at \(D:0\) and \(B:1\) are both \(\mathbb C e_1\). Hence their match is exactly

$$
v(0)=v(1)=0.
\tag{14}
$$

The Dirichlet solution has the analytic Frobenius branch at each endpoint. Conversely, reconstructing \(\phi_1=(t+\mu)v'/h\) shows that every nonzero solution of (13)–(14), with \(h\ne0\), matches the two analytic lines. Therefore

$$
\boxed{
D_{\rm s}(-\mu+i0,-r)=0
\quad\Longleftrightarrow\quad
r=\lambda_n(\mu)\text{ for some }n\ge1.}
\tag{15}
$$

Here \(0<\lambda_1(\mu)<\lambda_2(\mu)<\cdots\) is the spectrum of the positive form

$$
\mathfrak a_\mu[v]
=\int_0^1(t+\mu)|v'|^2\,dt
\tag{16}
$$

on \(H_0^1(0,1)\), in the weighted space

$$
L^2\!\left((0,1),\frac{dt}{t(1-t)}\right).
\tag{17}
$$

For fixed \(\mu>0\), the form norm is equivalent to the usual Dirichlet \(H^1\) norm. Its embedding into (17) is compact: near zero, for example,

$$
\int_0^\varepsilon\frac{|v(t)|^2}{t}\,dt
\le \varepsilon\int_0^\varepsilon|v'(t)|^2\,dt,
\tag{18}
$$

and the analogous bound holds near one; the interior follows from the ordinary compact interval embedding. The separated endpoint conditions and the Wronskian identity give simplicity. Differentiating a normalized eigenfunction gives

$$
\lambda_n'(\mu)
=
\frac{\int_0^1|v_n'|^2\,dt}
{\int_0^1|v_n|^2/[t(1-t)]\,dt}
>
\frac{\lambda_n(\mu)}{1+\mu}.
\tag{19}
$$

The last inequality is strict because \(t+\mu<1+\mu\) throughout the open interval.

### Endpoint behavior of the Dirichlet spectrum

For every fixed \(n\),

$$
\lim_{\mu\downarrow0}\lambda_n(\mu)=0,
\qquad
\lim_{\mu\to\infty}\lambda_n(\mu)=\infty.
\tag{20}
$$

The small-\(\mu\) assertion has a direct min–max proof. Put \(t=e^{-s}\), \(T=\log(1/\mu)>1\), and take the first \(n\) sine functions on \(1<s<T\), extended by zero. For \(v(t)=f(-\log t)\),

$$
\mathfrak a_\mu[v]
=\int_1^T(1+\mu e^s)|f'|^2\,ds
\le2\int_1^T|f'|^2\,ds,
$$
$$
\|v\|_{(17)}^2
=\int_1^T\frac{|f|^2}{1-e^{-s}}\,ds
\ge\int_1^T|f|^2\,ds.
\tag{21}
$$

Hence

$$
0<\lambda_n(\mu)
\le
\frac{2\pi^2n^2}{(\log(1/\mu)-1)^2}
\longrightarrow0.
\tag{22}
$$

For the other limit, the elementary ground-state identity with \(u(t)=t(1-t)\) gives

$$
\int_0^1|v'|^2\,dt
-2\int_0^1\frac{|v|^2}{t(1-t)}\,dt
=
\int_0^1t^2(1-t)^2
\left|\left(\frac{v}{t(1-t)}\right)'\right|^2dt
\ge0.
\tag{23}
$$

Initially (23) follows by integration by parts for compactly supported smooth \(v\); its inequality extends to the form domain. Thus

$$
\lambda_n(\mu)\ge2\mu,
\tag{24}
$$

which proves the large-\(\mu\) limit.

## The trace-three branch

Let

$$
\alpha_j(\mu)=\Lambda_j(-\mu)
\tag{25}
$$

be the positive spectrum of the original right-interval problem. Its exact normalized determinant is

$$
\Delta_{-\mu}(-r)
=\prod_{j\ge1}
\left(1+\frac r{\alpha_j(\mu)}\right)>1,
\qquad r>0.
\tag{26}
$$

Since \(D_{\rm r}=-\Delta\), the condition \(x=3\) at negative real \(h=-r\) is

$$
\boxed{
r\,\Delta_{-\mu}(-r)^2=\kappa.}
\tag{27}
$$

For each \(\mu\ge0\), its left side is continuous and strictly increasing from zero to infinity. Thus (27) defines a unique \(r(\mu)>0\), with \(r(\mu)<\kappa\). It is real analytic, and the implicit-function theorem also gives a holomorphic germ wherever \(\mu\ge0\).

At \(\mu=0\), the right spectrum is \(\alpha_j(0)=j^2\), so

$$
\Delta_0(-r)=\frac{\sinh(\pi\sqrt r)}{\pi\sqrt r}.
\tag{28}
$$

Equation (27) therefore gives

$$
r(0)=\gamma^2.
\tag{29}
$$

The variation of this branch is much slower than that of the Dirichlet spectrum. To see this directly, write

$$
D_\mu(x)=\sqrt{1+4\mu x(1-x)}.
\tag{30}
$$

The original right form has coefficients \(p=(1-x)D_\mu\), \(w=1/(xD_\mu)\). Their logarithmic derivatives are opposite and obey

$$
0<
\delta_\mu(x):=\frac{\partial_\mu D_\mu(x)}{D_\mu(x)}
=\frac{2x(1-x)}{1+4\mu x(1-x)}
\le\frac1{2(1+\mu)}.
\tag{31}
$$

Rayleigh differentiation expresses \(\alpha_j'/\alpha_j\) as the sum of the averages of \(\delta_\mu\) with respect to the positive numerator and denominator energy densities. Therefore

$$
0<\frac{\alpha_j'(\mu)}{\alpha_j(\mu)}
<\frac1{1+\mu}.
\tag{32}
$$

Let

$$
T(\mu)=\sum_{j\ge1}
\frac{r(\mu)}{\alpha_j(\mu)+r(\mu)}.
\tag{33}
$$

The sum converges, since \(\alpha_j(\mu)\ge j^2\). Differentiating the logarithm of (27) gives

$$
\frac{r'(\mu)}{r(\mu)}
=
\frac{
2\sum_{j\ge1}
\dfrac{r(\mu)}{\alpha_j(\mu)+r(\mu)}
\dfrac{\alpha_j'(\mu)}{\alpha_j(\mu)}
}{
1+2T(\mu)
}
<
\frac1{1+\mu}.
\tag{34}
$$

The same bounds justify differentiation of the product locally uniformly. Positivity gives \(r'(\mu)>0\). This proves (5); it also gives

$$
0<r'(0)<r(0)=\gamma^2<\kappa.
\tag{35}
$$

For a derivative-free comparison, if \(\mu_2>\mu_1\) and \(c=(1+\mu_2)/(1+\mu_1)\), then the pointwise coefficient bounds and min–max give

$$
\lambda_n(\mu_2)\ge c\lambda_n(\mu_1),
\qquad
\alpha_j(\mu_2)\le c\alpha_j(\mu_1).
\tag{36}
$$

Inserting the second inequality into the exact product at \(r=c\,r(\mu_1)\) gives \(r(\mu_2)<c\,r(\mu_1)\). This supplies the same strict ratio comparison used below.

## Unique crossing and marked character

For each \(n\), equations (19) and (34) imply

$$
\frac{d}{d\mu}
\log\frac{\lambda_n(\mu)}{r(\mu)}>0.
\tag{37}
$$

The ratio tends to zero as \(\mu\downarrow0\), by (20) and (29), and tends to infinity as \(\mu\to\infty\), by (24) and \(r<\kappa\). Thus there is exactly one crossing

$$
\lambda_n(\mu_n)=r(\mu_n).
\tag{38}
$$

Since \(\lambda_{n+1}(\mu)>\lambda_n(\mu)\), the crossing values obey \(\mu_{n+1}<\mu_n\). At every fixed \(\mu>0\), the Dirichlet eigenvalues tend to infinity; therefore \(\mu_n\to0\). Equations (5) and (29) then give the accessory-parameter limit (2). The elementary bound (24) also gives

$$
0<\mu_n<\frac{\kappa}{2}.
\tag{39}
$$

At \((m,h)=(-\mu_n+i0,-r(\mu_n))\), equations (15) and (27) say \(S=0\) and \(x=3\). Write \(R=D_{\rm r}\), \(C_0=D_{\rm c}\). The exact determinant relation is

$$
\boxed{
h(C_0^2-R^2)=S(S+2\pi i hC_0R).}
\tag{40}
$$

Since \(h\ne0\), the condition \(S=0\) implies \(C_0^2=R^2\). Equation (27) then gives \(hC_0^2=-\kappa\), which is \(y=1\). The unsquared canonical condition \(S=0\) selects precisely \((3,1,3)\), by the sheet-braid matching theorem. This proves (3)–(4).

The crossings are transverse. A simple Dirichlet eigenvalue makes the local characteristic function a nonzero factor times \(r-\lambda_n(\mu)\). Along the analytic branch \(r=r(\mu)\), its derivative at \(\mu_n\) is nonzero because \(\lambda_n'(\mu_n)>r'(\mu_n)\). In (40), the second factor equals \(2\pi i hC_0R\ne0\) when \(S=0\). The trace-three equation (27) also has nonzero derivative in \(r\). Hence the Jacobian of the two target equations in the local complex variables \((m,h)\) is nonzero at every point in (2).

### Real accessory parameter on the upper lip

There is also a direct characterization of every real-\(h\) target on this lip. Both \(R\) and \(S\) have real Taylor coefficients in \(h\): their paths are the real intervals \((-\mu,0)\) and \((0,1)\) in (10). The central path from \(B:1\) to \(C:-\mu\) passes above \(D:0\). Denote its determinant by \(C_0^+\), and use \(C_0^-\) for the lower passage.

The positive local monodromy at \(D\) is

$$
M_D=I+2\pi i f_Df_D^{\mathsf T}\Omega.
\tag{41}
$$

Changing the right-to-left upper passage to the lower passage gives \(f_B^-=M_D^{-1}f_B^+=f_B^++2\pi iS f_D\). Therefore

$$
C_0^-=C_0^+-2\pi iRS.
\tag{42}
$$

Conjugation exchanges these two passages, so the canonical upper determinant satisfies

$$
C_0(\bar h)=\overline{C_0(h)}
+2\pi iR(\bar h)S(\bar h).
\tag{43}
$$

In particular,

$$
\operatorname{Im}C_0(h)=\pi R(h)S(h),
\qquad h\in\mathbb R.
\tag{44}
$$

At a real-\(h\) higher target, \(x=3\) forces \(h<0\), because \(R\) is real and nonzero. The equality \(C_0^2=R^2>0\) makes \(C_0\) real. Equation (44) then forces \(S=0\). Equations (15), (27), and the uniqueness of (38) show that the target is one of the points already constructed. Thus the sequence exhausts the real-\(h\) targets on this upper lip.

Canonical conjugation sends the determinant-square equations on the upper lip to those on the lower lip at the same real \(h_n\). The marked reflection exchanges the first and second higher conditions, giving \((3,1,2)\) there; see [the fixed-interval matching convention](complex-gap-collision-energy-pinning.md). This does not classify possible nonreal-\(h\) target points elsewhere on a finite slit lip.

## Uniform large-parameter control at a finite lip

The existence above concerns bounded \(h\). Independently, the [uniform Bessel estimate](complex-gap-uniform-bessel-growth.md) extends locally across every finite slit lip \(m=r\pm i0\), with \(r<0\) or \(r>1\). It continues to prevent \(|h|\to\infty\) over a compact finite piece of that lip.

Here is the additional period check needed for that extension. Use the elliptic parameter convention \(\mathsf K(m)\). For \(a>1\),

$$
\mathsf K(a\pm i0)
=\frac1{\sqrt a}
\left[
\mathsf K(1/a)
\pm i\mathsf K(1-1/a)
\right].
\tag{45}
$$

For \(\mu>0\),

$$
\mathsf K(-\mu)
=\frac1{\sqrt{1+\mu}}
\mathsf K\!\left(\frac{\mu}{1+\mu}\right).
\tag{46}
$$

These are the reciprocal and imaginary-modulus connection formulas, translated from modulus to parameter notation; see [DLMF 19.7.2–19.7.3](https://dlmf.nist.gov/19.7). The sign in (45) also follows directly from the principal square root in the defining integral.

On the negative upper or lower lip, put \(\eta=\mu/(1+\mu)\). Then

$$
\frac{\mathsf K(1-m)}{\mathsf K(m)}
=
\frac{\mathsf K(1-\eta)}{\mathsf K(\eta)}
\mp i.
\tag{47}
$$

On \(m=a\pm i0>1\), put \(A=\mathsf K(1/a)>0\), \(B=\mathsf K(1-1/a)>0\). The same ratio is

$$
\frac{\mathsf K(1-m)}{\mathsf K(m)}
=\frac{B}{A\pm iB}.
\tag{48}
$$

In both cases the real part is strictly positive. All lengths remain finite and nonzero away from \(m=0,1,\infty\). This property persists in a full local analytic germ across either lip.

The Bessel proof uses the straight elliptic segment \(t=2\mathsf K(m)s\), \(0<s<1\), and the potential

$$
V_m(t)=
\frac{1+2\operatorname{cn}(t\mid m)}
{4\operatorname{sn}(t\mid m)^2}
-\frac m4.
\tag{49}
$$

An additional zero of \(\operatorname{sn}\) on that segment would require

$$
s=j+k\,i\,\frac{\mathsf K(1-m)}{\mathsf K(m)},
\qquad j,k\in\mathbb Z.
\tag{50}
$$

The positive real part just proved forces \(k=0\), and then \(s=j\), impossible in the open interval. The apparent singularities of (49) at poles of \(\operatorname{sn}\) are removable, exactly as in the Bessel proof. Hence the bounded endpoint remainder extends holomorphically and remains uniformly bounded on a sufficiently small closed neighborhood of a finite lip point.

The same endpoint normalizations and Volterra bounds therefore give the locally continued estimate

$$
\Delta_m(g^2)
=\frac{\sin(2\mathsf K(m)g)}{\pi g}
+O\!\left(
\frac{e^{|\operatorname{Im}(2\mathsf K(m)g)|}}{|g|^2}
\right),
\tag{51}
$$

uniformly in that local lip germ. Applying the complementary estimate and the same period transversality gives constants \(c,R>0\) such that

$$
\max\{|\Delta_m(g^2)|,|C_m(g^2)|\}
\ge\frac{e^{c|g|}}{6\pi|g|},
\qquad |g|\ge R.
\tag{52}
$$

Thus higher-target solutions cannot escape to large \(|h|\) near a finite noncollision lip. Equations (2)–(4) demonstrate that this properness statement cannot be strengthened to boundary nonexistence without additional information.
