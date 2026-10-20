# Horizontal inheritance of a continuous Bethe component

Date: 2026-10-20. A rank-three continuous Bethe branch has an exact realization at every rank \(N=3k\): replace each of its three effective particles by a complete horizontal \(k\)-torsion packet. The complete multiplier, the complete source, and the transverse Bethe differential all admit exact multiplication formulas. In particular, the source on the inherited branch is a \(k\)-th power of the effective rank-three source, times an explicit packet constant.

This is an actual family at the balanced regulator. It does not identify its proper trace with a power of the rank-three trace. The transverse determinant and the physical source descent remain part of that trace. At one explicit ordinary point of the family, the uncontracted source has zero quadratic rate; no large-rank trace bound follows from that pointwise statement. These new deductions await independent review.

## Complete multiplier

Keep the physical parameters and full pair source

$$
p=e^{-\beta-\pi i/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
t=e^{-\delta+2\pi i/5},\qquad
v=pe^{\delta/2+4\pi i/5},\qquad
tv^2=p^2,
$$
$$
W(x;p,t,v)=
\frac{\Gamma(tx;p,p)\Gamma(t/x;p,p)
\Gamma(vx;p,p)^2\Gamma(v/x;p,p)^2}
{\Gamma(x;p,p)\Gamma(1/x;p,p)}.
\tag{1}
$$

Put \(a=p/v\), so \(a^2=t\), and write

$$
R(x)=\frac{W(px)}{W(x)}
=-x\frac{\theta(tx;p)}{\theta(t/x;p)}
\left[\frac{\theta(vx;p)}{\theta(v/x;p)}\right]^2,
\qquad
D(x)=x\partial_x\log R(x).
\tag{2}
$$

The multiplier is elliptic, \(R(px)=R(x)\), and obeys \(R(x^{-1})=R(x)^{-1}\). Consequently \(D(px)=D(x)=D(x^{-1})\). The \(N\)-particle equations are

$$
A_i=\prod_{j\ne i}R(z_i/z_j)=1.
\tag{3}
$$

Let \(\omega=e^{2\pi i/k}\) and introduce effective parameters

$$
P=p^k,\qquad T=t^k,\qquad V=v^k,\qquad
TV^2=P^2.
\tag{4}
$$

Subscript “eff” means that every nome and flavor in (1)–(2) is replaced by (4). The elementary product identities are

$$
\prod_{r=0}^{k-1}\theta(x\omega^r;p)=\theta(x^k;P),
\qquad
\prod_{r=0}^{k-1}\Gamma(x\omega^r;p,p)
=\Gamma(x^k;P,P).
\tag{5}
$$

Both follow directly by multiplying the factors \(1-y\omega^r\) in their defining products. In (2), the product of the \(k\) elementary prefactors \(-x\omega^r\) is \(-x^k\). Thus

$$
\boxed{
\prod_{r=0}^{k-1}R(x\omega^r)=R_{\mathrm{eff}}(x^k),
\qquad
\prod_{r=0}^{k-1}W(x\omega^r)=W_{\mathrm{eff}}(x^k).
}
\tag{6}
$$

No flavor or nome limit has been taken.

## Actual inherited fiber

Take

$$
z_{a,r}=q_a\omega^r,\qquad
1\le a\le3,\quad 0\le r<k,\qquad
X_a=q_a^k.
\tag{7}
$$

The product within a packet is one:

$$
\prod_{\substack{0\le s<k\\s\ne r}}R(\omega^{r-s})=1.
\tag{8}
$$

Indeed, inversion pairs cancel, and the unpaired factor when \(k\) is even is \(R(-1)=1\). Cross-packet multiplication in (6) then gives

$$
\boxed{
A_{a,r}=\prod_{b\ne a}R_{\mathrm{eff}}(X_a/X_b)
 =A^{\mathrm{eff}}_a,
}
\tag{9}
$$

independently of \(r\). Therefore every effective three-particle Bethe configuration produces an exact \(3k\)-particle configuration.

For the balanced degree-three multiplier, let

$$
R_{\mathrm{eff}}(x_1)
=R_{\mathrm{eff}}(x_2)
=R_{\mathrm{eff}}(x_3)=\lambda,
\qquad x_1x_2x_3=1
\quad\text{on }E_P.
\tag{10}
$$

An ordered full fiber has the stated Abel sum. Set

$$
x_1=X_1/X_2,\qquad
x_2=X_2/X_3,\qquad
x_3=X_3/X_1.
$$

The three right sides of (9) are then ratios of the common values in (10), hence equal to one. This gives a continuous actual \(N=3k\) Bethe family. The physical regulator is

$$
\delta=\frac{\beta}{9k^2}.
\tag{11}
$$

The effective parameters (4) are balanced parameters with \(-\log|T|=\beta/(9k)\); they are not the fixed rank-three benchmark used in the numerical rank-three trace certificate. In particular, that certificate cannot simply be raised to the \(k\)-th power.

The construction is local on the elliptic quotient. Choosing a different \(k\)-th root \(q_a\) only permutes its packet. Choosing a different period representative changes the source by its physical multiplier character, as it does in the original model.

## Exact source

Define the internal packet weight

$$
C_k=\prod_{0\le r<s<k}W(\omega^{r-s};p,t,v).
\tag{12}
$$

Every ratio between two distinct packets occurs \(k\) times. Equation (6) therefore proves

$$
\boxed{
\mathcal W_{3k}\big|_{\mathrm{packet}}
=C_k^3\prod_{a<b}W_{\mathrm{eff}}(X_a/X_b)^k.
}
\tag{13}
$$

For example, an exact product without a square-root choice is

$$
C_k=
\begin{cases}
\displaystyle\prod_{j=1}^{(k-1)/2}W(\omega^j)^k,
&k\ \text{odd},\\[6pt]
\displaystyle W(-1)^{k/2}
\prod_{j=1}^{k/2-1}W(\omega^j)^k,
&k\ \text{even}.
\end{cases}
\tag{14}
$$

Let

$$
I_1(p,t,v)=(p;p)_\infty^2\Gamma(t;p,p)\Gamma(v;p,p)^2.
$$

Near \(x=1\), the full pair factor has the expansion

$$
W(x)=-I_1(p,t,v)^2(\log x)^2
 \bigl[1+O(\log x)\bigr].
\tag{15}
$$

Apply (6) to \(W\), divide by \(W(x)\), and send \(x\to1\). This fixes

$$
\boxed{
C_k^2=
\left[
k^2\frac{I_1(P,T,V)^2}{I_1(p,t,v)^2}
\right]^k.
}
\tag{16}
$$

Equation (14), rather than a freely chosen square root in (16), specifies the complex phase.

The exact rank-three identity from [the continuous branch calculation](finite-beta-continuous-branch-grouping.md) has the form

$$
\prod_{a<b}W_{\mathrm{eff}}(X_a/X_b)
 =C_{\mathrm{eff}}\frac{(\lambda+1)^2}{\lambda}.
$$

Thus, in the same compatible source representatives,

$$
\boxed{
\mathcal W_{3k}\big|_{\mathrm{branch}}
=C_k^3 C_{\mathrm{eff}}^k
\left[\frac{(\lambda+1)^2}{\lambda}\right]^k.
}
\tag{17}
$$

The zeros and poles visible in this expression still have to be treated in the resolved source complex. They do not by themselves determine the proper continuous-group trace.

## Fourier differential

Before fixing the common scale, the logarithmic Bethe differential is the Laplacian

$$
(L_Nu)_i
=\sum_{j\ne i}D(z_i/z_j)(u_i-u_j).
\tag{18}
$$

On (7), diagonalize the cyclic packet translation with

$$
u_{a,r}=\omega^{sr}v_a,\qquad 0\le s<k.
$$

Put

$$
F_s(x)=\sum_{\ell=0}^{k-1}
D(x\omega^\ell)\omega^{-s\ell},
\qquad
U_s=F_0(1)-F_s(1).
\tag{19}
$$

The resulting \(3\times3\) matrix is exactly

$$
\boxed{
(M_s)_{aa}=U_s+\sum_{b\ne a}F_0(q_a/q_b),
\qquad
(M_s)_{ab}=-F_s(q_a/q_b)\quad(a\ne b).
}
\tag{20}
$$

Differentiating (6) gives \(F_0(x)=kD_{\mathrm{eff}}(x^k)\), so

$$
M_0=kL_{\mathrm{eff}}.
\tag{21}
$$

The common translation is one zero mode of \(M_0\). At an ordinary point of the effective continuous branch, its other two-dimensional quotient has rank one, supplying the branch tangent kernel. The remaining \(3(k-1)\) directions are precisely the nonzero modes in (20).

Write

$$
D_\perp=\prod_{s=1}^{k-1}\det M_s.
\tag{22}
$$

Away from the continuous zero itself, let \(J_N\) and \(J_{\mathrm{eff}}\) be the usual reduced Laplacian cofactors. The Fourier product and the cofactor identity for a Laplacian give

$$
\boxed{J_N=kJ_{\mathrm{eff}}D_\perp.}
\tag{23}
$$

This identity holds as a holomorphic identity on the packet locus wherever the source multipliers are defined. The factor \(k\) follows from
\(\operatorname{pdet}(kL_{\mathrm{eff}})
=3k^2J_{\mathrm{eff}}\) and division by \(N=3k\).

At a continuous zero both sides vanish; (23) is not an instruction to divide by the vanishing \(J_{\mathrm{eff}}\). If \(D_\perp\ne0\), the nonzero modes can instead be eliminated as a regular transverse Koszul system. The resulting two-dimensional source density has the factor

$$
\frac{\mathcal W_{3k}}{kD_\perp}
\,d\log X_1\wedge d\log X_2,
\tag{24}
$$

with the fixed gauge and orientation used in (23). The first normal jet of this density and its period descent are still needed. In particular, a nonzero or moderately sized source in (17) alone gives no estimate for the density (24).

[The packet normal-trace calculation](finite-beta-packet-normal-trace.md) makes this elimination precise and gives its remaining normal jet. It also retains the source character \((A_a^{\mathrm{eff}})^k\), which changes the corresponding rank-three seam term by a factor of \(k\).

## Explicit point and raw quadratic rate

The three nonidentity half-periods satisfy

$$
R_{\mathrm{eff}}(-1)
=R_{\mathrm{eff}}(\sqrt P)
=R_{\mathrm{eff}}(-\sqrt P)=1.
\tag{25}
$$

For the latter two equalities, theta quasiperiodicity reduces the value to \(P^2/(TV^2)=1\). They are three distinct points, so they form the full degree-three fiber over \(\lambda=1\).

One representative of (7) at this point is

$$
(q_1,q_2,q_3)=
\left(1,e^{\pi i/k},\sqrt p\right),
\qquad
(X_1,X_2,X_3)=(1,-1,\sqrt P).
\tag{26}
$$

Use the compatible square root \(\sqrt P=(\sqrt p)^k\). Changing its sign merely permutes the half-period factors below. The rank-three source factor is

$$
W_{\mathrm{eff}}(-1)
W_{\mathrm{eff}}(\sqrt P)
W_{\mathrm{eff}}(-\sqrt P).
\tag{27}
$$

At (11), \(P\) is exponentially small in \(k\), while \(T=e^{-\beta/(9k)}e^{2\pi ik/5}\). The gamma products and a single gamma shift at the half-period give

$$
I_1(P,T,V)=\frac{1+O(k|P|)}{1-T},
$$
$$
W_{\mathrm{eff}}(-1)=
\frac{4}{(1+T)^2}
\bigl[1+O(|P|)\bigr],
\qquad
W_{\mathrm{eff}}(\pm\sqrt P)
 =\frac{1+O(|P|^{1/2})}{T}.
\tag{28}
$$

The constants are uniform along the five rank residue classes. For example, to obtain the half-period formula, shift the factors with argument \(T/\sqrt P\) and \(1/\sqrt P\) downward once, and the factor \(V\sqrt P\) upward once. All remaining gamma and theta arguments are of order \(|P|^{1/2}\), up to bounded factors. The finite original \(I_1(p,t,v)\) tends to a nonzero limit as \(\delta\to0\).

Equations (13), (16), and (28) give the explicit logarithm

$$
\begin{aligned}
\log\left|
\mathcal W_{3k}(\lambda=1)
\right|
={}&3k\log k-3k\log|1-T|
-3k\log|I_1(p,t,v)|\\
&+k\log\left|\frac{4}{T^2(1+T)^2}\right|
 +o(1).
\end{aligned}
\tag{29}
$$

Since \(1+T\) stays separated from zero,

$$
\log\left|
\mathcal W_{3k}(\lambda=1)
\right|
=
\begin{cases}
3k\log k+O(k),&5\nmid k,\\
6k\log k+O(k),&5\mid k.
\end{cases}
\tag{30}
$$

In particular,

$$
\boxed{
\lim_{k\to\infty}
\frac{1}{(3k)^2}
\log\left|\mathcal W_{3k}(\lambda=1)\right|=0.
}
\tag{31}
$$

This is an exact raw-source conclusion at an actual point of a nonisolated family. A determinant bound uniform over the relevant part of the compact branch, followed by the signed two-dimensional source trace with its physical descent, is required before making any statement about the whole group's quadratic rate.

## Use of the reduction

The growing-rank question has been reduced to concrete data, rather than the number of Bethe solutions: the matrices (20), the contracted density (24), and its descent on the effective rank-three ordered-fiber curve. They retain every flavor and all finite-\(\beta\) dependence. Points where \(D_\perp=0\) must remain in the proper group or be resolved; they cannot be removed by applying the ordinary inverse-function argument beyond its domain.

These exact identities establish continuous-component inheritance and expose the determinant that can change its action. They do not establish global separation of the inherited component, evaluate its signed proper trace, or compare it with the basic sector.
