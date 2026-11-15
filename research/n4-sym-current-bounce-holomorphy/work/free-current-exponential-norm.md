# Exponential norm of the free current commutator

For fixed smooth compact spacetime smearings of the actual free \(\mathcal N=4\) R-current, the centered commutator has a vacuum exponential-moment window of order \(N^2\). Its logarithmic moment generating function is bounded by a constant times \(s^2/(N^2-1)\) throughout a fixed fraction of that window. The estimate is a continuum result: the scalar infrared region is integrable, and spacetime smearing controls the pair-creation ultraviolet kernel.

This establishes the large-source scaling needed by an entropy estimate in the free current theory. It does not extend the bound to interacting coupling, to point currents without smearing, or to the transported winding source. The free point is outside the proposition's strong-coupling tail.

## Current and color normalization

Let \(d=N^2-1\). For real \(f,g\in C_c^\infty(\mathbb R^4)\), smear the normalized spatial current, with its generator and normalization fixed by the problem:

\[
A_N=j_1(f),\qquad B_N=j_1(g),
\qquad C_J=\frac{3d}{8\pi^4}.
\]

At zero coupling the current is a sum of independent adjoint-color bilinears. Absorb the fixed charge and \(C_J/d\) factors into the one-color operators \(A_a,B_a\), so

\[
A_N=d^{-1/2}\sum_{a=1}^d A_a,
\qquad B_N=d^{-1/2}\sum_{a=1}^d B_a.
\tag{1}
\]

Each operator contains the finite set of charged complex-scalar and Weyl components of the selected R-current. Different-color bilinears commute, including the even fermion bilinears. Thus

\[
Y_N:=-i[A_N,B_N]-\omega_0(-i[A_N,B_N])\mathbf1
=\frac1d\sum_{a=1}^d y_a,
\tag{2}
\]

where \(y_a=-i[A_a,B_a]-\omega_0(-i[A_a,B_a])\) are identical centered quadratic operators. The standard free adjoint vacuum factorizes in color, giving the exact identity

\[
\omega_0(e^{sY_N})
=\left[\omega_{0,1}(e^{(s/d)y})\right]^d.
\tag{3}
\]

All final observables in (1)–(3) are color-singlet current operators. The factorization is a computation in the standard free vacuum; no factorization of the thermal Gibbs state or of a reduced gauge-theory density matrix is assumed.

## Scalar one-particle kernel

Use the massless one-particle space \(L^2(\mathbb R^3,d^3p)\), with particle and antiparticle copies and \(\omega_p=|\mathbf p|\). Up to fixed Fourier conventions and charge factors, a scalar current smearing has number-preserving kernel

\[
h_f(\mathbf p,\mathbf q)
=\frac{p_1+q_1}{2\sqrt{\omega_p\omega_q}}
\widehat f(\omega_p-\omega_q,\mathbf q-\mathbf p),
\tag{4}
\]

and particle-antiparticle pair kernel

\[
k_f(\mathbf p,\mathbf q)
=\frac{p_1-q_1}{2\sqrt{\omega_p\omega_q}}
\widehat f(\omega_p+\omega_q,-\mathbf p-\mathbf q).
\tag{5}
\]

The signs depend on whether the displayed matrix entry is a particle or antiparticle entry; the estimates below apply to every entry. Finite species and polarization matrices only change fixed constants.

Since \(\widehat f\) is Schwartz, the number-preserving kernel is bounded on the one-particle Hilbert space. The massless infrared singularity does not invalidate this statement:

* If \(p,q\geq1\) and \(p/2\leq q\leq2p\), then \((p+q)/\sqrt{pq}\) is bounded. The decay \(|\widehat f|\leq C_L(1+|\mathbf p-\mathbf q|)^{-L}\), with \(L>3\), gives the two Schur bounds.
* If one momentum is at most one, the corresponding block is Hilbert–Schmidt. The square of the prefactor is bounded by a constant times \((p+q)^2/(pq)\); the radial measure contributes \(p^2q^2\,dp\,dq\). The small-momentum behavior is integrable. When the other momentum is large, the difference momentum supplies arbitrary Schwartz decay.
* If both momenta are large and noncomparable, take \(p\geq2q\) by symmetry. The squared kernel is bounded by \(C_L(p/q)p^{-2L}\). Its radial Hilbert–Schmidt integral is bounded by \(C_L\int_2^\infty p^{5-2L}dp\), finite for \(L>3\).

Thus

\[
\|h_f\|<\infty.
\tag{6}
\]

For the pair kernel, the energy sum controls both momenta even when their spatial sum cancels:

\[
|k_f(\mathbf p,\mathbf q)|
\leq C_L\frac{p+q}{\sqrt{pq}}(1+p+q)^{-L}.
\]

After angular integration, its squared norm is bounded by

\[
C_L\int_0^\infty\!dp\int_0^\infty\!dq\,
pq(p+q)^2(1+p+q)^{-2L}
=C'_L\int_0^\infty R^5(1+R)^{-2L}dR.
\tag{7}
\]

This is finite for \(L>3\), including at \(R=0\). Hence \(k_f\) is Hilbert–Schmidt without a mass regulator. Time smearing is important here: it supplies decay in the sum of the two positive energies.

## Fermion kernel and quadratic closure

For a Weyl current, the normalized spinor bilinears in the one-particle kernels are bounded angular matrices. The number-preserving kernel obeys the same Schur estimate, and the pair kernel is Hilbert–Schmidt by energy-sum decay. No scalar-type \(1/\sqrt{pq}\) infrared estimate is needed.

After collecting particle, antiparticle, and flavor components, each color current smearing is a sum of bosonic and fermionic normally ordered quadratic operators of the form

\[
Q(h,k)=d\Gamma(h)
+\frac12\left(a^\dagger k a^\dagger+a\bar k a\right),
\tag{8}
\]

with \(h=h^\dagger\) bounded and \(k\) Hilbert–Schmidt, symmetric in the bosonic case and antisymmetric in the fermionic case. Their commutator remains in this class. Centering removes the finite scalar contraction in the commutator.

The CCR/CAR product rules give the conservative norm bounds

\[
\|h_y\|
\leq2\|h_f\|\|h_g\|+2\|k_f\|_2\|k_g\|_2,
\]

\[
\|k_y\|_2
\leq2\|h_f\|\|k_g\|_2
+2\|h_g\|\|k_f\|_2.
\tag{9}
\]

The species sum is finite. In particular, the one-color centered commutator \(y\) has a finite constant \(C_y\), obtained by summing \(\|h_y\|+\|k_y\|_2\) over its bosonic and fermionic sectors. It depends on the fixed smearings and current convention but not on color number or an ultraviolet cutoff.

## Analytic-vector estimate

On the subspace with total particle number at most \(n\), the standard creation and annihilation estimates imply

\[
\|y\psi_{\leq n}\|
\leq C_y(n+2)\|\psi_{\leq n}\|.
\tag{10}
\]

For example, the bosonic pair creation term has norm at most \(\tfrac12\sqrt{(n+1)(n+2)}\|k\|_2\), while the pair annihilation term is bounded by \(\tfrac12\sqrt{n(n-1)}\|k\|_2\). The fermionic estimates are no worse. The number-preserving term contributes at most \(n\|h\|\). Summing finitely many sectors proves (10).

Starting from the vacuum, \(y^k\Omega\) has particle number at most \(2k\). Iteration gives

\[
\boxed{\|y^k\Omega\|\leq(2C_y)^k k!.}
\tag{11}
\]

The same reasoning starting in any finite-particle sector supplies a dense set of analytic vectors. The symmetric centered quadratic operator is therefore essentially self-adjoint there, and the vacuum exponential series agrees with its spectral exponential in a nonzero neighborhood. This is the elementary bounded-one-particle case of the quadratic-Fock framework discussed in [Dereziński, Bosonic quadratic Hamiltonians](https://arxiv.org/abs/1608.03289); (10)–(11) give the estimate used here directly.

Since \(\omega_{0,1}(y)=0\), the moment series and (11) imply

\[
\left|\omega_{0,1}(e^{ty})-1\right|
\leq\sum_{k\geq2}(2C_y|t|)^k
=\frac{4C_y^2t^2}{1-2C_y|t|}.
\tag{12}
\]

For real \(t\), the expectation is positive, and \(\log x\leq x-1\) gives

\[
\boxed{
\log\omega_{0,1}(e^{ty})
\leq8C_y^2t^2,
\qquad |t|\leq\frac1{4C_y}.}
\tag{13}
\]

If \(C_y=0\), the centered commutator is zero and the statements are trivial. This is a local quadratic bound on the logarithmic moment generating function, not a claim of a globally Gaussian distribution.

## Rank-scaled exponential window

Applying (13) to the exact color identity (3) proves

\[
\boxed{
\log\omega_0(e^{sY_N})
\leq\frac{8C_y^2}{N^2-1}s^2,
\qquad
|s|\leq\frac{N^2-1}{4C_y}.}
\tag{14}
\]

The source window grows as \(N^2\), while the variance scale is \(N^{-2}\). Both signs of the source are covered. Equation (14) is stronger than fixed-order Wick scaling because it controls the full sum at source of order \(N^2\).

For a regulated local comparison state \(\rho\) and the vacuum restriction \(\sigma\), the entropy variational inequality and Golden–Thompson give

\[
s\,\rho(Y_N)
\leq D(\rho\|\sigma)+\log\sigma(e^{sY_N}).
\tag{15}
\]

Consequently an entropy bound \(D(\rho\|\sigma)\leq h(N^2-1)\) combines with (14), at \(s=\vartheta(N^2-1)\), to give

\[
|\rho(Y_N)|\leq\frac h\vartheta+8C_y^2\vartheta,
\qquad 0<\vartheta\leq\frac1{4C_y}.
\tag{16}
\]

Thus the desired order-one source bound is compatible with an order-\(N^2\) local relative entropy; order-one positive density domination is unnecessary. The entropy hypothesis and its continuum local-algebra formulation are separate from the free exponential estimate. The global pure vacuum must not be used as a faithful density matrix in (15).

## Scope of the theorem

The proof uses exact free color independence and closure of the smeared current commutator in a quadratic Fock algebra. The current's number-preserving one-particle kernel is bounded because its one-derivative bilinear has the order-zero factor in (4). A stress-tensor smearing has additional energy growth and does not inherit this argument merely from being quadratic.

The smearings remain fixed in \(C_c^\infty\). The constants can grow when the smearing is removed or when a source is transported into a complex domain where these real-spacetime kernel bounds no longer apply. At interacting coupling, the covariant current and its commutator need not close in this quadratic algebra, and the colors do not factorize as in (3). Ordinary large-\(N\) cumulant counting at each fixed order cannot be substituted for the all-orders estimate (14).

The result is therefore an actual continuum free-current exponential bound at the required rank scale. It supplies a concrete successful instance of the entropy mechanism, while leaving its interacting and transported-source versions open. It does not decide the bounce-holomorphy proposition.
