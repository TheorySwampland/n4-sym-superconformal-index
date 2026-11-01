# Complete caloron Wick pole

## Result

The highest pole of the complete leading scalar-Gaussian cubic insertion does not cancel between its four Wick terms. On the paired spatial-axis divisor, the term with no scalar contractions has a nonzero $\Pi^{-10}$ coefficient after all physical fermion coordinates are saturated. The one-, two-, and three-contraction terms have maximal orders $\Pi^{-8}$, $\Pi^{-6}$, and $\Pi^{-4}$ respectively, so they cannot cancel that coefficient.

This uses the actual thermal scalar blocks in [caloron-axis.md](caloron-axis.md), rather than their local BPST approximation. The finite-rank orientation identity in [caloron-rank-moment.md](caloron-rank-moment.md) extends the coefficient to every $N\geq3$. After dividing by the common fermion partition factor at fixed moduli and using the problem's vacuum normalization, the charged-ordering coefficient is

\[
\boxed{
\mathcal P_{N,+-}
=\frac{27\pi^6}{320\beta^6}
\frac{N}{(N+2)(N^2-1)}
\frac{(1+c)^4(3+c)^4(5-c)^4}{c(c-1)^7},
\qquad c=\cos\frac{\pi\tau}{\beta}.
}
\tag{1}
\]

Thus the conditional Grassmann-normalized insertion has leading term $\mathcal P_{N,+-}\Pi^{-10}$. This normalization is a ratio of Grassmann integrals at fixed moduli, not the Gibbs normalization of the requested correlator. At $N=3$, the prefactor in (1) is $81\pi^6/(12800\beta^6)$. The Hermitian probe contains two equal charged orderings, so its coefficient in the same fixed caloron is twice (1). No assumption about the anti-caloron sum is required for that factor two.

At $\tau_b=\beta(-1+i)/2$, $c=i\sinh(\pi/2)$ and (1) is nonzero. This proves survival of a pole in the complete specified semiclassical insertion at a complexified collective-coordinate slice. It does not evaluate the inherited integration cycle, a residue after the remaining moduli integrations, the screened infrared completion, or the exact SYM correlator along the prescribed rank/coupling sequence.

## Paired thermal residue

Use the unrescaled ADHM hats $\widehat\phi^{AB}=i\phi^{AB}$, with canonical charged fields $Z=-i\widehat\phi^{12}/g_{\rm YM}$ and $Z^\dagger=-i\widehat\phi^{34}/g_{\rm YM}$. Let

\[
\alpha=\frac\pi\beta,\quad A=\alpha^2,\quad
a=\frac{\alpha\tau}{2},\quad
H=\alpha^2\csc^2a,\quad p=\alpha\cot a,\quad
R=\rho^2,\quad \Pi=1+RH.
\tag{2}
\]

Here $A$ is a scalar parameter and is unrelated to the triplet Green matrix in the contracted-channel note. The two insertion times relative to their midpoint center are $\pm\tau/2$. On $\Pi=0$,

\[
H=\frac{2A}{1-c},\qquad
p^2=\frac{A(1+c)}{1-c},\qquad
R=\frac{c-1}{2A}.
\tag{3}
\]

The leading core covariance in the exact axis profile is rank one. Define

\[
\chi_\pm^A=\xi^A\pm u t^A,
\qquad
u=\frac{p(2H+A)}{H(2H-A)}
=\frac{\sin(2a)}{2\alpha}\frac{5-c}{3+c},
\qquad
k=\sqrt2 R(2H-A)^2.
\tag{4}
\]

With $E=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, the traceless core block at the positive-time insertion is

\[
C^{12}=\frac{k}{\Pi^2}\mathsf M+O(\Pi^{-1}),
\qquad
\mathsf M=\chi_+^2\chi_+^{1T}E-\chi_+^1\chi_+^{2T}E.
\tag{5}
\]

The other insertion has $\chi_-$ and flavors $3,4$. The scalar coefficient $T$ in the diagonal orientation blocks has leading term $p^2/\Pi$. The mixed off-diagonal blocks have a common leading coefficient $l/\Pi^{3/2}$ multiplying

\[
\mathsf U=\chi^2\bar\nu^1-\chi^1\bar\nu^2,
\qquad
\mathsf V=\nu^2\chi^{1T}E-\nu^1\chi^{2T}E,
\]

where the exact thermal residues imply

\[
l^2=\frac{p^2k}{2\sqrt2}.
\tag{6}
\]

For several spectator colors the corresponding products are summed over that color. The zero-mode convention and the complete finite axis expressions underlying (4)–(6) are fixed in the axis note.

## Matrix cancellation test

Direct exterior algebra in the eight generators of two core spinors and their orientation pair gives

\[
\operatorname{tr}_2\mathsf M^2=12P_{12}(\chi),
\qquad
\mathsf V\mathsf M\mathsf U
=\sqrt2F^{12}\operatorname{tr}_2\mathsf M^2,
\tag{7}
\]

where $P_{12}(\chi)=\chi^1_1\chi^1_2\chi^2_1\chi^2_2$ and
$F^{12}=(\bar\nu^1\nu^2-\bar\nu^2\nu^1)/(2\sqrt2)$. There is no factor two in an individual spinor square.

The term with minimal orientation degree in the cubic trace has two contributions. Its diagonal-block part is $3TF^{12}\operatorname{tr}C^2/2$, while the mixed-block part is $3vCu$. Equations (6)–(7) show that the latter equals the former at highest pole order. They add, giving

\[
\boxed{
\operatorname{tr}(\widehat\phi^{12})^3
=\frac{L F^{12}P_{12}(\chi_+)}{\Pi^5}
+\text{terms of lower pole order},
\qquad
L=72R^2p^2(2H-A)^4.
}
\tag{8}
\]

The same formula holds at the negative-time insertion with $F^{34}P_{34}(\chi_-)$. In particular the minimal-orientation cubic residue is not removed by a rank-one color identity. The script linked below verifies (7), the full $3\times3$ cubic trace at orientation degree two, and the coefficient in (8).

## Complete Wick hierarchy

At each insertion the profile pole weights for a triplet, doublet, and singlet scalar component are respectively $2,3/2,1$. Each scalar propagator has endpoint weights $1,1/2,0$ in those three representations. The nonzero cubic color structures are triplet–triplet–singlet, triplet–doublet–doublet, doublet–doublet–singlet, and singlet–singlet–singlet; a pure triplet cubic vanishes.

These weights give the bounds

| Scalar contraction count | Maximal pole weight per insertion | Maximal paired pole |
| --- | ---: | ---: |
| $0$ | $5$ | $\Pi^{-10}$ |
| $1$ | $4$ | $\Pi^{-8}$ |
| $2$ | $3$ | $\Pi^{-6}$ |
| $3$ | $2$ | $\Pi^{-4}$ |

For example, a one-contraction singlet gradient contains two core triplets and has weight four, but its propagator has zero endpoint weight. A two-contraction remaining triplet has profile weight two, while its contracted pair can only be triplet–singlet or doublet–doublet, both of total endpoint weight one. Thus the bounds use the actual color tensors rather than a norm estimate that would allow a forbidden pure-triplet term.

The quartic zero-mode action is regular at a generic point of the paired divisor. Consequently no lower Wick term can cancel the $\Pi^{-10}$ coefficient. Other orientation-degree terms within the classical cubic have lower pole weight as well. This establishes the highest coefficient of the full four-term leading Gaussian insertion without requiring its subleading Laurent coefficients.

## Saturation and normalization

The thermal quartic is $S_4=a_c\mathcal K+a_\nu\mathcal E$. The core shift $\xi\mapsto\xi+s t$ leaves $\mathcal K$ invariant, so the exact overlap already derived in the orientation note gives

\[
\int d^{16}\zeta\,
\mathcal K^2P_{12}(\chi_+)P_{34}(\chi_-)
=12288u^4.
\tag{9}
\]

For $N=3$, the independent orientation integral is

\[
\int d^8\nu\,e^{-a_\nu\mathcal E}F^{12}F^{34}=-a_\nu.
\]

The charged canonical cubic pair carries the phase $(-i)^6=-1$, so its unnormalized leading coefficient is

\[
\boxed{
6144\,\nu_3^2g_{\rm YM}^{-6}
a_c^2a_\nu L^2u^4.
}
\tag{10}
\]

This includes the $a_c^2/2!$ core exponential term and the orientation sign. Equivalently, using $\kappa_3=\nu_3/4$, it is the highest coefficient of the complete $\kappa_3^2d^{abc}d^{def}$ Gaussian insertion. The signs of a scalar contraction and of the required quartic-action power compensate in the saturated expansion; no additional alternating Wick sign is attached to (10).

The core partition factor is $1\,474\,560a_c^4$. For arbitrary rank the exact orientation identity is

\[
\langle F^{12}F^{34}\rangle_{a_\nu}
=-\frac{N-2}{12a_\nu},
\]

where this bracket divides by the orientation partition integral. Dividing by both common fermionic factors therefore yields

\[
\mathcal P_{N,+-}
=\frac{\nu_N^2(N-2)L^2u^4}
{2880g_{\rm YM}^6a_c^2a_\nu}.
\tag{11}
\]

On the divisor,

\[
\begin{aligned}
L^2u^4&=\frac{81}{4}A^4
\left[\frac{(1+c)(3+c)(5-c)}{1-c}\right]^4,\\
a_c&=-\frac{8\pi^2}{3g_{\rm YM}^2}(c-1)^2,\qquad
a_\nu=\frac{\pi^2A}{g_{\rm YM}^2}\frac{c}{c-1}.
\end{aligned}
\tag{12}
\]

All coupling powers cancel in (11). In the canonical scalar convention the vacuum-normalized Hermitian probe has

\[
\nu_N^2=\frac{256\pi^6N}{3(N^2-4)(N^2-1)}.
\]

Substitution proves (1). The two charged orderings in the Hermitian probe are equal under the unbroken $SU(4)_R$ transformation exchanging $Z$ and $Z^\dagger$ at fixed caloron. Their sum therefore contributes $2\mathcal P_{N,+-}$.

The common fermionic normalization, Gram factors, and collective-coordinate Jacobians do not constitute an insertion-dependent Wick cancellation. At a generic paired point where those factors are analytic and nonzero, restoring them preserves the highest pole. In particular the core factor $1+\chi^2/2$, with $\chi=\pi\rho/\beta$, becomes $(3+c)/4$ on the divisor and is nonzero at $c=i\sinh(\pi/2)$.

## Limit of the result

The free thermal partition subtraction is regular in $\Pi$ at fixed generic $\tau$, so it does not alter the highest coefficient. The screened large-center calculation is a different issue from the complex divisor calculation and is not replaced by this result. The paired axis itself is a lower-dimensional complexified moduli slice. A nonzero coefficient there does not specify a nonzero multidimensional contour residue, its rank dependence, or whether another saddle contributes to the integrated germ. The fixed-modulus semiclassical expansion also supplies no uniform continuation to $\lambda_N=\sqrt N$.

Run [caloron-wick-pole.py](caloron-wick-pole.py) to reproduce the new matrix identity and the symbolic coefficient reduction. It reuses the previously proved core overlap and orientation moment as explicit inputs rather than rerunning their derivations.
