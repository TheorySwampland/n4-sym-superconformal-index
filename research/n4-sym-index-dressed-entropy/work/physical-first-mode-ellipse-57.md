# Physical first-mode ellipse and correlated source image

Date: 2026-10-27. Batch 57, baseline `35a9ac0`. The exploration entry and current report were read. This note gives exact complex-image constraints for the original balanced four-phase source, uniformly for \(1\le c\le13/10\). It complements the [full chiral image theorem](physical-first-mode-image-hull-57.md). A small discovery record is separated from the analytic statements; no old certificate is rerun and no exceptional-region index-pressure bound is claimed.

## Reciprocal ellipse

Keep

\[
P=e^{-c/17},\quad Q=P^{50},\quad X=e^{-c},\quad R=X^3=PQ,
\]
\[
p=Pe^{i\alpha},\quad x_j=Xe^{i\beta_j},\quad
z=x_1x_2x_3=Re^{i\sigma},\quad q=z/p,\quad
A=\prod_{j=1}^3(1-x_j),\quad D=(1-p)(1-q),\quad h=1-f_1=A/D.
\tag{1}
\]

The \(q\) phase is always \(\sigma-\alpha\). At fixed chiral phases, let \(s=\sigma/2\), \(\psi=\alpha-s\), and

\[
a=P+Q,\quad b=P-Q,\quad
c_x=(1+R)\cos s,\quad c_y=-(1-R)\sin s,\quad
\kappa=\sqrt{(1-P^2)(1-Q^2)}.
\tag{2}
\]

Then the complete \(p\)-phase dependence is the ellipse

\[
\boxed{\displaystyle
e^{-is}D=c_x-a\cos\psi+i(c_y-b\sin\psi).
}
\tag{3}
\]

Its origin is strictly exterior, since

\[
\frac{c_x^2}{a^2}+\frac{c_y^2}{b^2}
=1+\kappa^2\left(\frac{\cos^2s}{a^2}+\frac{\sin^2s}{b^2}\right)>1.
\tag{4}
\]

No denominator vanishes. With \(W=e^{-is}A\), the exact first-mode image is therefore the following reciprocal-ellipse curve, with \(h\ne0\):

\[
\boxed{\displaystyle
b^2\{\operatorname{Re}(W\bar h)-c_x|h|^2\}^2
+a^2\{\operatorname{Im}(W\bar h)-c_y|h|^2\}^2
=a^2b^2|h|^4.
}
\tag{5}
\]

Every nonzero point satisfying (5) comes from a physical \(\alpha\) with the same chiral phases. Equation (5) is a quartic real relation between \(\operatorname{Re}f_1\) and \(\operatorname{Im}f_1\). The point \(h=0\), introduced by clearing denominators, is excluded. This is the image of the phase circle, not an assertion that the enclosed region is attained at fixed chirals.

## Sharp angular projection

All principal denominator arguments are in \((-\pi/2,\pi/2)\). Indeed, \(P<19/20\), \(Q<1/16\) imply \(P^2+Q^2<1\), hence \(\arcsin P+\arcsin Q<\pi/2\). Define

\[
d_\sigma=\arg(1-z),\qquad
\gamma_\sigma=\arccos\frac{\kappa}{|1-z|}.
\tag{6}
\]

The arccosine is real because \(|1-z|\ge1-R>\kappa\). The two rays from the origin tangent to (3) give the exact interval

\[
\boxed{\displaystyle
\{\arg D:\alpha\in\mathbb T\}
=[d_\sigma-\gamma_\sigma,d_\sigma+\gamma_\sigma].
}
\tag{7}
\]

One direct proof uses the quadratic discriminant from [the first-mode phase geometry](physical-first-mode-phase-geometry-56.md). A line in direction \(\delta\) is tangent to the denominator ellipse precisely when

\[
\{\operatorname{Re}[(1-z)e^{-i\delta}]\}^2=\kappa^2.
\tag{8}
\]

The right-half-plane branch selects the positive square root, yielding (7). Both endpoints occur at genuine physical \(p\) phases. Also \(\kappa>R\), so these endpoints remain strictly inside the principal right half-plane.

At fixed \(\sigma\), let \(\phi_-(\sigma)\le\phi_+(\sigma)\) be the exact extrema of \(\arg A\). The [fixed-product theorem](physical-first-mode-chiral-argument-56.md) obtains them among the three equal-phase lifts \(\chi_k=(\sigma+2\pi k)/3\). The numerator flavor phases and the \(p\) phase vary independently after fixing \(\sigma\). Their complete difference interval is therefore

\[
\boxed{\displaystyle
\{\arg(1-f_1):\text{fixed }\sigma\}
=[\phi_--d_\sigma-\gamma_\sigma,\,
  \phi_+-d_\sigma+\gamma_\sigma].
}
\tag{9}
\]

No argument wraps across the negative real cut: the larger elementary sector \(3\arcsin X+\arcsin P+\arcsin Q<\pi\) already prevents this.

Consequently the sharp global sector half-angle has the exact one-variable variational formula

\[
\boxed{\displaystyle
\Gamma(c)=\max_{\chi\in[-\pi,\pi]}
\left[
3\arg(1-Xe^{i\chi})
-\arg(1-X^3e^{3i\chi})
+\arccos\frac{\kappa}{|1-X^3e^{3i\chi}|}
\right].
}
\tag{10}
\]

Every endpoint used in (10) is attained on the full physical phase torus; conjugation gives the opposite endpoint. This is a sharp projection of the complex image, not a replacement of the entire image by an equal-flavor slice. In particular, on \(\operatorname{Re}f_1>1\),

\[
|\operatorname{Im}f_1|
\ge\tan\{\pi-\Gamma(c)\}\,(\operatorname{Re}f_1-1).
\tag{11}
\]

The exact image theorem also gives a uniform positive distance from the real unstable ray \([1,\infty)\). Such separation is useful when selecting a complex first-mode contour, but it does not by itself prove confinement.

## Exact correlation with the higher source

Fix \((\alpha,\sigma)\), choose \(r=e^{i\sigma/3}\), and write \(x_j=Xru_j\), where \(|u_j|=1\) and \(u_1u_2u_3=1\). Put \(S=u_1+u_2+u_3\). The exact image theorem identifies its filled deltoid by

\[
|S|^4-8\operatorname{Re}(S^3)+18|S|^2-27\le0.
\tag{12}
\]

The first-mode numerator is the invertible real-affine map

\[
A=1-z-XrS+X^2r^2\bar S.
\tag{13}
\]

Thus a proposed \(f_1\), together with the two retained phases \((\alpha,\sigma)\), determines the full chiral invariant:

\[
\boxed{\displaystyle
Y=1-z-(1-f_1)D,\qquad
S=\frac{X\bar r\,Y+X^2r^2\bar Y}{X^2(1-X^2)}.
}
\tag{14}
\]

Membership in (12) is necessary and sufficient for that \(f_1\) to arise from the original flavor phases. A different cube-root lift merely rotates \(S\) and leaves the physical source unchanged.

Let \(T_m=\sum_ju_j^m\). Newton's identity gives the exact recurrence

\[
T_0=3,\qquad T_1=S,\qquad T_2=S^2-2\bar S,\qquad
T_m=ST_{m-1}-\bar S\,T_{m-2}+T_{m-3}\quad(m\ge3).
\tag{15}
\]

Every higher physical source is consequently

\[
\boxed{\displaystyle
f_m=
1-\frac{1-z^m-X^mr^mT_m+X^{2m}r^{2m}\overline{T_m}}
{(1-p^m)(1-q^m)}.
}
\tag{16}
\]

Equations (12), (14), and (16) retain the correlation between an exceptional first mode and its complete bath. For example, at fixed \((\alpha,\sigma)\), the condition \(\operatorname{Re}f_1\ge t\) is a half-plane cut of the deltoid, while \(\operatorname{Re}f_2\) is an explicit real quadratic on that same cut. It can be bounded there without replacing the bath by unrelated phase maxima. A large-order computation would still need the existing uniform geometric source tail; none is performed here.

## Discovery and implication

The [discovery driver](physical-first-mode-image-discovery-57.py) uses 20,000 deterministic random samples of all four original phases at \(c=1\), followed by small local searches. It records actual balanced values in [the saved output](physical-first-mode-image-discovery-57.json). All values in this paragraph are numerical discovery, not interval or asymptotic bounds.

For comparison with the pure first-mode model, the formal gapped action is

\[
\mathcal S(f)=\frac{g-1-\log g}{2},\qquad
g=f+\sqrt f\,\sqrt{f-1},
\tag{17}
\]

using the branch connected to real \(f>1\). Contour incidence and the complete bath are not established by evaluating this expression.

| Actual phase representative \((\alpha;\beta_1=\beta_2=\beta_3)\) | \(f_1\) | Formal \(\operatorname{Re}\mathcal S\) | Largest sampled \(\operatorname{Re}f_m\), \(2\le m\le100\) |
| --- | --- | ---: | --- |
| \((-0.10507053;\ 1.69640747)\) | \(6.63415317+10.49663218i\) | \(4.28067325\) | \(0.18001821\), at \(m=22\) |
| \((-1.32930989;\ 0.72140749)\) | \(1.1+0.33906772i\) | \(-0.00265068\) | \(0.57004824\), at \(m=2\) |
| \((0.78036015;\ -0.98671205)\) | \(1.5-0.63180254i\) | \(0.19973757\) | \(0.57878180\), at \(m=2\) |
| \((-0.53043667;\ 1.13351451)\) | \(2+0.98880078i\) | \(0.52923797\) | \(0.53887512\), at \(m=2\) |

The full four-phase searches converged close to equal-flavor representatives; this is not used as a theorem about the nonconvex action. At the first point, the actual second mode is approximately \(-3.11094+4.87771i\), so discarding the bath is a substantial change even though its positive real maximum is small. The exact recurrence (16) provides the interface for retaining this correlation.

A scalar numerical maximization of the proved formula (10) gives \(\Gamma(1)\approx2.40157737\), compared with the elementary bound \(2.41416244\). This modest improvement does not place the image outside the formal positive-action region.

The new [fixed-charge gravitational comparison](gravitational-canonical-pressure-57.md) strengthens the necessary exceptional-region \(L^2\) rate to \(0.3005037826\ldots>3/10\). The last and first formal-action values above exceed that number, so a geometric argument based only on avoiding the real supercritical ray cannot simply assume the physical image is pure-model confined. Conversely, these formal values do not prove any actual-index lower rate. The remaining task is a signed estimate with the physical bath and contour retained.
