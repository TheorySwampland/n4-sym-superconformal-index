# A spectral comparison for conserved-current deformations

This lemma will be used in [the high-dimensional construction](escape.md). Its role is to enforce the matrix positivity of a current in both thermal quantizations. A scalar inequality alone could miss a longitudinal polarization, or the spatial threshold when the circle momentum is a single quantum.

## Reference and operator

Use as reference $G^0_{\mu\nu}$ the free vacuum-normalized R-current thermal tensor in four flat dimensions at $\beta=1$, with the free adjoint fields in their ordinary thermal state. For the free formula and normalization see [the earlier Wick calculation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/free-current-ward-source.md). The color multiplicity cancels in the normalization. The reference contains a fixed **positive** multiple of the current tensor of one free massless complex scalar. Only this multiple will be needed to dominate a change. The generator in the question gives nonzero scalar charges.

Let $D(\tau,\mathbf x)$ be a real, even, spatially radial, bosonically periodic scalar perturbation, with the separated analytic continuation, boundary values and Fourier bounds below. Set $r=|\mathbf x|$, $\square=\partial_\tau^2+\nabla_{\mathbf x}^2$ and define
$$
 (\mathcal L D)_{\mu\nu}
   =(\delta_{\mu\nu}\square-\partial_\mu\partial_\nu)
                   \partial_\tau^2\square D .
 \tag{1}
$$
The tensor is conserved in both indices. The factor $\partial_\tau^2$ removes the static spatial mode. The extra Laplacian gives a second power of the invariant mass squared in the transverse threshold test.

Use fixed Fourier conventions throughout, absorbing positive numerical constants into $C,c_0$. Take the following as hypotheses with a parameter $d>0$.

* The time Wightman function of $D$ at midpoint displacement has real Fourier density $D_{\rm mid}(\omega,\mathbf p)$ obeying
  $$
   |D_{\rm mid}|\le d(1+|\omega|+P)^{-12}
                     \exp[-\max(|\omega|,P)/2],\qquad P=|\mathbf p|.
   \tag{2}
  $$
* At circle momentum $k=2\pi n$ the spatial Fourier coefficient in Euclidean time is
  $$
   D_n(r)=\frac1r\int_{|k|}^\infty e^{-Mr}b_n(M)\,dM,\qquad
   |b_n(M)|\le d(1+M)^{-12}
   \tag{3}
  $$
  with real densities.

Then in each reconstruction, in the ordering of positive matrix measures of reflected fields,
$$
 -C d\,d\Sigma^0\ \le\ d\Sigma^{\mathcal L D}\ \le\ C d\,d\Sigma^0 .
 \tag{4}
$$
Constants are independent of the perturbation. In particular for sufficiently small $d$ the perturbed current has both reflection positivities. In (4) a scalar Euclidean factor is continued with the same tensor convention as the reference. Terms supported at a coincidence of the two Euclidean points are immaterial for the separated reflection forms. The actual perturbations in the construction are sufficiently differentiable also at real Euclidean coincidence.

## Physical time

Write $\eta=\operatorname{diag}(1,-1,-1,-1)$, $p=(\omega,\mathbf p)$, $s=p^2$. The reflected Lorentzian tensor multiplier in (1) is, up to a common convention for the sign of the mixed indices,
$$
       \omega^2 s\, (p p^t-s\eta).
 \tag{5}
$$
For example use the Euclidean mode $e^{-\omega\tau+i\mathbf p\cdot\mathbf x}$ and multiply each time index by $-i$ to obtain the physical components. Matrix comparisons are unchanged by a simultaneous real change of component basis. At timelike momenta the free scalar current has midpoint weight at least
$$
 c_0 e^{-|\omega|/2}(p p^t-s\eta).
$$
Indeed take the two massless shells of the same energy sign in its Wick convolution. Each midpoint weight is $1/[2\sinh(|E|/2)]\ge e^{-|E|/2}$. With that lower bound the remaining two-particle phase space is the vacuum one with tensor $(p_1-p_2)(p_1-p_2)^t$. In the center-of-mass frame angular averaging gives a positive constant times $s$ on spatial components. This proves (4) there by (2).

For $P>|\omega|$ set $Q=\sqrt{P^2-\omega^2}$. In the frame $p'=(0,0,0,Q)$ choose the mixed pair
$$
 p'_1=(E,\mathbf l,Q/2),\qquad p'_2=(-E,-\mathbf l,Q/2),
 \qquad E^2=|\mathbf l|^2+Q^2/4 .
$$
Boosting to the plasma frame gives energies $(P/Q)E+\omega/2$ and $-(P/Q)E+\omega/2$. The lower product weight is $e^{-PE/Q}$. The invariant two-shell measure is a positive constant times $dE\,d\theta/Q$, as follows by first imposing the difference of the two mass-shell equations to fix the longitudinal momentum. The current vector in this frame is $(2E,2\mathbf l,0)$. Average its outer product in the transverse angle and integrate over
$$
 E=Q/2+uQ/(1+P),\qquad 1\le u\le2 .
$$
The result dominates $c_0 Q^2 e^{-P/2}(1+P)^{-2}$ times the identity on the time and two transverse components, with zero in the last component. Indeed $|\mathbf l|^2\ge Q^2/(1+P)$ and the interval in $E/Q$ has length $1/(1+P)$. In this frame $p'p'^t+Q^2\eta$ has entries $(Q^2,-Q^2,-Q^2,0)$ on the diagonal. Estimate (2) absorbs the remaining factors $\omega^2 Q^2$ and the polynomial loss, proving (4). This step is needed because (5) alone is indefinite at spacelike momentum. The change has a density and puts no weight on the null boundary. The common midpoint weight can be undone for the Wightman comparison.

## Spatial transfer

Rotate a noncompact spatial direction to transfer time. The remaining noncompact directions form a $2+1$ dimensional Lorentz representation, with an additional circle component of momentum $k$. By this covariance it suffices to compare the matrix measures in the noncompact rest frame $p=(M,k,0,0)$, writing the transfer time first. For clarity, $e^{-Mr}/(4\pi r)$ is the three-dimensional Euclidean massive propagator. In the rest-frame Wightman density as a function of positive energy $M$, a mass density $b_n(M)dM$ in (3) therefore gives a fixed multiple of $b_n(M)/M$, since $\delta(E^2-M^2)$ gives $1/(2M)$ at $E=M$. Set $s=M^2-k^2$. The multiplier in (1) is $-k^2 s (p p^t-s\eta)$. It vanishes at $k=0$.

For $k\ne0$ take just the two scalar shells of circle momenta $k$ and zero. Their transverse momenta are opposite, of magnitude $l=s/(2M)$, and their energies are $(M^2+k^2)/(2M)$ and $l$. The radial two-body measure is a constant times $1/M$ after imposing the energy delta function. Indeed $l\,dl/(E_1 E_2)$ divided by $l(1/E_1+1/E_2)$ gives $1/M$. The current vector in the time-circle plane is $(k^2/M,k)=(k/M)(k,M)$ and in the two transverse components it is $2\mathbf l$. Angular averaging cancels mixed terms. Apart from the common $1/M$, the two blocks of the resulting lower bound for the reference are positive constants times
$$
 \frac{k^2}{M^2}(k,M)(k,M)^t,\qquad
 \frac{s^2}{2M^2}\mathbf 1_2 .
$$
Here the vector in the outer product is understood as a column. The corresponding blocks for $p p^t-s\eta$ are $(k,M)(k,M)^t$ and $s\mathbf 1_2$. Thus the ratios in absolute quadratic form after applying the multiplier and using (3) are at most
$$
 C M^2 s |b_n(M)|,\qquad C k^2 M^2 |b_n(M)|.
$$
Both are uniformly bounded by $C d$, even at the first nonzero circle mode as $M\downarrow|k|$. Again the change has no threshold atom. This proves (4) also in the spatial reconstruction.
