# Subextensive angular momentum from a flat spatial reflection

## Claim and input

There is a way to eliminate rapidly rotating heavy states from a sphere Gibbs average at **fixed rank**. No angular-velocity thermodynamic limit, differentiability of a rotating pressure, or spatial clustering is needed. It suffices to use the sign of a transverse two-point function at equal Euclidean times in the ordinary **flat** state. In particular reflection positivity on the large sphere itself is unnecessary.

Use $\beta=1$, radius $R=s^{-1}$ and the sphere Gibbs trace with energy $D$ as in [the line result](line.md). Let $J_{ab}$, $1\le a<b\le4$, be the Hermitian generators of unit-sphere rotations. Under the inputs below,
$$
 \boxed{\displaystyle
    s^8\sum_{a<b}\langle J_{ab}^2\rangle_s\longrightarrow 0,\qquad
    s^4 D\longrightarrow \mathcal E_N=2\pi^2\varepsilon_N>0
              \quad\text{in Gibbs probability}.}
 \tag{1}
$$
Here $\varepsilon_N$ is the physical energy density of the flat state. This is a comparison with the scale of the **total** energy in cylinder units. It does not claim a central limit theorem or control a rate in rank.

The extra local inputs, relative to the single cubic OPE of [#117](../input/problem.md), are as follows.

* The ordinary stress tensor gives the sphere charges and has a homogeneous flat one-point limit and a local flat two-point limit at Euclidean midpoint, including fixed local displacements and frames. A constant Casimir shift of the sphere vacuum density is $O(s^4)$.
* For the Hermitian Lorentzian momentum density $q_i=T^{0i}$ continued in the usual Euclidean time convention, use time spectral positivity, KMS, the spacelike seam from locality and a fixed-rank polynomial coincident-space bound $|\langle q_i(u)q_i(0)\rangle|\le C_N\min(u,1-u)^{-p}$ for $0<u<1$. The ordinary dimension-four short-distance behavior suffices.
* Use spatial reflection positivity of the flat thermal stress tensor at separated points, in fact just the sign (2) below. The thermal circle is tangent to the reflection plane. This is the usual spatial transfer assumption as in [the midpoint argument](midpoint.md), applied to a tensor. These assumptions concern the continuum state, independently of a regulator.

## A sign and the real-time seam

Fix two perpendicular spatial unit vectors $v,e$. Set $q_v=v_i q_i$ and
$$
 C(z,r)=\langle q_v(z,r e)q_v(0,\mathbf0)\rangle_\beta .
$$
Spatial reflection in the perpendicular bisector of the two points at equal Euclidean time preserves the two tensor directions of the **Euclidean** component $T_{\tau v}$. It gives a nonnegative two-point function for that component. The Hermitian momentum in the time quantization differs from this Euclidean component by a factor $\pm i$. Thus
$$
 C(0,r)\le0\qquad(r>0).
 \tag{2}
$$
The sign would be different for the component normal to the spatial reflection plane.

KMS and locality glue the time strips into a unit-periodic holomorphic function for $|\Im z|<r$. The reversed ordering across each seam uses the commuting product at real Lorentzian times of absolute value less than $r$. For $r\ge2$ this function is bounded by a fixed $C_N$ on $|\Im z|\le r-1$. Indeed in each open strip the absolute bound at $\Re z=u$ is at most the coincident-space bound there, by positivity. On any disk of radius $a=1/4$ centered at $z_0=m+it$ with $m$ integral and $|t|\le r-1$, multiply by $(1+(z-z_0)^2/a^2)^k$ with integral $k\ge p$. Its modulus on the circle is $(2|\Re(z-z_0)|/a)^k$. The strip bound and holomorphy at the two seam points give a uniform bound by the maximum principle. On the concentric half disk the multiplier is bounded away from zero. This covers the possible singular parts of every strip estimate.

Shifting the period integral by $\pm i(r-1)$ now bounds each nonzero Fourier coefficient of $C$ by $C_N e^{-2\pi |n|(r-1)}$. Consequently
$$
 \Re C(1/2,r)\le C_N e^{-2\pi r}\qquad(r\ge2).
 \tag{3}
$$
This upper bound is one-sided. A nondecaying negative piece could be discarded in the next argument. For smaller $r$ we need only the midpoint bound by time positivity.

## Averaging an orbital direction

Work on the unit sphere in $\mathbb R^4$ and write $X(x)=(-x_2,x_1,0,0)$, $b(x)=\sqrt{x_3^2+x_4^2}$. With $Q_s(x)$ the physical momentum density contracted with $X(x)$ in physical orthonormal frames,
$$
 s^4 J_{12}=\int_{S^3} Q_s(x)\,dV_1(x).
$$
The fourth power is the volume factor times the length scale of the Killing field. Signs of the rotation convention do not matter. For the midpoint norm set
$$
 \|A\|_{s,1/2}^2
 =Z(s)^{-1}\operatorname{Tr}e^{-sD/2} A^* e^{-sD/2} A .
$$
The charge is conserved, so its midpoint norm squared is its ordinary second moment. The midpoint norm of $Q_s(x)$ is uniformly bounded for small $s$ at this rank by homogeneity, rotations and the local limit. These identities can be used in the separated two-point form without defining a sharp-time square of a point field.

For each fixed integer $m$, let $g_j$ rotate the $34$ plane by $js$, $1\le j\le m$. The spatial integral is unchanged on replacing $Q_s(x)$ by $m^{-1}\sum_j Q_s(g_j x)$. Cauchy–Schwarz gives
$$
 s^8\langle J_{12}^2\rangle_s
 \le 2\pi^2\int_{S^3}
       \left\|m^{-1}\sum_{j=1}^m Q_s(g_j x)\right\|_{s,1/2}^2 dV_1(x).
 \tag{4}
$$
At fixed $m$ all the separations in this average are local in the flat limit. For a fixed $x$ with $b(x)>0$ the displacement between indices $j,k$ tends to length $|j-k|b(x)$ perpendicular to $X(x)$. The latter vector is even parallel along this orbit since its ambient components are constant. Thus in the limit the integrand becomes
$$
 \frac{|X(x)|^2}{m^2}
 \left[m C(1/2,0)+2\sum_{\ell=1}^{m-1}
             (m-\ell)\Re C(1/2,\ell b(x))\right].
$$
It is nonnegative. For each such $x$ its upper limit as $m\to\infty$ vanishes by (3). The set with $b(x)=0$ is null. The uniform bound from the midpoint norm of a single insertion permits dominated convergence in both successive limits. This proves the first part of (1), by symmetry.

## Energy and spin concentration

Rotational invariance and the one-point limit give $s^4\langle D\rangle_s\to\mathcal E_N$ with finite nonnegative limit. Integrating $-(\log Z)'=\langle D\rangle_s$ gives
$$
 s^3\log Z(s)\to\mathcal E_N/3.
$$
The [local packing estimate](packing.md) implies $\mathcal E_N>0$. For any $\delta>0$ the probabilities of $s^4D$ outside $(\mathcal E_N-\delta,\mathcal E_N+\delta)$ are $O_{N,\delta}(\exp[-c_{N,\delta}s^{-3}])$ for some $c_{N,\delta}>0$. In the upper tail use $Z((1-t)s)/Z(s)$ and Markov's inequality. The coefficient of $s^{-3}$ in the exponent has expansion $-t\delta+O_N(t^2)$ at fixed small $t>0$. The lower tail uses $(1+t)s$.

For $SO(4)$ labels $(j_L,j_R)$ in half-integral units put $j=j_L+j_R$. The quadratic rotation Casimir is $C_J=2j_L(j_L+1)+2j_R(j_R+1)\ge j^2$. It equals $\sum_{a<b}J_{ab}^2$ with the plane-rotation convention. Therefore $s^4j\to0$ in Gibbs probability. This concerns the total spin of a state, including descendants. Its transfer to the lowest weight of the full conformal module will use the much smaller thermal size of the level, in [the primary reduction](primary.md).
