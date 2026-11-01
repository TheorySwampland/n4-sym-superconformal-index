# Cartan-background fluctuation spectrum

This note computes the quadratic physical bosonic spectrum of the canonical lattice candidate in [sym-reflection.md](sym-reflection.md) around a constant commuting scalar background. It supplies the bosonic degeneracy needed to compare with the Wilson–Majorana fermion dispersion. The calculation is at zero scalar mass, uses matched standard kinetic, plaquette, scalar-gradient and commutator coefficients, and concerns the one-loop ultraviolet expansion. It does not establish the interacting continuum limit.

## Canonical normalization and background

Use physical oscillator normalization

\[
H_2=\frac12\Pi^{\dagger}\Pi+
\frac12Y^{\dagger}KY.
\tag{1}
\]

An eigenvalue $\Omega^2$ of $K$ then gives oscillator frequency $\Omega$. This differs by a rescaling from the $p^2+qAq$ convention used in the heat-kernel bound, whose frequency is $2\sqrt A$.

Equation (1) is understood on real canonical coordinates. Complex root notation below combines the two real color coordinates of a root pair; the conjugate sector is counted explicitly when vacuum energies are stated.

Take $\operatorname{Tr}(T^aT^b)=\delta^{ab}/2$, link variables $U_{xj}=\exp(igaA_j(x+a\hat j/2))$, and the standard magnetic energy

\[
V_{\mathrm{mag}}=\frac{2}{g^2a}
\sum_{x,i<j}\left[N-\operatorname{ReTr}U_{x,ij}\right].
\tag{2}
\]

Together with $g^2(2a)^{-1}\sum E_{xj}^2$, this produces (1) for the canonical link fluctuation $a^{3/2}A_j$. The scalar fluctuation is normalized by the same factor: $q_x=a^{3/2}\delta X_x$. The gradient and commutator potentials have their ordinary dimensionally reduced Yang–Mills relative coefficients. No additional scalar mass is included in the present spectrum.

Let $\overline X_I$, $I=4,\ldots,9$, be constant mutually commuting Hermitian Cartan matrices, and take the background links to be the identity. For a root $\alpha$, define

\[
m_I=g\alpha(\overline X_I),
\qquad m^2=\sum_{I=4}^9m_I^2,
\qquad
\widehat k_j=\frac2a\sin\frac{k_ja}{2}.
\tag{3}
\]

The root components obey the usual reality relation between $\alpha$ and $-\alpha$. Link gauge fluctuations are Fourier transformed at link midpoints, while scalar fluctuations are transformed at sites. This convention is necessary to see the common $\widehat k_j$ without spurious cosine factors.

## Quadratic bosonic form

Suppress the root and momentum labels and write

\[
Y=(A_1,A_2,A_3,\eta_4,\ldots,\eta_9)^{\mathsf T},
\qquad
v=(\widehat k_1,\widehat k_2,\widehat k_3,m_4,\ldots,m_9)^{\mathsf T}.
\tag{4}
\]

With a consistent sign convention for the covariant derivative, the linearized field strengths are

\[
F_{ij}^{(1)}=i(\widehat k_iA_j-\widehat k_jA_i),
\]

\[
F_{jI}^{(1)}=i(\widehat k_j\eta_I-m_IA_j),
\qquad
F_{IJ}^{(1)}=i(m_I\eta_J-m_J\eta_I).
\tag{5}
\]

For example, the covariant scalar difference on the link is

\[
U_{xj}(\overline X_I+\eta_I(x+a\hat j))U_{xj}^{\dagger}
-(\overline X_I+\eta_I(x))
=\eta_I(x+a\hat j)-\eta_I(x)+iga[A_j,\overline X_I]+O(Y^2).
\]

Its midpoint Fourier phase gives exactly the middle expression in (5). The plaquette expansion similarly gives the first expression, and the scalar commutator gives the last. Reversing the convention for $D_j$ changes harmless signs in $v$ but not its norm or the spectrum.

The identity

\[
\sum_{M<N}|v_MY_N-v_NY_M|^2
=|v|^2|Y|^2-|v^{\dagger}Y|^2
\tag{6}
\]

therefore gives

\[
\boxed{K=(\widehat k^2+m^2)I_9-vv^{\dagger}.}
\tag{7}
\]

Matching the coefficients is essential. Independent lattice coefficients for the magnetic, scalar-gradient, and commutator terms need not yield the common matrix (7).

## Gauss reduction and degeneracy

The linearized gauge transformation moves $Y$ along $v$, and the linearized Gauss constraint is, up to the same phase convention,

\[
v^{\dagger}\Pi=0.
\tag{8}
\]

The fermion contribution to the gauge charge is quadratic in fluctuations, so it does not alter this linear bosonic constraint around a zero-fermion background. If $|v|^2>0$, choose the background-transverse gauge $v^{\dagger}Y=0$. Its variation along a gauge orbit is $|v|^2$ times the gauge parameter, so it fixes the one linear gauge direction. The constraint (8) removes the conjugate momentum. The reduced phase space has eight canonical oscillator coordinates, and (7) restricts to $|v|^2I_8$.

Thus the physical result is

\[
\boxed{\Omega_b(k,\alpha)^2
=\frac4{a^2}\sum_{j=1}^3\sin^2\frac{k_ja}{2}
+g^2\sum_{I=4}^9|\alpha(\overline X_I)|^2,}
\tag{9}
\]

with eight real branches per real adjoint color generator. Equivalently, one unordered root pair $\{\alpha,-\alpha\}$ has eight complex, or sixteen real, bosonic branches.

The count has the expected limiting forms. At $m=0$, $\widehat k\neq0$, there are two transverse gauge modes and six scalar modes. At $\widehat k=0$, $m\neq0$, there are three massive gauge modes and five scalar modes; the scalar parallel to $m_I$ supplies the gauge-orbit direction. If both $\widehat k$ and $m$ vanish, the linearized gauge rank drops. That residual-gauge and flat-modulus sector must be treated separately; its zero frequency contributes no zero-point energy but need not have a finite ordinary thermal Gaussian integral.

## Wilson–Majorana comparison

Use the Clifford convention of [majorana-reflection.md](majorana-reflection.md), with

\[
B=\gamma_4\gamma_5\gamma_6,
\qquad
s_j=\frac{\sin(k_ja)}a,
\qquad
W(k)=\frac r a\sum_{j=1}^3[1-\cos(k_ja)].
\tag{10}
\]

Split the scalar mass vector into the triplets $m_A=(m_4,m_5,m_6)$ and $m_C=(m_7,m_8,m_9)$. Up to simultaneous sign conventions irrelevant to the two branches, the root-sector Hermitian fermion symbol is

\[
h_F=\sum_js_j\gamma_j+\sum_Im_I\gamma_I+iBW.
\tag{11}
\]

The matrix $B$ commutes with $\gamma_4,\gamma_5,\gamma_6$ and anticommutes with the other six gamma matrices. Hence

\[
h_F^2=(s^2+m^2+W^2)I
+2W\,iB(\gamma_A\cdot m_A).
\tag{12}
\]

The last Hermitian matrix has eigenvalues $\pm|m_A|$, each with multiplicity eight when $m_A\neq0$. The two physical positive-frequency branches are therefore

\[
\boxed{E_{\pm}^2
=\sum_j\frac{\sin^2(k_ja)}{a^2}
+|m_C|^2+(W\pm|m_A|)^2.}
\tag{13}
\]

Within one complex root sector each $E_\pm$ has positive-energy multiplicity four and the same negative-energy multiplicity. One can see the pairing by choosing an internal gamma matrix in the $C$ triplet perpendicular to $m_C$; it anticommutes with $h_F$ while preserving the eigenspaces of $iB\gamma_A\cdot m_A$. Adding the conjugate root gives positive-frequency multiplicity eight for each branch. The coincident-branch case follows continuously.

Thus one unordered root pair contributes to the vacuum energy at a common momentum

\[
E_{0,\alpha}(k)=8\Omega_b(k)-4[E_+(k)+E_-(k)].
\tag{14}
\]

Writing $p=ak$, $b=a\Omega_b$ and $e_\pm=aE_\pm$, this is

\[
\boxed{E_{0,\alpha}(p)=\frac8a
\left[b(p)-\frac{e_+(p)+e_-(p)}2\right].}
\tag{15}
\]

On the finite torus used for reflection positivity, the bosons have periodic spatial momenta and the fermions have antiperiodic spatial momenta. Equation (14) is therefore a common-momentum comparison for the infinite-volume Brillouin-zone integral used to extract local ultraviolet coefficients; it is not an exact finite-box mode pairing.

At finite $\beta$, the ordinary thermal free energy also contains, per root pair and common momentum,

\[
\frac{16}{\beta}\log(1-e^{-\beta\Omega_b})
-\frac8\beta\left[\log(1+e^{-\beta E_+})+
\log(1+e^{-\beta E_-})\right].
\tag{16}
\]

These terms are ultraviolet suppressed and do not change the local ultraviolet divergences extracted from the vacuum part. They do not cancel even if all frequencies agree. The calculation supplies a fluctuation spectrum and multiplicity for the tuning analysis, not a supersymmetric cancellation of the ordinary thermal trace.
