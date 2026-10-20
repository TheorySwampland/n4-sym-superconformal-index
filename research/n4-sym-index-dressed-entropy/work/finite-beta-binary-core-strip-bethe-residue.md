# The nonzero strip Bethe residue of the binary core packet

Date: 2026-10-20. The exact finite-grid binary packet has a meromorphic shift primitive whose strip Bethe-pole residue is nonzero at the actual regulator. Its signed coefficient is asymptotically \(-4/3\) times the complete binary-core strip integral. The discrete residue calculation includes all source modes and all binary core lifts. It is a local residue theorem: no incidence of this pole in the completed physical contour is assigned here, and neither other Bethe poles nor physical source poles are discarded. The new deduction awaits independent review.

The analytic input is [the signed binary-core strip theorem](finite-beta-binary-core-strip-saddle.md). The accompanying [exact grid-period reduction](finite-beta-binary-grid-period-reduction.md) gives the meromorphic shift primitive, the compatible shell indentation, and its three Bethe and two equal scalar source residues. The [physical contact-completion identity](finite-beta-binary-core-contact-completion.md) remains necessary when converting a naive closed period to the corrected physical current.

## Exact shift primitive

Set

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{\pi i}{5},\qquad
p=e^L,\qquad
\delta_N=\frac{\beta}{N^2},\qquad
K=N-1,\qquad \rho=e^{L/K}.
\tag{1}
$$

The branch \(\sqrt\rho=e^{L/(2K)}\) is fixed. Let \(W_N,R_N\) be the complete physical pair and its multiplier, with

$$
W_N(px)=R_N(x)W_N(x),\qquad R_N(px)=R_N(x).
\tag{2}
$$

At the folded midpoint core, write the binary interaction packet as a meromorphic function of the outlier coordinate:

$$
H_N(z)=
\prod_{j=0}^{K-1}
\left[
W_N(z\rho^{-j-1/2})+
W_N(pz\rho^{-j-1/2})
\right].
\tag{3}
$$

Thus \(H_N(p^u)=H_{K,N}(u)\) in the strip note. The exact grid-shift identity is

$$
H_N(\rho z)=r_N(z)H_N(z),\qquad
r_N(z)=R_N(z\sqrt\rho).
\tag{4}
$$

Define the complete orbit multiplier and orbit sum

$$
\begin{aligned}
A_{K,N}(z)&=\prod_{\ell=0}^{K-1}r_N(\rho^\ell z),\\
T_{K,N}(z)&=\sum_{\ell=0}^{K-1}H_N(\rho^\ell z).
\end{aligned}
\tag{5}
$$

Because \(r_N(pz)=r_N(z)\),

$$
A_{K,N}(\rho z)=A_{K,N}(z),\qquad
H_N(pz)=A_{K,N}(z)H_N(z),
\tag{6}
$$

and hence

$$
T_{K,N}(\rho z)-T_{K,N}(z)
=[A_{K,N}(z)-1]H_N(z).
\tag{7}
$$

The meromorphic function

$$
G_{K,N}(z)=\frac{T_{K,N}(z)}{A_{K,N}(z)-1}
\tag{8}
$$

therefore satisfies the exact identity

$$
\boxed{G_{K,N}(\rho z)-G_{K,N}(z)=H_N(z).}
\tag{9}
$$

This is a meromorphic identity, including removable points. Its use in a closed-period integral requires a signed shell and a common indentation wherever either boundary meets a pole of \(G_{K,N}\).

## The strip Bethe root and its derivative

Retain the full Fourier source from the strip note:

$$
R_N(p^u)=-e^{2\pi iu}e^{h_N(e^{2\pi iu})},
\qquad
h_N(w)=\sum_{m\ge1}C_{m,N}(w^m-w^{-m}).
\tag{10}
$$

Let

$$
\epsilon=e^{-\pi\sqrt{15}/2}<0.003,\qquad
|C_{m,N}|\le\frac{6\epsilon^m}{m(1-\epsilon^5)}.
\tag{11}
$$

Multiplying (10) at the \(K\) midpoint shifts gives, on a fixed neighborhood of the real strip,

$$
\boxed{
A_{K,N}(p^u)
=\exp\left[
2\pi iKu+
K\sum_{n\ge1}(-1)^nC_{nK,N}
(e^{2\pi inKu}-e^{-2\pi inKu})
\right].}
\tag{12}
$$

The signs from the \(K\) factors \(-1\) and the midpoint phases cancel exactly. Thus

$$
A_{K,N}(1)=1
\tag{13}
$$

at every finite regulator, and

$$
\left.\partial_u A_{K,N}(p^u)\right|_{u=0}
=2\pi iK
\left[1+2K\sum_{n\ge1}n(-1)^nC_{nK,N}\right].
\tag{14}
$$

In particular,

$$
\left|
2K\sum_{n\ge1}n(-1)^nC_{nK,N}
\right|
\le
\frac{12\epsilon^K}{(1-\epsilon^5)(1-\epsilon^K)}.
\tag{15}
$$

The root at \(z=1\) is simple for all sufficiently large \(K\). All \(z=\rho^j\), \(j\in\mathbb Z\), belong to the same strip Bethe orbit. Equation (6) gives the same logarithmic derivative of \(A_{K,N}\) at each of them.

The original \(H_N\) is holomorphic at these points. They lie between the midpoint vector-zero positions, and the full source is analytic on a common neighborhood of the real additive strip. Thus a pole of (8) at \(z=1\), if present, is an auxiliary pole of the shift primitive rather than a singularity of the original physical one-body density.

## Signed discrete saddle

Use the quantities \(c_N,g_{0,N},P_N,D_N,\mathcal A_N\) from the strip theorem:

$$
\begin{aligned}
P_N(u)&=\sum_{m\ge1}\frac{C_{m,N}}{2\pi im}
(e^{2\pi imu}+e^{-2\pi imu}),\\
D_N&=2\pi i+P_N''(1/2),\qquad
\operatorname{Re}D_N\le-2\pi\epsilon<0,\\
\mathcal A_N&=c_N
\exp[g_{0,N}+P_N(1/2)+i\pi/12].
\end{aligned}
\tag{16}
$$

The Gaussian square root is fixed by \(\operatorname{Re}(-D_N)>0\). The analytic factorization proved there is

$$
H_N(p^u)=
8c_N^K e^{K(g_{0,N}+i\pi/3)-i\pi/(12K)}
\cos^3(\pi Ku)\,
e^{K[i\pi u^2+P_N(u)]}a_{K,N}(u),
\tag{17}
$$

where \(a_{K,N}=1+O(K^{-1})\), with uniform bounds on every fixed analytic derivative.

At the orbit points \(u=j/K\),

$$
\cos^3(\pi j)=(-1)^j=e^{i\pi j}.
\tag{18}
$$

Thus the exact orbit sum in (5) has the form

$$
\begin{aligned}
T_{K,N}(1)
={}&8c_N^K e^{K(g_{0,N}+i\pi/3)-i\pi/(12K)}\\
&\times
\sum_{j=0}^{K-1}
\exp\left\{
K\left[i\pi\left((j/K)^2+j/K\right)+P_N(j/K)\right]
\right\}a_{K,N}(j/K).
\end{aligned}
\tag{19}
$$

The actual source satisfies the strict real-part gap

$$
\operatorname{Re}P_N(1/2)-\operatorname{Re}P_N(u)
\ge\frac{\epsilon}{2\pi}[1+\cos(2\pi u)]
\qquad (u\in\mathbb R).
\tag{20}
$$

Consequently only a fixed small neighborhood of \(u=1/2\) needs to be retained in (19), with an exponentially small error. Insert a smooth cutoff equal to one in a smaller neighborhood of that point. Poisson summation for this compactly supported function turns its lattice sum into

$$
K\sum_{m\in\mathbb Z}
\int
\chi(u)a_{K,N}(u)
\exp\left\{
K[i\pi u^2+i\pi(1-2m)u+P_N(u)]
\right\}\,du.
\tag{21}
$$

The only stationary mode on the support is \(m=1\). Its saddle is exactly \(u=1/2\), because \(P_N'(1/2)=h_N(-1)=0\), and its phase and second derivative are

$$
P_N(1/2)-\frac{i\pi}{4},
\qquad D_N.
\tag{22}
$$

For all other \(m\), the complete phase derivative is bounded below by a constant times \(1+|m-1|\). Repeated integration by parts therefore gives any desired inverse power of \(K\), with summable decay in \(m\). The full phase is differentiated; its exponentially localized real part is not treated as an uncontrolled \(K\)-dependent amplitude. Equation (20) bounds the remaining integral by the same \(K^{-1/2}\) Gaussian envelope.

The \(m=1\) term in (21) is consequently

$$
\sqrt K\,e^{K[P_N(1/2)-i\pi/4]}
\sqrt{\frac{2\pi}{-D_N}}\,[1+O(K^{-1})].
\tag{23}
$$

Combining (19) and (23) proves the signed discrete asymptotic

$$
\boxed{
T_{K,N}(1)
=8\,\mathcal A_N^K
\sqrt{\frac{2\pi K}{-D_N}}\,
[1+O(K^{-1})].}
\tag{24}
$$

There is no parity restriction on \(K\). The factor \(8\) is significant: on the integer grid the first and third cosine harmonics agree through (18), while the continuous strip integral has coefficient \(6\). The finite-regulator coefficients are retained throughout; this is not an interchange of a root limit and a growing lattice sum.

## Formal local period residue

Define the local residue in the normalization appropriate to a logarithmic contour integral:

$$
\mathfrak r_{K,N}
:=\operatorname{Res}_{z=1}
G_{K,N}(z)\frac{dz}{z}.
\tag{25}
$$

If a positively oriented signed shell contains this pole once, its contribution to the integral of \(G_{K,N}(z)\,dz/(2\pi iz)\) is \(\mathfrak r_{K,N}\). This sentence specifies the normalization, not the incidence of the physical shell.

Since \(z=p^u\), equations (14) and (24) give

$$
\mathfrak r_{K,N}
=
\frac{L\,T_{K,N}(1)}
{\left.\partial_uA_{K,N}(p^u)\right|_{u=0}},
\tag{26}
$$

and hence

$$
\boxed{
\mathfrak r_{K,N}
=\frac{4L}{\pi i}\,
\mathcal A_N^K
\sqrt{\frac{2\pi}{-KD_N}}\,
[1+O(K^{-1})].}
\tag{27}
$$

The residue is nonzero for all sufficiently large \(N\). By (7), \(T_{K,N}\) is invariant under \(z\mapsto\rho z\) on this Bethe orbit, so every translate \(z=\rho^j\) has exactly the same logarithmic residue.

The signed conditional strip integral is

$$
\mathfrak B_{K,N}
=-\frac{3L}{\pi i}\,
\mathcal A_N^K
\sqrt{\frac{2\pi}{-KD_N}}\,[1+O(K^{-1})].
\tag{28}
$$

Therefore

$$
\boxed{
\frac{\mathfrak r_{K,N}}{\mathfrak B_{K,N}}
=-\frac43[1+O(K^{-1})].}
\tag{29}
$$

This comparison includes both the phase and the complete leading coefficient.

## What the residue obstructs

The physical strip passes through the orbit \(z=\rho^j\), while \(H_N\) itself is regular there. The naive contour and its \(\rho\)-translate can also share a long part of the same spiral. Formula (9) therefore cannot be integrated by declaring the two periods equal through a holomorphic contour deformation: the explicitly nonzero poles (27) occur on that proposed deformation.

A correct complete-period use of (9) must choose compatible indentations of both boundaries, keep the resulting signed multiplicities, and retain all other Bethe and source poles. In particular, the two other torsion classes cannot be omitted on the basis of exploratory midpoint values. At the physical level, the contact-completion formula additionally contains scalar fusion and contacted-core boundary terms. No identity canceling those terms against the shell source residues is proved here.

The exact-grid residue (27) also does not by itself prove stability for off-grid core boxes: the finite-orbit identity (4) uses the uniform grid. The already proved strip and cap-slab box theorems remain valid, but assigning their core integration to this auxiliary residue would require a separate exact off-grid period representation. Thus the present result supplies a nonzero signed local term and a concrete obstruction to residue-free telescoping, while leaving the full physical period unresolved.
