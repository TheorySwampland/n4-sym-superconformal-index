# First geometric deformation of the rational packet

Date: 2026-10-23. The complete scalar packet loses coefficient positivity at its first geometric deformation. The failure occurs after the full bath contraction and survives the physical substitution $h=quw$. Nevertheless, the complete first deformation has a signed reduction to two rational packets and a polynomial rank bound. This is a local deformation result; it gives neither a full fixed-radius deformation estimate nor a counterexample to the entropy proposition. The derivation awaits separate review.

## Exact first derivative

Use the native normalization of [the complete thermal packet](ward-native-accretive-thermal-packet.md), and write $X=p_1(Z)p_1(Z^{-1})$:

$$
\mathcal S_{N,r}(q,h,u)
=\frac1{(h;h)_\infty}\int_{U(N)}X^r
\exp\!\left[\sum_{m\ge1}\frac1m
\left(1-\frac{(1-q^m)(1-u^m)}{1-h^m}\right)
p_m(Z)p_m(Z^{-1})\right]dU.
\tag{1}
$$

Let $\mathcal R_{N,r}(q,u)=\mathcal S_{N,r}(q,0,u)$ denote the full rational packet. At first order in $h$, only the $m=1$ term changes. The scalar normalization has derivative one, while that exponent has derivative $-(1-q)(1-u)X$. Consequently, as an exact joint formal coefficient identity,

$$
\boxed{
[h]\mathcal S_{N,r}(q,h,u)
=\mathcal R_{N,r}(q,u)
-(1-q)(1-u)\mathcal R_{N,r+1}(q,u).
}
\tag{2}
$$

The relative minus sign and the normalization term are both required. Formula (2) retains every rational bath partition and both complete source powers. Analytic differentiation gives the same identity on strict fugacity disks.

The nonnegative coefficient theorem for $\mathcal R_{N,r}$ in [the rational resummation](ward-native-rational-p1-thermal-resummation-27.md) therefore proves

$$
\boxed{
\bigl\|[h]\mathcal S_{N,r}\bigr\|_{Q,U}
\le
\frac{N^{2r}\bigl[1+(1+Q)(1+U)N^2\bigr]}
{(Q;Q)_\infty(U;U)_\infty},
\qquad 0<Q,U<1.
}
\tag{3}
$$

There is no enlargement of $Q,U$ and no additional factorial source loss. The extra $N^2$ is a common polynomial prefactor for this single deformation order, rather than a new cost per source box.

## Negative coefficient in the complete packet

Put

$$
\mu_{N,r}=\int_{U(N)}|\operatorname{Tr}U|^{2r}\,dU
=\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}(f^\lambda)^2.
\tag{4}
$$

At $q=u=0$, equation (2) gives

$$
[q^0u^0h]\mathcal S_{N,r}=\mu_{N,r}-\mu_{N,r+1}.
\tag{5}
$$

For $N\ge2$ and $r\ge1$, this coefficient is strictly negative. Indeed, $X=|\operatorname{Tr}U|^2$ is a nonconstant nonnegative random variable with $\mathbb E X=1$. If $X'$ is an independent copy, then

$$
\operatorname{Cov}(X^r,X)
=\tfrac12\mathbb E\bigl[(X^r-(X')^r)(X-X')\bigr]>0.
$$

Thus $\mu_{N,r+1}>\mu_{N,r}$. If $N\ge r+1$, the Haar moments in (4) are $r!$ and $(r+1)!$, giving the explicit value

$$
[q^0u^0h]\mathcal S_{N,r}=-r\,r!.
\tag{6}
$$

In particular, the first marked packet has the rank-uniform witness

$$
\boxed{
[q^0u^0h]\mathcal S_{N,1}=-1,
\qquad N\ge2.
}
\tag{7}
$$

The same coefficient survives the physical monomial substitution. Define $\mathcal S^{\rm phys}_{N,r}(q,u,w)=\mathcal S_{N,r}(q,quw,u)$. Since the native series has nonnegative exponents in $q,h,u$, the monomial $quw$ can arise only from the coefficient in (7). Therefore

$$
\boxed{
[quw]\mathcal S^{\rm phys}_{N,1}=-1,
\qquad N\ge2.
}
\tag{8}
$$

This excludes extending the rational positivity theorem to the native tridisk or to the physical $(q,u,w)$ coefficient series. It does not exclude a norm bound after signed resummation.

## Stable finite-degree check

At $q=u=0$, equation (1) is exactly the normalized finite $q$-Whittaker pairing from [the Gram compression](ward-native-gram-compression.md):

$$
\mathcal S_{N,r}(0,h,0)
=\langle p_1^r,p_1^r\rangle_{N;h,0}.
\tag{9}
$$

When $N>r$, every partition of degree $r$ has length strictly below $N$. The finite density factor $D_{N,\lambda}(h,0)$ is then one, so the finite pairing equals the stable Macdonald pairing on that degree. Power-sum orthogonality gives the stronger exact identity

$$
\boxed{
\mathcal S_{N,r}(0,h,0)=r!(1-h)^r,
\qquad N>r.
}
\tag{10}
$$

In particular $\mathcal S_{N,1}(0,h,0)=1-h$ at every $N\ge2$. Its coefficient norm is $r!(1+H)^r$ in the stable degree range, which shows explicitly why negativity alone is not an obstruction to a manageable signed norm. The condition $N>r$ is essential and cannot be used for the source degrees of order $N^2$ needed by the pressure criterion.

## Remaining deformation

The first deformation closes because it inserts only one additional $p_1p_{-1}$. Starting at $h^2$, the complete expansion also inserts $p_2p_{-2}$; higher orders contain all cycle types. Equations (2)–(3) therefore control a first geometric jet, with a common polynomial rank factor, but do not bound the complete fixed-$h$ packet. A successful extension must retain the signed contraction of those mixed cycle insertions. Summing separately estimated deformation orders with an uncontrolled power of $N$ would reintroduce a quadratic rank cost.

[The rational Pieri contraction](ward-native-rational-pieri-deformation-28.md) now supplies such finite-jet bounds at every order by contracting elementary sources before signed Newton conversion. It also bounds the complete packet in an explicit $h=O(N^{-2})$ tube. The fixed-radius deformation tail remains outside that result.
