# Boundary resonance and the normalized scalar bounce

## Result and convention

The inherited core multiplier enters the one-bounce term linearly, with its original normalization. For the dimension-three operator with vacuum two-point function $|x|^{-6}$, the leading momentum-space term is

\[
\boxed{
G_{R,\mathrm{bounce}}^{(1)}(\omega,k)
=\frac{i\pi^3}{4}\,\omega^2\,
\mathfrak R_0(\kappa)\,e^{i\omega t_b}
\quad\text{at leading core-scaling order},
\qquad
t_b=\frac\beta2(1+i).
}
\tag{1}
\]

Here

\[
G_R(\omega,\mathbf k)
=-i\int_0^\infty dt\int d^3x\,
e^{i\omega t-i\mathbf k\cdot\mathbf x}
\langle[O(t,\mathbf x),O(0)]\rangle_\beta,
\qquad \rho=-2\operatorname{Im}G_R,
\tag{2}
\]

and positive real $\omega$ is approached with the prescribed retarded lateral continuation. In horizon units $r_h=1$, $\kappa=k\omega^{-1/3}$; physical units are restored below. The source convention with **plus** $i$ multiplying the commutator, used by Afkhami-Jeddi et al., reverses the sign of (1) and of the whole retarded Green function. The Euclidean normalization is the same in both conventions.

The coefficient is $\mathfrak R_0$, not its reciprocal. The relative coefficient $-i\mathfrak R_0$ in the supplied core solution is not itself a boundary Hankel reflection coefficient of the physical infalling wave. The exterior ordered transport and boundary Bessel phases are needed before extracting the source/response ratio.

Equation (1) is a specified classical high-frequency transseries sector, with the same canonical phase prescription as [recent-continuation-reference.md](recent-continuation-reference.md). It is not an exact finite-frequency expression, a momentum-integrated local correlator, or a uniform finite-rank bound.

## Exterior transport and the direction of the connection

The fixed ray relation is

\[
\psi_1^+=\psi_0^+-i\mathfrak R_0(\kappa)\psi_0^-.
\tag{3}
\]

Its canonical solutions have unit leading WKB coefficient and no constant in their phase primitive. Define the boundary-to-core factor

\[
X=e^{2i\omega I_\infty}=e^{i\omega t_b},
\qquad
I_\infty=\int_0^\infty\frac{dr}{r^2-r^{-2}}
=\frac\pi4(1+i)
\tag{4}
\]

in $r_h=1$ units, passing below the real horizon. The continuation retains the negative-imaginary-to-positive-real core path specified in the bounce-contour note.

The physical exterior transport selects a row of the **inverse** ordered Stokes matrix. For $d=4$ there is no additional nonspiralling factor $X_f$; equations (11.1), (14.38), and (15.21) of [Jia–Rangamani, arXiv:2611.13261v1](https://arxiv.org/html/2611.13261v1#S14.SS4) give the relevant row as

\[
\boxed{
(\mathbb K_+^{-1})_{21}=iX\mathcal R_0,
\qquad
(\mathbb K_+^{-1})_{22}=1.
}
\tag{5}
\]

The symbol $\mathcal R_0$ may retain the specified formal frequency corrections or a compatible lateral resummation. At leading core order it is $\mathfrak R_0(\kappa)$. The other row contains the horizon-spiral data; it does not enter the retarded source/response ratio. Thus their intermediate reciprocal factors do not invert the multiplier in (5).

For noninteger $\nu=\Delta-2$, the transport ratio is consequently

\[
\boxed{
Q_\nu=
\frac{1-e^{i\pi\nu}X\mathcal R_0}
{1-e^{-i\pi\nu}X\mathcal R_0}.
}
\tag{6}
\]

The phase primitive in (4) is the singularity-anchored finite-part primitive. For the classical even-dimensional neutral problem, the source's equations (15.1)–(15.5) show why the formal subleading outer primitives do not add a finite transport constant. This is compatible with keeping the momentum dependence in the canonical core multiplier rather than shifting it into an arbitrary constant phase.

The auxiliary solution decaying toward the complex horizon is not the same as the physical infalling solution. Transporting that auxiliary solution alone and then identifying it as retarded reverses the correction in (5). At $k=0$, the boundary matching in [Afkhami-Jeddi et al., arXiv:2510.21673v3, equations (19)–(21)](https://arxiv.org/html/2510.21673v3#S4.SS1) explicitly distinguishes the steepest-descent solution from the exponentially close infalling one. Their $+i$ retarded convention accounts for the overall sign difference noted after (2).

## Absolute vacuum normalization

Adopt a common analytic regulator $\nu=1+\epsilon$ and unit-normalized position-space vacuum family. Up to local subtraction terms, its Euclidean Fourier transform is

\[
G_{E,\nu}^{\mathrm{vac}}(p_E)
=\pi^2 2^{-2\nu}
\frac{\Gamma(-\nu)}{\Gamma(\nu+2)}
(p_E^2)^\nu.
\tag{7}
\]

The Fourier transform uses no extra $(2\pi)^{-4}$ prefactor in the forward transform. The inverse transform has the usual $(2\pi)^{-4}$. For the convention (2),

\[
G_{R,\nu}^{\mathrm{vac}}(\omega,k)
=-\pi^2 2^{-2\nu}
\frac{\Gamma(-\nu)}{\Gamma(\nu+2)}
\bigl[k^2-(\omega+i0)^2\bigr]^\nu.
\tag{8}
\]

For $\omega>k\geq0$, put $p=\sqrt{\omega^2-k^2}>0$. The branch in (8) is $\log[-p^2-i0]=\log p^2-i\pi$. Because $\Gamma(-1-\epsilon)=\epsilon^{-1}+O(1)$, its residue at the dimension-three point is

\[
\boxed{
\operatorname*{Res}_{\nu=1}G_{R,\nu}^{\mathrm{vac}}
=\frac{\pi^2}{8}p^2.
}
\tag{9}
\]

After a common local subtraction, the nonlocal vacuum answer is

\[
G_{R,3}^{\mathrm{vac}}(\omega,k)
=\frac{\pi^2}{8}p^2
\log\frac{-p^2-i0}{\mu^2}
+\text{local polynomial},
\quad
\rho_{\mathrm{vac}}=\frac{\pi^3}{4}p^2.
\tag{10}
\]

The source's dimensionless Green function $-B/A$ strips a positive holographic factor. At $\nu=1$ that factor is $2\kappa_3r_h^2$, with $\kappa_3=\pi^2/4$ from [kk-scalar-background.md](kk-scalar-background.md). Multiplying its residue $(\omega^2-k^2)/(4r_h^2)$ gives (9). Thus the rank dependence and the normalization of a generic unnormalized single trace do not appear in (1).

The logarithmic residue is state independent at this dimension: the source expansion reaches the resonant order at relative radial power two, while the neutral thermal metric first differs from AdS at power four. The completed eight-derivative probe insertion vanishes still faster near the boundary. Their analytic outer corrections therefore do not replace (9) by a thermal amplitude. Their finite parts remain in the transport-free answer.

## Resonant limit of the transport factor

Let $Z=X\mathcal R_0$ and assume its dimension dependence is analytic at $\nu=1$. Equation (6) has $Q_1=1$, but

\[
\boxed{
\left.\partial_\nu Q_\nu\right|_{\nu=1}
=\frac{2\pi iZ}{1+Z}.
}
\tag{11}
\]

The derivatives of $Z$ cancel between numerator and denominator at the resonant value. Let the canonically defined transport-free factor have Laurent expansion $A_\nu=R_{\rm vac}/(\nu-1)+A_0+\cdots$, with residue (9). Taking the finite part only after multiplying gives

\[
\boxed{
\operatorname{FP}_{\nu=1}(A_\nu Q_\nu)
=A_0+\frac{i\pi^3}{4}p^2\frac{Z}{1+Z}.
}
\tag{12}
\]

The second term is independent of the local polynomial ambiguity in $A_0$. Expanding it in the one-bounce sector gives

\[
G_{R,\mathrm{bounce}}^{(1)}
=\frac{i\pi^3}{4}(\omega^2-k^2)
\mathcal R_0\,e^{i\omega t_b}.
\tag{13}
\]

At fixed core momentum $\kappa$, $k^2/\omega^2=\kappa^2\omega^{-4/3}$ in horizon units, so (13) reduces to (1) at leading order. The rational expression in (12) records repeated powers of this particular transport factor; it should not be interpreted as an all-orders corrected-string solution. Additional formal frequency corrections and their resummation prescription travel with $A_0$ and $\mathcal R_0$.

Setting $Q_1=1$ before multiplying by the pole would discard (11)–(13). The integer-dimension resonance therefore leaves a finite bounce contribution rather than removing it.

## Direct integer-order Hankel check

The same coefficient follows without varying the dimension. Near the AdS boundary let $z=1/r$ and write the local matched solution as

\[
\phi(z)=z^2[H_1^{(1)}(pz)+\alpha H_1^{(2)}(pz)].
\tag{14}
\]

In the exterior transport convention (6), the general-order boundary coefficient is $\alpha=Ze^{-i\pi\nu}$, hence $\alpha=-Z$ at $\nu=1$. The small-argument Bessel expansions give

\[
\begin{aligned}
A&=-\frac{2i(1-\alpha)}{\pi p},\\
\frac BA&=
-\frac{p^2}{2}\left[\log(p/2)+\gamma_E-\frac12\right]
+\frac{i\pi p^2}{4}\frac{1+\alpha}{1-\alpha},
\end{aligned}
\tag{15}
\]

where $\phi=A z-(p^2A/2)z^3\log z+Bz^3+\cdots$. The physical retarded response is $-2\kappa_3 B/A$, up to the common local subtraction. Subtracting its $\alpha=0$ value yields

\[
\delta G_R=-i\kappa_3\pi p^2\frac{\alpha}{1-\alpha}
=\frac{i\pi^3}{4}p^2\frac{Z}{1+Z},
\tag{16}
\]

which reproduces (12). This check retains the logarithmic source term explicitly.

The reciprocal multiplier sometimes appears when a core dominant solution is renormalized, as in Jia–Rangamani equation (15.13). That normalization changes both source and response by the same scalar and cancels from their ratio. The lower row (5), or directly (14)–(16), fixes the surviving coefficient. In particular, a zero of $\mathcal R_0$ removes this bounce channel; replacing it by $1/\mathcal R_0$ would create a spurious divergence.

## Phase and physical units

At zero momentum $\mathfrak R_0(0)=-2$, so

\[
G_{R,\mathrm{bounce}}^{(1)}(\omega,0)
=-\frac{i\pi^3}{2}\omega^2
e^{-\beta\omega/2}e^{i\beta\omega/2}.
\tag{17}
\]

For the spectral function in (2),

\[
\delta\rho^{(1)}
=-\frac{\pi^3}{2}p^2\operatorname{Re}(\mathfrak R_0X),
\qquad
\left.\frac{\delta\rho^{(1)}}{\rho_{\rm vac}}\right|_{k=0}
=4e^{-\beta\omega/2}\cos(\beta\omega/2).
\tag{18}
\]

The complex-conjugate exponential enters this real spectral quantity. The selected future one-bounce retarded sector itself carries $X=e^{i\omega t_b}$, not $X^*$.

For arbitrary fixed temperature, $r_h=\pi T=\pi/\beta$. Define

\[
\widehat\omega=\omega/r_h,
\quad \widehat k=k/r_h,
\quad \kappa=\widehat k\widehat\omega^{-1/3}
=\frac{k}{r_h^{2/3}\omega^{1/3}}.
\tag{19}
\]

The dimensionful prefactor is $r_h^2\widehat\omega^2=\omega^2$. There is no additional factor of $\beta$, $r_h$, or $(2\pi)^3$ in the momentum Green function (1). A later local zero-spatial-separation reconstruction must still use $\int d^3k/(2\pi)^3$.

For the supplied formal first-order corrected core, replacing $\mathfrak R_0$ by $\mathfrak R_0^{\rm tr}(\Gamma,\kappa)$ preserves the same resonant normalization. In particular, at $r_h=1$, $\kappa=0$, the known derivative in [kk-core-first-variation.md](kk-core-first-variation.md) gives

\[
\delta_\gamma G_{R,\mathrm{bounce}}^{(1)}
=i\frac{5905\pi^5}{13824}\,\gamma\omega^6
e^{i\omega t_b}
\quad\text{at the displayed formal core order}.
\tag{20}
\]

This is a coefficient of the controlled outer/formal matching expansion, not a damping theorem for $\Gamma=O(1)$. The nonzero-momentum connection, uniform spatial momentum integration, completed core dynamics, and a continued finite-rank remainder remain separate requirements.
