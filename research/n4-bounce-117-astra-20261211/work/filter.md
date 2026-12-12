# Two fixed local response tests

A sharp truncation of the full source in [source](source.md) is too expensive in its real-time thermal norm, even in the free example. The [change of coordinate](chart.md) addresses this problem at finite cutoff for a separated Euclidean test. Here is an independent repair for the nonstatic real-time test, using filters that remove every exactly even dimension above six. Only two positive thermal fluctuation estimates are needed in addition to a stress factor. With the spatial hypotheses one of the two sources becomes a pure branch difference.

## Test fields

Use the notation of [strip](strip.md), with $0<d<r<1/2$ fixed. Set
$$
 U_E=L_d(E),\qquad
 V_E=z_b^E-u^E+\frac i8 r^{E-6}K(E),\qquad
 u=-z_b
$$
on the two specified lifts. The symbol $K(E)$ here denotes the half-circle kernel, while $K_{\rm loc}$ below is the localized dilatation of [source (6)](source.md). Let $Y_L(U),Y_L(V)$ be the **real-time** smooth sources in [source (3)](source.md) with these weights. No state-dependent coefficients are needed. The limits of the Ward pairings, adding the **known** identity terms $U_0,V_0$, are respectively $\mathcal B$ and $\mathcal D+i\mathcal J_r/8$.

With $\mathcal R$ the nonstatic positive form from [source (8)](source.md), write
$$
 S(W)=\sqrt{\mathcal R(K_{\rm loc})\liminf_{L\to\infty}\mathcal R(Y_L(W))}.
$$
Interpret a vanishing stress form directly in the finite-cutoff Ward inequalities. Then
$$
 \boxed{\displaystyle
 |H_N^\gamma(z_b)|\le C(1+S(U)+S(V)).}
 \tag{1}
$$
Indeed apply the Ward bound to the two exact limits and then use [strip (4)](strip.md). With [the additional spatial hypotheses](midpoint.md) one can replace $V_E$ by $V_E'=z_b^E-u^E$ and add $D_0/8$ to the right hand side, using [midpoint (10)](midpoint.md). Each use of a liminf can take its own cutoff subsequence at fixed rank since the means on the left converge separately. Thus different choices of descendants or smearing are possible in the two tests.

In (1) there is no spatial screening assumption. The Ward and KMS distribution hypotheses of [source](source.md) concerning the auxiliary fields do go beyond the one-variable Atlas statement. In all versions the variance bounds are proposed sufficient conditions.

## Vacuum size at the stated weights

Both $U,V$ vanish for every even $E\ge8$. In addition $U_6=0$. For $E\ge7$ one has
$$
 |U_E|+|V_E|\le C r_b^E |1-e^{i\pi E}|
$$
by the formulas for the kernels. On $[5,7]$ the same holds for $U$ alone by smoothness and $U_6=0$. On the window below five the [vacuum moment comparison](window.md) gives $\sum_{0<E<5}q_{E,N}\le C/c_N$. The free connected cubic graphs start at this order and the disconnected terms after the identity start at six. Thus the proof of [source (4)](source.md) yields the following uniform vacuum costs for any fixed nonnegative power of the Hamiltonian, using real and imaginary parts as there:
$$
 \sup_{N,L}\left(
 \|(1+P)^j\sqrt{c_N}Y_L(U)\Omega\|+
 \|(1+P)^jY_L(V)\Omega\|+
 \|(1+P)^j\sqrt{c_N}Y_L(V')\Omega\|
 \right)<\infty .
$$
The $\sqrt{c_N}$ factors are useful since $K_{\rm loc}/\sqrt{c_N}$ has a rank-uniform vacuum two-point normalization. Only the unprimed $V$ needs the unsuppressed dimension-six window.

## Uniform thermal check in the free adjoint plasma

In the actual ordinary free benchmark the dimension support in this calculation is finite. The weights $U,V,V'$ respectively keep only $E=2,4$, only $E=2,4,6$, and no nonidentity terms. In fact
$$
 \sup_{N,L}
 \left(\mathcal R(K_{\rm loc}/\sqrt{c_N})+
       c_N\mathcal R(Y_L(U))+\mathcal R(Y_L(V))\right)<\infty .
 \tag{2}
$$
The check uses Gaussian Wick contractions with the ordinary thermal Bose factors, after the free singlet-projected sphere limit. For that prescription and the normalization of the cubic see [the free-source calculation](free-source.md). We give the color counting because a vacuum norm alone would not prove (2).

Write $d=N^2-1=4c_N$ and $D_{abc}$ for the real symmetric traceless invariant cubic tensor of unit Hilbert norm in the adjoint. By invariance and irreducibility,
$$
 \sum_{bc}D_{abc}D_{a'bc}=\delta_{aa'}/d .
$$
At fixed energy at most six, the pair coefficients come from contracting zero, one, two or three lines between the two cubics and taking a finite number of derivatives. Any internal contraction in a single tensor vanishes by tracelessness. With one cross contraction the remaining color tensor has squared Hilbert norm $1/d$ by applying the displayed identity twice. With two cross contractions it is $\delta_{aa'}/d$, also of squared norm $1/d$. With no cross contraction the squared norm is one. Three contractions give a constant. Flavor tensors have fixed size.

The primary projection does not introduce inverse powers of small color Gram eigenvalues. In the free Fock representation the conformal generators preserve the field number and act on the one-particle momentum or derivative variables with the identity in color. The projection to the joint kernel of the lowering generators on a fixed level therefore acts on the kinematic factors of an ordered tensor power, commutes with permutations, and restricts to the Bose-symmetric and color-invariant subspaces. The $R$-singlet and spatial projection can be taken by averaging fixed compact groups. Thus after projecting the coefficient, its color factors are still finite combinations of permutations of the tensors just counted, with bounded fixed-level kinematic coefficients. Smearing by (2) of the source note is the same on the whole multiplet of components at a given $E$.

For a thermal second moment reorder to thermal Wick powers. The additional contractions are internal to one local test and use the smooth thermal correction. Each contracts either two indices of the same tensor, giving zero, or one further pair of indices between tensors, giving one of the cases above. A constant has zero nonstatic form. In every other term all remaining lines run between the two thermal Wick powers, and the smeared kinematic factors are finite independently of $N$. Indeed at fixed derivative order the massless measure is locally finite near zero, negative frequency tails are exponentially damped, and large total positive frequency is suppressed by the smooth test. The surviving color costs are bounded by squared Hilbert norms. For $E=2,4$ at least one cross contraction was necessary already in the original pair, since the six-field Taylor terms start at $E=6$. This proves the $1/d$ gain for $Y_L(U)$, and the bounded cost for $Y_L(V)$. The ordinary free stress-tensor fluctuation scales as $d$, by summing independent free multiplets, proving (2).

In particular the spatial version with $V'$ recovers a bounded free estimate on the original answer. No infinite sum of sharp, unsuppressed even powers was estimated in this check. For the interacting sequence the noninteger terms extend to arbitrarily large energies and the required thermal estimates are not known.
