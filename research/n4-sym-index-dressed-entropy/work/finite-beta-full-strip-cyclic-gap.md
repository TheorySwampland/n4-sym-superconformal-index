# Exact cyclic-gap integration of the full strip center

Date: 2026-10-22. The bare Gaussian–Vandermonde integral on the complete finite cube has an exact representation in circular gaps after its common rotation is integrated. The center contributes a finite gap-weighted sum of transport phases. This retains every binary population and all finite-cube boundary effects. At population two, the complete integral reduces further to an explicit finite combination of ordinary Fresnel integrals.

The binary population factor is real on the folded real domain, but can change sign. The gap factor has modulus at most one; neither its actual zero set nor a lower bound for the all-rank signed integral is determined here. The new deductions await independent review.

## Bare full-strip normalization

For an integer \(K\ge1\), define

$$
W_{\rm b}(x)=e^{i\pi x^2}(2\sin\pi x)^2,
\qquad
\mathcal D_K(\mathbf u)
=\prod_{i<j}W_{\rm b}(u_i-u_j),
$$
$$
\boxed{
\mathcal Z_K=\frac1{K!}\int_{[-1,1]^K}
\mathcal D_K(\mathbf u)\,d^Ku.
}
\tag{1}
$$

This is the bare functional \(\mathcal Z_K[1]\) in [the finite-strip Fresnel calculation](finite-beta-full-strip-fresnel-endpoint.md), with ascending real measure. In particular,

$$
\mathcal D_K(\mathbf u)=
e^{i\pi[K\sum_i u_i^2-(\sum_i u_i)^2]}
\prod_{i<j}(2\sin\pi(u_i-u_j))^2.
\tag{2}
$$

The center square in (2) is retained. The empty pair product gives \(\mathcal Z_1=2\).

Neither the physical scalar pair normalization nor the complete \(h,v\) source is included in the definition (1). Their exact interface is [the full-strip source transfer](finite-beta-full-strip-source-transfer.md). That source is not a perturbation uniformly small in rank, and no bare lower bound is silently transferred to it.

The bare transport multiplier is

$$
R_{\rm b}(x)=\frac{W_{\rm b}(x+1)}{W_{\rm b}(x)}
=-e^{2\pi ix},
\qquad
R_{\rm b}(x+1)=R_{\rm b}(x),\qquad
R_{\rm b}(-x)=R_{\rm b}(x)^{-1}.
\tag{3}
$$

All identities using (3) extend through the vector zeros by continuity.

## Complete folded population

Write \(u_i=q_i-\eta_i\), with \(q_i\in[0,1]\) and \(\eta_i\in\{0,1\}\). Put

$$
A_i(\mathbf q)
=\prod_{j\ne i}R_{\rm b}(q_i-q_j)
=(-1)^{K-1}
\exp\!\left[2\pi i\left(Kq_i-\sum_jq_j\right)\right].
\tag{4}
$$

The exact integer transport gives

$$
\mathcal D_K(\mathbf q-\boldsymbol\eta)
=\mathcal D_K(\mathbf q)\prod_iA_i(\mathbf q)^{-\eta_i}.
$$

Hence, with

$$
\mathcal B_K(\mathbf q)=\prod_{i=0}^{K-1}(1+A_i(\mathbf q)^{-1}),
$$
$$
\boxed{
\mathcal Z_K=\frac1{K!}\int_{[0,1]^K}
\mathcal D_K(\mathbf q)\mathcal B_K(\mathbf q)\,d^Kq.
}
\tag{5}
$$

Every one of the \(2^K\) populations appears exactly once in (5). There is no center constraint or selected population coefficient.

For real \(\mathbf q\), each \(A_i\) has unit modulus and \(\prod_iA_i=1\). Therefore

$$
\overline{\mathcal B_K}
=\prod_i(1+A_i)
=\left(\prod_iA_i\right)\mathcal B_K
=\mathcal B_K.
\tag{6}
$$

Reality does not imply positivity. For \(K=3\), consider folded points \((0,\epsilon,1/3)\) with small positive \(\epsilon\). As \(\epsilon\to0\), all three \(A_i\) tend to \(e^{-2\pi i/3}\), and

$$
\mathcal B_3\longrightarrow(1+e^{2\pi i/3})^3=-1.
$$

For sufficiently small positive \(\epsilon\), the three points are distinct, their vector product is nonzero, and \(\mathcal B_3<0\). At the uniform three-point grid all \(A_i=1\), so \(\mathcal B_3=8>0\). Thus the sign change occurs in the actual folded source.

## Common rotation and its gap factor

Use particle zero as a reference, and sort the remaining circular differences:

$$
\theta_0=0<\theta_1<\cdots<\theta_{K-1}<1.
\tag{7}
$$

Define the cyclic gaps

$$
g_i=\theta_{i+1}-\theta_i,\quad 0\le i<K-1,
\qquad
g_{K-1}=1-\theta_{K-1}.
\tag{8}
$$

They are positive and sum to one. For a common rotation \(\alpha\in[0,1]\), let

$$
q_i(\alpha)=\{\theta_i+\alpha\},
\tag{9}
$$

where the braces denote reduction to \([0,1)\). Each \(A_i\) is unchanged by a common translation and by any integer shift of a coordinate. Thus the \(A_i\) and \(\mathcal B_K\) in (9) equal their values at \(\boldsymbol\theta\).

The unwrapped source is also unchanged by a common translation, since it depends only on pair differences. The only changes in \(\mathcal D_K(\mathbf q(\alpha))\) are the integer transports at the cuts. Before the first cut, \(0<\alpha<1-\theta_{K-1}\), no particle wraps. On

$$
1-\theta_i<\alpha<1-\theta_{i-1},
\qquad 1\le i<K,
$$

exactly the particles with indices \(j\ge i\) have wrapped once. Consequently

$$
\int_0^1\mathcal D_K(\mathbf q(\alpha))\,d\alpha
=\mathcal D_K(\boldsymbol\theta)\,\mathcal L_K(\boldsymbol\theta),
$$
$$
\boxed{
\mathcal L_K(\boldsymbol\theta)
=g_{K-1}
+\sum_{i=1}^{K-1}
g_{i-1}\prod_{j=i}^{K-1}A_j(\boldsymbol\theta)^{-1}.
}
\tag{10}
$$

This integrates the common rotation exactly, including every finite cut. It introduces neither an infinite center contour nor a trace-zero section.

Each product in (10) is a phase. Therefore

$$
\boxed{|\mathcal L_K(\boldsymbol\theta)|\le\sum_i g_i=1.}
\tag{11}
$$

No positive lower bound follows from this triangle inequality. In particular, (11) is not an assertion that the actual constrained phase sum has a zero, nor that it is everywhere nonzero.

## Whole-cube gap formula

The complete finite-cube integral is

$$
\boxed{
\mathcal Z_K=
\frac1K
\int_{0<\theta_1<\cdots<\theta_{K-1}<1}
\mathcal D_K(\boldsymbol\theta)
\mathcal B_K(\boldsymbol\theta)
\mathcal L_K(\boldsymbol\theta)
\,d\theta_1\cdots d\theta_{K-1}.
}
\tag{12}
$$

The normalization in (12) is fixed as follows. In the labeled folded cube, set \(\alpha=q_0\) and take the \(K-1\) circular differences \(\{q_i-q_0\}\). On each cut region this change of variables has Jacobian one. Sorting these differences contributes \((K-1)!\) identical regions by permutation symmetry. The original factor \(1/K!\) therefore becomes \(1/K\). Integration over \(\alpha\) is precisely (10), with no further permutation or center multiplicity.

All cut and collision sets have measure zero. The original integrand is continuous there, with the vector zeros retained, so no boundary residue is being omitted by this coordinate decomposition. For \(K=1\), the integral in (12) is empty, \(\mathcal D_1=1\), \(\mathcal B_1=2\), and \(\mathcal L_1=1\), recovering \(\mathcal Z_1=2\).

The gap variables may equivalently replace the ordered \(\theta\)'s: the triangular map \(\theta_i=\sum_{j<i}g_j\) has determinant one, with \(g_{K-1}=1-\sum_{j<K-1}g_j\). Thus (12) is an integral over the full open gap simplex, not a neighborhood of a preferred shape.

Formula (12) is compatible with [the range reduction](finite-beta-core-range-reduction.md). The latter integrates the minimum on the original lifted interval and obtains a factor \(2-r\). Here the population is folded first, and a full circular rotation visits several lift cuts, producing (10). These are two exact ways of retaining the center boundary; neither makes the remaining signed shape integral positive.

## Exact population-two Fresnel value

For \(K=2\), integrating the common translation in the original square gives

$$
\mathcal Z_2
=\int_0^2(2-r)e^{i\pi r^2}(2\sin\pi r)^2\,dr.
\tag{13}
$$

The factor \(1/2!\) has already canceled the two orderings. The bare pair identity is

$$
e^{i\pi r^2}(2\sin\pi r)^2
=2e^{i\pi r^2}
+e^{i\pi(r+1)^2}
+e^{i\pi(r-1)^2}.
\tag{14}
$$

Let

$$
\mathcal F(x)=\int_0^x e^{i\pi t^2}\,dt.
\tag{15}
$$

The first term of (14), integrated against \(2-r\), contributes \(4\mathcal F(2)\). Its linear-weight correction vanishes because
\(\int_0^2r e^{i\pi r^2}dr=(e^{4\pi i}-1)/(2\pi i)=0\).
After shifting \(t=r+1\), the second term contributes
\(3[\mathcal F(3)-\mathcal F(1)]\); its linear correction vanishes because \(e^{9\pi i}=e^{\pi i}\).
The third term, with \(t=r-1\), contributes \(2\mathcal F(1)\), since its odd linear part integrates to zero on \([-1,1]\).
Therefore the exact finite-endpoint answer is

$$
\boxed{
\mathcal Z_2=4\mathcal F(2)+3\mathcal F(3)-\mathcal F(1).
}
\tag{16}
$$

All three Fresnel arguments in (16) are finite. Replacing them by completed Gaussian values would change the integral.

For this population the folded factor has the additional identity
\(\mathcal B_2=(2\sin\pi(q_1-q_0))^2\). Hence (5) also reads

$$
\mathcal Z_2=
\int_0^1(1-r)e^{i\pi r^2}(2\sin\pi r)^4\,dr.
\tag{17}
$$

Its imaginary part is strictly positive, since the integrand's imaginary part is positive for \(0<r<1\). This proves nonvanishing at population two. It is not an all-rank sector estimate: already at \(K=3\), the folded binary factor can have either sign as shown above.

## Remaining signed problem

Equation (12) removes the common rotation on the actual complete cube and leaves an exact compact integral of dimension \(K-1\). The real but sign-changing factor \(\mathcal B_K\), the gap phase sum \(\mathcal L_K\), and the Gaussian shape phase all remain in that integral. The bound (11), the population-two evaluation, and nonvanishing of a fixed-FI determinant do not supply a lower bound for its all-rank signed value.

The complete physical \(h,v\) source must in addition be retained through its established moment or source-transfer interface. Neither the bare gap formula nor its center integration permits that source or the physical outer boundary current to be discarded.
