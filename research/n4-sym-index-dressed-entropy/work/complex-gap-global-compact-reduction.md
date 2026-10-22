# Compact reduction of the principal higher target

Date: 2026-10-22. The joint collision estimates reduce the two remaining principal marked monodromy targets to a finite set of isolated interior parameter pairs. In particular, the previously unresolved escape \(m\to\infty,\ |h/m|\to\infty\) is excluded by the exact short-period phase and the reciprocal long-period growth theorem.

This is a finite necessary-candidate result. It does not establish that the candidate set is empty, locate its members, certify a numerical search box, or establish the additional moment and contour conditions required for a physical solution. It also does not count all logarithmic lifts of the endpoint parameter.

## Parameter and target

Use
$$
\mathcal D=\mathbb C\setminus\bigl((-\infty,0]\cup[1,\infty)\bigr),
\qquad
m=\left(\frac{1-q}{1+q}\right)^2,\qquad
\kappa=\frac1{4\pi^2}.
$$
The principal \(q\)-domain maps biholomorphically to \(\mathcal D\). The remaining characters are
$$
\chi_1=(3,1,3),\qquad \chi_2=(3,1,2).
$$
Their necessary determinant equations are
$$
D_{\rm r}^2=D_{\rm c}^2,\qquad
hD_{\rm c}^2=-\kappa,
\tag{1}
$$
with the appropriate unsquared marked condition selecting the character.

The [canonical-extension argument](complex-gap-canonical-extension.md) proves irreducibility at \(h\ne0\) and injectivity of the character differential at either target. Hence target pairs are isolated wherever the four poles are distinct. For a fixed endpoint parameter, each specified character has at most one nonzero \(h\).

## Three collision exclusion

The [joint zero-and-one theorem](complex-gap-joint-collision-exclusion.md) supplies constants \(\delta_0,\delta_1>0\) such that no principal higher target, for any \(h\), satisfies
$$
0<|m|<\delta_0
\quad\text{or}\quad
0<|1-m|<\delta_1.
\tag{2}
$$

At infinity, write \(s=1/m\), \(\lambda=h/m=k^2\). The [short-pair phase theorem](complex-gap-infinite-modulus-phase.md) gives, uniformly in small \(s\) and every direction of large \(k\),
$$
S_{\rm loc}
=\frac{\cos(2\mathsf K(s)k)}{\pi}
+O\left(\frac{e^{|\operatorname{Im}(2\mathsf K(s)k)|}}{|k|}\right).
$$
The exact marked values \(S_{\rm loc}\in\{0,\pm i/(2\pi)\}\) force
$$
|\operatorname{Im}(2\mathsf K(s)k)|\le\log4
$$
for large \(k\). After choosing its sign, \(p=\sqrt{\lambda+1/4}\) lies in a fixed small right sector.

The [uniform reciprocal long-period theorem](complex-gap-infinite-modulus-uniform-growth.md) then gives
$$
D_{\rm r}
=-\frac{e^{p\ell}}{2\pi p\sqrt\mu}
\left(1+O(|p|^{-1})\right),
\tag{3}
$$
where
$$
\mu=-m,\qquad
\Log\mu=\Log m-i\sigma\pi,\qquad
\sigma=\operatorname{sgn}\operatorname{Im}m,
$$
$$
\ell=2\mathsf K(1-1/m)-2i\sigma\mathsf K(1/m).
\tag{4}
$$
The exact period is retained in the exponential. Its argument tends uniformly to zero and its real part grows like \(\log|m|\). Thus \(|hD_{\rm r}^2|\) grows exponentially in the large-\(|\lambda|\) sector, contradicting its target value \(\kappa\).

The complementary regime of bounded \(\lambda\) was excluded by [the finite natural-scale long match](complex-gap-infinite-modulus-long-match.md). Combining the two regimes gives \(M_\infty<\infty\) such that no principal higher target has
$$
|m|\ge M_\infty
\tag{5}
$$
for any complex \(h\).

## Finite slit lip

After (2) and (5), the modulus is restricted to a bounded closed region avoiding the collision points. This region can still meet finite slit lips.

The [finite-lip continuation result](complex-gap-negative-modulus-boundary-spectrum.md) extends the canonical connection and target map holomorphically to each local lip germ, with its continued marking. Elliptic period transversality and the uniform Bessel estimate also extend there. Consequently, near every finite noncollision lip point, sufficiently large \(|h|\) is excluded uniformly.

A target on such a lip is isolated in its local complex parameter chart. Its existence does not allow an accumulating sequence of distinct interior targets approaching it. The known infinite sequence of slit-boundary targets tends to \(m=0\); it is consistent with this local statement and lies outside the principal interior domain.

## Finiteness theorem

**Theorem.** The union of the two principal higher-target sets in \(\mathcal D\times\mathbb C\) is finite.

Suppose there were infinitely many distinct target pairs. By (2) and (5), their moduli have a subsequence converging to a finite noncollision point of the closed slit domain. Choose a side if the limit lies on a slit. The compact-modulus Bessel bound, or its local finite-lip version, bounds the corresponding \(h\)'s. Passing to another subsequence gives a limit \((m_*,h_*)\).

The value \(h_*=0\) is impossible: the canonical determinant functions are holomorphic in the selected local chart and the target equation \(hD_{\rm c}^2=-\kappa\ne0\) persists in the limit. Thus the limit is an irreducible target in an ordinary local marked chart. Injectivity of the character differential makes it isolated, contradicting convergence of distinct target pairs.

It follows in particular that the interior target set is contained in some compact subset of \(\mathcal D\times\mathbb C^*\). Finite boundary targets can be surrounded by small neighborhoods containing no other targets; removing those neighborhoods gives positive separation from the slit for the remaining interior candidates. No explicit distance, modulus bound, or spectral bound is evaluated here.

## Remaining marked class

The [global short-match phase theorem](complex-gap-short-match-phase-exclusion.md) excludes \(\chi_1\) throughout \(\operatorname{Im}m>0\) and \(\chi_2\) throughout \(\operatorname{Im}m<0\). It uses an actual Dirichlet matching column to constrain the spectral parameter and the arguments of the two canonical Fredholm products. Both classes on \(0<m<1\) were already excluded.

Consequently the only possible members of the finite interior set have the nonzero direct short-pair assignment:

| Modulus side | Remaining character | Direct short-pair value |
|---|---|---|
| \(\operatorname{Im}m>0\) | \(\chi_2=(3,1,2)\) | \(\pm i/(2\pi)\) |
| \(\operatorname{Im}m<0\) | \(\chi_1=(3,1,3)\) | \(\pm i/(2\pi)\) |

The zero-class Dirichlet energy identity does not apply to these nonzero endpoint data.

The [finite-part boundary reduction](complex-gap-nonzero-short-boundary-form.md) retains an explicit contribution proportional to \(\operatorname{Re}(A+D+2\varepsilon)\), where \(A,D\) are the actual endpoint finite parts and \(\varepsilon=D_{\rm r}/D_{\rm c}\in\{1,-1\}\). The target amplitude fixes the overall normalization but supplies no established sign or vanishing of this contribution. Its control is the remaining gap in that energy route.

## Remaining task

The remaining question is the emptiness of a finite set of isolated principal marked candidates. The present argument provides a qualitative compact reduction and excludes every asymptotic escape; it does not supply an effective certified enumeration. A subsequent finite-domain root analysis must retain the unsquared marking condition, and any monodromy matches must still be tested against the original moment and contour requirements.
