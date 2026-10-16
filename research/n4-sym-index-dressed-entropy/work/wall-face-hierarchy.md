# Boundary-tangent Ward obstruction

Date: 2026-10-17. The face terms in a compact-wall Ward equation cannot generically be removed by choosing a globally holomorphic periodic vector field tangent to every facet, while retaining only the common-mass derivative used in [wall-transport.md](wall-transport.md). An admissible one-body Fourier mode already gives a quantitative obstruction. This does not exclude transport of the endpoint parameters themselves, whose Reynolds derivatives can carry the boundary currents.

## Setup

Let the core have $m\ge4$ coordinates on $\sum_jx_j=0$, and let its two coordinate facets be $x_j=\pm\rho$, where $\rho=R e^{-i\theta}$ and $0<\theta<\pi/4$. Set

$$
z_j=e^{2\pi x_j},\qquad Z_\pm=e^{\pm2\pi\rho},\qquad
a=e^{-2\pi\mu},\qquad z_c=a(1-3/N),\quad N\ge4.
$$

Use the exact coefficients from wall-transport.md:

$$
H(z)=-3\pi i\frac{z+a}{z-a},\qquad
C(z)=-2\pi iN\frac{z-z_c}{z-a}=C_0+H(z).
\tag{1}
$$

Consider the admissible source

$$
b(z)=\eta z,\qquad
B_j=\eta\left(z_j-\frac1m\sum_kz_k\right),\qquad \eta\ne0.
\tag{2}
$$

The coefficient $\eta$ may be arbitrarily small, so the example satisfies every fixed weighted Fourier smallness condition after reducing $|\eta|$.

Let $v_j(z)$ be a periodic holomorphic vector field tangent to the trace hyperplane, and let $u(z)$ be the coefficient of the common-mass derivative. To leave only a periodic scalar remainder, their linear-times-periodic coefficients must satisfy

$$
B_j=C(z_j)v_j+uH(z_j)+\lambda(z)
\tag{3}
$$

for one common function $\lambda$. This is not a restriction to a particular divided-difference construction. If the difference of the two semilinear expressions is periodic on the trace hyperplane, comparison under the shifts $x\mapsto x+i(e_j-e_k)$ forces all residual coefficients to agree, giving (3).

Because $\sum_jv_j=0$, the normal component of $v$ on the coordinate facet $x_j=\pm\rho$ is a nonzero geometric constant times $v_j$. Thus a boundary-tangent field must have $v_j=0$ on both facets. For a holomorphic periodic field, this vanishing extends to the connected complexified facet on which the field is defined.

## Three-coordinate obstruction

Assume the analytic domain includes a configuration with three distinct coordinate values

$$
z_1=Z_+,\qquad z_2=Z_-,\qquad z_3=z_c,
\tag{4}
$$

and no displayed value equals $a$. Such a configuration exists on the complex trace hyperplane: take

$$
x_1=\rho,\quad x_2=-\rho,\quad
x_3=x_c,\quad x_4=-x_c,\quad x_j=0\ (j>4),
$$

where $e^{2\pi x_c}=z_c$. For $\mu=ir$, $0<r<1$, choose

$$
x_c=-\mu+\frac1{2\pi}\log(1-3/N).
$$

Its real part is $O(N^{-1})$, so this configuration is inside every fixed electric Fourier strip containing the two boundary circles, once $N$ is sufficiently large. The point $x_c$ is not a gamma pole. A smaller domain that deliberately excludes this configuration is outside the theorem's scope.

At this configuration, regularity of $v_3$ and $C(z_c)=0$ give

$$
\lambda=B_3-uH(z_c).
$$

Since $H(z)-H(z_c)=C(z)$, substitution in (3), for $j=1,2$, yields

$$
v_j+u=\frac{B_j-B_3}{C(z_j)}
=-\frac{\eta(z_j-a)}{2\pi iN}.
$$

The common mass coefficient therefore cancels from the difference:

$$
\boxed{
v_1-v_2=-\frac{\eta(Z_+-Z_-)}{2\pi iN}\ne0.
}
\tag{5}
$$

In particular,

$$
\boxed{
\max(|v_1|,|v_2|)
\ge\frac{|\eta|\,|Z_+-Z_-|}{4\pi N}.
}
\tag{6}
$$

Thus the two boundary normals cannot both vanish. The contradiction holds for arbitrary holomorphic choices of $u$ and $\lambda$, and does not depend on using the specific field constructed in wall-transport.md. It persists at arbitrarily small nonzero source strength. The apparent large size of $Z_+$ in (6) is compatible with Fourier smallness: that smallness already weights $|\eta|$ by the electric annular radius.

More generally, if the source is a holomorphic kernel $b(z;p)$, then at a configuration containing a critical coordinate the forced difference is

$$
v_1-v_2=d(Z_+;p)-d(Z_-;p),\qquad
d(z;p)=\frac{b(z;p)-b(z_c;p)}{C(z)}.
\tag{7}
$$

Vanishing normal flow on both facets requires this extra endpoint compatibility. It is independent of the regularity condition at $z_c$, and fails for (2).

## Consequence

A globally periodic relative transport on a fixed polytope, with no boundary source, would require precisely this boundary tangency. Equations (5)–(6) exclude that strategy for generic admissible kernels if its only extra nonperiodic direction is the common light mass. Multiplying a vector field by a periodic factor that vanishes at both endpoints does not resolve the problem: after imposing the exact coefficient identity, either a semilinear residual remains or holomorphy at the critical divisor is lost.

An endpoint-parameter Reynolds identity is different. It permits the endpoints to move and accounts for the normal current through endpoint derivatives, rather than forcing that current to vanish. The obstruction above does not apply to such an enlarged transport, to a smaller nonperiodic domain avoiding (4), or to a hierarchy that explicitly retains the face sources. Those alternatives need their own analytic domain and signed-norm estimates. No compact-wall integral bound is asserted by this note.
