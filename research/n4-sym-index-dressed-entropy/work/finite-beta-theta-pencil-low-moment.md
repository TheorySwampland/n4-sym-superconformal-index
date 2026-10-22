# Cyclic theta-pencil low moment

## Status

This note proves a global logarithmic-potential bound and the resulting angular Fourier-moment bound for a pencil of two holomorphic theta sections with different characters under one cyclic subgroup. The bound is uniform over the entire projective pencil and permits arbitrary root collisions and common endpoint zeros. It does not establish that a given Bethe component is such a pencil, and it does not establish a source-regulator comparison, a normal-jet bound, or a full grouped-trace estimate.

The key conclusion for degree \(N=3k\) is

\[
\sup_{[a:b]\in\mathbb P^1}
|\widehat\mu_{a,b}(\chi)|
\le C_{E,\chi}\frac{\mathcal H+\log k}{k},
\tag{1}
\]

where \(\mathcal H\) is the reduced height of the quotient torus \(E/H\), and \(\chi\) is any fixed nontrivial angular character of the original torus. Thus \(\mathcal H=o(k)\) suffices for every such moment to vanish uniformly. No inverse-congruence estimate for the relative theta character is required.

## Geometric setup

Let \(E=\mathbb C/\Lambda\) be a fixed flat complex torus of Euclidean area \(A\), and let \(L\to E\) be a degree-\(N>0\) holomorphic line bundle with a constant-curvature Hermitian metric. The normalization of the metric is immaterial. Write \(d\nu=dA/A\) for normalized area and use the positive-coordinate Laplacian \(\Delta=\partial_x^2+\partial_y^2\). For every nonzero holomorphic section \(Q\), its logarithmic norm satisfies

\[
\Delta\log\|Q\|
=2\pi\sum_{Q(z)=0}\operatorname{ord}_z(Q)\delta_z
-\frac{2\pi N}{A}.
\tag{2}
\]

All zero divisors and all measures in this note count multiplicity.

Let \(H\subset E\) be a cyclic subgroup of order \(k\ge2\), and let

\[
\Lambda_H=\{z\in\mathbb C:z\bmod\Lambda\in H\},
\qquad
[\Lambda_H:\Lambda]=k,
\qquad
\operatorname{Area}(\mathbb C/\Lambda_H)=A/k.
\tag{3}
\]

Assume nonzero sections \(Q_0,Q_1\in H^0(E,L)\) transform under a common unitary lift of the \(H\)-action by characters \(\eta_0,\eta_1\), with nontrivial relative character

\[
\psi=\eta_1/\eta_0\ne1.
\tag{4}
\]

Equivalently, their norms are \(H\)-invariant and their ratio obeys \(\phi(z+h)=\psi(h)\phi(z)\). A finite cyclic lift can be normalized to have order \(k\); the relative character, which is the only character used below, does not depend on the common normalization of that lift.

The same line bundle in this assumption is essential: a common degree without a common determinant characteristic does not define the holomorphic section pencil used in (2).

Choose an oriented reduced basis \(v_1,v_2\) for \(\Lambda_H\), so that

\[
\frac{v_2}{v_1}=\xi+i\mathcal H,
\qquad |\xi|\le\frac12,
\qquad |\xi+i\mathcal H|\ge1,
\qquad \mathcal H\ge\frac{\sqrt3}{2}.
\tag{5}
\]

Put \(r=\max(|v_1|,|v_2|)=|v_2|\). The elementary area relation gives

\[
r^2=\frac{A}{k}\left(\mathcal H+\frac{\xi^2}{\mathcal H}\right)
\le\frac{4A\mathcal H}{3k}.
\tag{6}
\]

The argument below also applies to any basis of \(\Lambda_H\), with \(r=\max(|v_1|,|v_2|)\); reduction is only used to express the answer through \(\mathcal H\).

## Uniform potential lemma

Rescale each endpoint separately so that \(\sup_E\|Q_j\|=1\). Such rescaling only reparametrizes \(\mathbb P^1\). For each projective coefficient choose a representative with

\[
Q=aQ_0+bQ_1,
\qquad \max(|a|,|b|)=1,
\qquad u=\log\|Q\|.
\tag{7}
\]

Different characters imply linear independence, so \(Q\) is never identically zero. In particular, \(u\) is locally integrable even at a multiple zero. The triangle inequality gives \(u\le U:=\log2\).

Define the available phase separation by

\[
\delta=\max_{j=1,2}|1-\psi(v_j\bmod\Lambda)|.
\tag{8}
\]

Since \(v_1,v_2\) generate \(\Lambda_H\), their images generate \(H\). Nontriviality of \(\psi\) therefore gives \(\delta>0\). Its values are roots of unity of order dividing \(k\), whence

\[
\delta\ge2\sin(\pi/k)\ge4/k.
\tag{9}
\]

The lemma is the explicit estimate

\[
\int_E(U-u)\,d\nu
\le9\log\frac4\delta+\frac{81\pi N r^2}{4A}
\le9\log k+27\pi\frac Nk\mathcal H.
\tag{10}
\]

Consequently,

\[
\int_E|u|\,d\nu
\le\log2+9\log k+27\pi\frac Nk\mathcal H.
\tag{11}
\]

The constants are deliberately unoptimized. The estimate uses only two characters, the quotient lattice geometry, and curvature.

### Nearby noncancellation

Suppose first \(|a|=1\); interchange endpoints when \(|b|=1\). Let \(p\) be a point where \(\|Q_0(p)\|=1\). Norm invariance makes every point of \(p+\Lambda_H\) a peak of the lifted norm on \(\mathbb C\). Every \(z\in\mathbb C\) lies within

\[
\frac{|v_1|+|v_2|}{2}\le r
\tag{12}
\]

of some such peak \(p_z\), by reducing \(z-p\) into the centered fundamental parallelogram.

Choose \(v\in\{v_1,v_2\}\) that realizes (8). After identifying the fibers at \(p_z\) and \(p_z+v\) by the common unitary lift, the two pencil values have the forms

\[
A_0+B_0,
\qquad A_0+\psi(v)B_0,
\qquad |A_0|=1.
\tag{13}
\]

The elementary identity

\[
\psi(v)(A_0+B_0)-(A_0+\psi(v)B_0)
=(\psi(v)-1)A_0
\tag{14}
\]

implies that one of these two norms is at least \(\delta/2\). If the dominant endpoint is \(Q_1\), the analogous identity isolates \(B_0\) and gives the same conclusion. Therefore, for every \(z\), there is a point \(a_z\) with

\[
|a_z-z|\le2r,
\qquad
u(a_z)\ge-\ell,
\qquad
\ell=\log(2/\delta)\ge0.
\tag{15}
\]

This is the only noncancellation input. It is global in the pencil parameter and uses neither simple roots nor a contact-radius cutoff.

### Submean and averaging

Pull \(u\) back to the universal cover; the metric norm is \(\Lambda\)-periodic. Equation (2) implies that, for every \(a\in\mathbb C\),

\[
w_a(z)=u(z)+\frac{\pi N}{2A}|z-a|^2
\tag{16}
\]

is subharmonic. Its disk-area submean inequality yields

\[
\frac1{\pi R^2}\int_{B(a,R)}u\,dA
\ge u(a)-\frac{\pi NR^2}{4A}.
\tag{17}
\]

Set \(f=U-u\ge0\). Since \(B(z,r)\subset B(a_z,3r)\), equations (15)–(17) give

\[
\int_{B(z,r)}f\,dA
\le9\pi r^2
\left(U+\ell+\frac{9\pi Nr^2}{4A}\right).
\tag{18}
\]

Integrate (18) over \(z\) in a fundamental domain of \(\Lambda\). Periodicity and Fubini give the exact convolution identity

\[
\int_E\int_{B(z,r)}f(w)\,dA(w)\,dA(z)
=\pi r^2\int_E f\,dA.
\tag{19}
\]

Equations (18)–(19) prove the first inequality of (10); (6) and (9) prove the second. These calculations are on the universal cover, so no injectivity-radius restriction on \(r\) is needed. The possible dependence of \(a_z\) on \(z\) causes no measurable-selection issue: the resulting bound (18) has a right side independent of that choice.

Finally, \(|u|\le U-u+U\) proves (11).

## Angular Fourier consequence

Let \(\chi\ne1\) be an angular character of the original flat torus, with \(\Delta\chi=-\lambda_\chi\chi\). For the normalized zero measure

\[
\mu_Q=\frac1N\sum_{Q(z)=0}\operatorname{ord}_z(Q)\delta_z,
\qquad
\widehat\mu_Q(\chi)=\int_E\overline\chi\,d\mu_Q,
\tag{20}
\]

Poincaré–Lelong and distributional integration by parts give the exact identity

\[
\widehat\mu_Q(\chi)
=-\frac{A\lambda_\chi}{2\pi N}
\int_Eu\overline\chi\,d\nu
=\frac{A\lambda_\chi}{2\pi N}
\int_E(U-u)\overline\chi\,d\nu.
\tag{21}
\]

Thus (10) implies

\[
\boxed{
\sup_{[a:b]\in\mathbb P^1}
|\widehat\mu_{a,b}(\chi)|
\le
\frac{A\lambda_\chi}{2\pi N}
\left(9\log k+27\pi\frac Nk\mathcal H\right).
}
\tag{22}
\]

When \(N=3k\), the bracket is \(9\log k+81\pi\mathcal H\), proving (1).

In the original coordinates \(z=X+Y\tau\), \(X,Y\in\mathbb R/\mathbb Z\), one has \(A=\operatorname{Im}\tau\),

\[
\chi_{p,q}(z)=e^{2\pi i(pX+qY)},
\qquad
\lambda_{p,q}=\frac{4\pi^2|p\tau-q|^2}{A^2}.
\tag{23}
\]

These are ordinary two-dimensional angular Fourier coefficients. No coefficient in a holomorphic \(q\)-series is being identified with (20). In particular, for the positive source character \(\chi_0=\chi_{1,0}\), the constant in (22) depends only on the fixed original torus, while the quotient modulus is allowed to vary.

## Exact character selection

There is also an exact vanishing statement, independent of quotient height. Let \(h\) generate \(H\), and write

\[
\psi(h)=e^{2\pi in/k},
\qquad
\chi(h)=e^{2\pi ic/k},
\qquad
d=\gcd(n,k).
\tag{24}
\]

The kernel of \(\psi\) has order \(d\). Under that kernel both endpoints transform by the same scalar, so every pencil divisor is invariant. Therefore

\[
d\nmid c
\quad\Longrightarrow\quad
\widehat\mu_{a,b}(\chi)=0
\quad\hbox{for every }[a:b].
\tag{25}
\]

For the specific subgroup \(H=\langle(\tau+s)/k\rangle\), the residue of \(\chi_{p,q}\) is \(c=ps+q\pmod k\).

When the divisibility condition holds, (22) remains uniform even if the solution of \(jn\equiv c\pmod k\) is small, large, or close to a rational resonance. No assumption about independent modes or small character order enters the proof.

## Exact orbit identity and its limitation

For comparison with a direct Jensen/Fourier route, set \(\phi=Q_1/Q_0\), let \(m=k/\gcd(n,k)\) be the order of \(\psi\), and use finite nonzero pencil parameter \(\varepsilon\). Away from the endpoint zeros, the exact orbit average is

\[
\frac1k\sum_{h\in H}\log|1+\varepsilon\phi(z+h)|
=\frac1m\log\left|1-(-\varepsilon\phi(z))^m\right|.
\tag{26}
\]

Both sides extend as locally integrable functions, so the equality also holds distributionally. If \(\chi|_H\ne1\), the endpoint term in Poincaré–Lelong vanishes, giving

\[
\widehat\mu_{1,\varepsilon}(\chi)
=-\frac{A\lambda_\chi}{2\pi N}
\int_E\log|1+\varepsilon\phi|\overline\chi\,d\nu.
\tag{27}
\]

The pointwise right side of (26) can tend to minus infinity at an interior pencil zero. Thus replacing it by a uniform pointwise harmonic-series bound at \(|\varepsilon\phi|=1\) is invalid. The nearby noncancellation argument controls its spatial integral through holomorphic subharmonicity and bypasses that singularity. This is why the proof does not require root separation.

## Use in the cyclic source problem

For a reduced quotient height represented by

\[
\mathcal H=\frac{k\operatorname{Im}\tau}{R},
\tag{28}
\]

the bound reads

\[
\sup_{\varepsilon\in\mathbb P^1}
|\widehat\mu_\varepsilon(\chi_0)|
\le C_{E,\chi_0}
\left(\frac{\log k}{k}+\frac1R\right).
\tag{29}
\]

The actual geometry in [the cyclic soft-set construction](finite-beta-cyclic-sublinear-soft-set.md), equations (2)–(3), has exactly this reduced height. Indeed,

\[
\Lambda_H=\mathbb Z+\mathbb Z\frac{\tau+s}{k},
\qquad
k\Lambda_H
=\{m\tau+r:r\equiv ms\pmod k\}.
\tag{30}
\]

Its selected shortest primitive vector \(w=m\tau+r\) therefore gives the shortest quotient vector \(\omega=w/k\). Complete \(\omega\) to an oriented basis \((\omega,v_2)\) and subtract an integer multiple of \(\omega\) from \(v_2\) so that \(\operatorname{Re}(v_2/\omega)\in[-1/2,1/2]\). Shortestness gives \(|v_2/\omega|\ge1\), while the area relation gives

\[
\operatorname{Im}\frac{v_2}{\omega}
=\frac{A/k}{|w/k|^2}
=\frac{kA}{R}=H\ge\frac{\sqrt3}{2}.
\tag{31}
\]

Thus the \(H\) used there equals \(\mathcal H\) in this note, including the actual remaining wall with \(5\mid m\). Ties between shortest vectors or boundary choices for the real part do not alter the estimate.

Consequently any remaining family with \(R\to\infty\), including \(R>\exp(c\sqrt{\log k})\), has a uniform vanishing positive-source moment. If the completed zero-regulator source has nonpositive Fourier coefficients except at \(\pm\chi_0\), this controls its positive quadratic contribution by \(o(N^2)\) along the whole pencil. The identification of the actual Bethe pencil, the source regularization error, diagonal/contact terms, and proper normal residue estimates must still be supplied separately.

For another application, the hypothesis needed in (28) is that the indicated height is a reduced height, or an upper bound for a reduced height up to an absolute factor. A nonreduced modular expression cannot be substituted without checking its relation to the quotient basis in (5); equations (30)–(31) perform that check for the actual cyclic geometry.

## Boundary of the result

* Different characters are required for this proof. If the two sections have the same character, the \(1/k\) noncancellation estimate need not hold; the pencil may even contain the zero section if the endpoints are proportional.
* The result is uniform for every fixed angular mode on the original torus. A mode whose Laplace eigenvalue grows with \(k\) requires its growth to be included in (22).
* The estimate does not yield vanishing from \(\mathcal H\asymp k\). No claim of a converse is made.
* Common endpoint zeros and arbitrary collisions elsewhere are allowed. They affect the positive Dirac masses in (2), never its lower curvature bound.
* The degree-to-order ratio \(N/k=3\) is used only in the final simplification. Equation (22) is the general two-character estimate whenever the stated line-bundle action exists.

All arguments in this note are internal derivations from the displayed assumptions. No numerical check or external theorem beyond the elementary submean inequality and Poincaré–Lelong identity is used.
