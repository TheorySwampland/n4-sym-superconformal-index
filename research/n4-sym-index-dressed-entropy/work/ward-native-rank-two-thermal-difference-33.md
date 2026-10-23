# Rank-two thermal difference and source mixing

Date: 2026-10-23. Batch 33. The complete rank-two functional obeys an exact thermal difference equation, with its scalar bath retained. A positive connection from Hermite sources to native ultraspherical sources is also available, but the native source averages are not individually coefficientwise positive, even after the entire bath is summed. This note records the useful identities and the exact obstruction; it does not prove the full Hermite positivity conjecture.

## Complete functional

Put \(z=w^2\), \(x=w+w^{-1}\), \(y=x^2=2+z+z^{-1}\), and \(p=qu\). Write \((a)_j=(a;h)_j\). The complete functional from [the rank-two bath transfer](ward-native-rank-two-bath-transfer-31.md) is

\[
\mathcal L_{q,h,u}(P)=\frac{\mathcal A(q,h,u)}2\operatorname{CT}_z
P(y)\,\mathcal W_{q,h,u}(z),
\]
\[
\mathcal A(q,h,u)=\frac{(h;h)_\infty(p;h)_\infty^2}
{(q;h)_\infty^2(u;h)_\infty^2},\qquad
\mathcal W_{q,h,u}(z)=\frac{(z,z^{-1},pz,p/z;h)_\infty}
{(qz,q/z,uz,u/z;h)_\infty}.
\tag{1}
\]

Here \(\mathcal L(y^r)=\mathcal S_{2,r}\); the notation extends linearly to every even polynomial in \(x\). Both the scalar and the constant term in (1) belong to the original packet. They have not been separately normalized.

## Exact thermal difference

Shifting \(q\) to \(hq\) gives

\[
\frac{\mathcal A(hq,h,u)}{\mathcal A(q,h,u)}
=\frac{(1-q)^2}{(1-p)^2},\qquad
\frac{\mathcal W_{hq,h,u}(z)}{\mathcal W_{q,h,u}(z)}
=\frac{(1-qz)(1-q/z)}{(1-pz)(1-p/z)}.
\]

Since \((1-tz)(1-t/z)=(1+t)^2-ty\), the exact combined identity is

\[
\boxed{
(1-p)^2\mathcal L_{hq,h,u}\!\left(((1+p)^2-py)P\right)
=(1-q)^2\mathcal L_{q,h,u}\!\left(((1+q)^2-qy)P\right).
}
\tag{2}
\]

This holds for any fixed polynomial source \(P\), and is an identity of formal series. It follows directly from multiplication of the complete densities, so no residue truncation or bath restriction is involved.

Let \(H_n(x\mid h)\) be monic continuous Hermite polynomials, with
\(xH_n=H_{n+1}+(1-h^n)H_{n-1}\), and put

\[
B_k(q,h,u)=\frac{\mathcal L_{q,h,u}(H_{2k})}{(1-h)^k}.
\]

Define

\[
d_k=[2k]_h+[2k+1]_h,\qquad e_k=[2k]_h[2k-1]_h,
\qquad \mathcal J B_k=B_{k+1}+d_kB_k+e_kB_{k-1},
\tag{3}
\]

where the last term is omitted at \(k=0\). The normalized Hermite recurrence says that multiplication by \(y\) is \((1-h)\mathcal J\). Thus (2) becomes

\[
\boxed{
(1-p)^2\left((1+p)^2B_k(hq)-p(1-h)\mathcal J B_k(hq)\right)
=(1-q)^2\left((1+q)^2B_k(q)-q(1-h)\mathcal J B_k(q)\right).
}
\tag{4}
\]

The diagonal coefficient in either bracket simplifies:

\[
(1+t)^2-t(1-h)d_k=1+t^2+t h^{2k}(1+h).
\tag{5}
\]

Although (3) and (5) have positive coefficients, (4) still contains signed off-diagonal and scalar factors. It is a contiguous relation for the full functional, not yet a positive recurrence for its Taylor coefficients.

## Positive source connection

Let \(P_n(x;h,u)\) be the monic native continuous ultraspherical polynomial, normalized by

\[
xP_d=P_{d+1}+\frac{(1-h^d)(1-u^2h^{d-1})}
{(1-uh^d)(1-uh^{d-1})}P_{d-1},\qquad P_0=1.
\tag{6}
\]

Specializing the Rogers connection relation at its first parameter equal to zero gives

\[
\boxed{
H_n(x\mid h)=\sum_{j=0}^{\lfloor n/2\rfloor}
\frac{(h;h)_n u^j}
{(h;h)_j(h;h)_{n-2j}(uh^{n-2j+1};h)_j}
P_{n-2j}(x;h,u).
}
\tag{7}
\]

For the underlying connection formula, see [Cohl, Costas-Santos, and Wakhare, equation (5.1)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9793674/). Its specialization is obtained by converting the usual Rogers polynomial \(C_d\) to the monic polynomial through \(C_d=(u;h)_dP_d/(h;h)_d\); cancellation of the adjacent \(u\)-Pochhammer symbols gives (7).

In particular, \(H_{2k}/(1-h)^k\) is a coefficientwise positive linear combination of \(P_{2\ell}/(1-h)^\ell\). Indeed, with \(j=k-\ell\), the nongeometric scalar factor is

\[
\frac{(h;h)_{2k}}{(h;h)_j(h;h)_{2\ell}(1-h)^j}
={2k\brack j}_h\prod_{a=2\ell+1}^{2\ell+j}[a]_h.
\tag{8}
\]

## Complete native-source obstruction

The positivity of the connection coefficients does not imply positivity of the separate native source averages. At \(h=0\),

\[
P_2=x^2-(1+u),\qquad
F_1=1+u,\qquad F_d=1\quad(d\ge2).
\]

For every thermal degree \(n\ge2\), set \(m=\lfloor n/2\rfloor\). The bath states are \((j+d,j)\) with \(2j+d=n\). At \(h=0\), their weights are \((1-u)^{-1}\) when \(j=0\), and one when \(j\ge1\). Consequently

\[
[q^n]\mathcal L(1)=\frac1{1-u}+m,
\]
\[
[q^n]\mathcal L(x^2)=
\begin{cases}
\dfrac2{1-u}+2m-1+u,&n=2m,\\[4pt]
\dfrac2{1-u}+2m+u,&n=2m+1.
\end{cases}
\tag{9}
\]

Subtracting \((1+u)\mathcal L(1)\) proves the exact complete-bath formula

\[
\boxed{
[q^n]\mathcal L_{q,0,u}(P_2)
=\left\lceil\frac n2\right\rceil+
\left(1-\left\lfloor\frac n2\right\rfloor\right)u,
\qquad n\ge2.
}
\tag{10}
\]

Thus \([q^nu]\mathcal L(P_2)<0\) for every \(n\ge4\), even though every bath partition has already been included. The additional factor \((1-h)^{-1}\) makes no difference on this face. This is a source-mixing obstruction, not a counterexample to the Hermite or monomial packet conjecture. At \(h=0\), the identity \(H_2=P_2+u\) supplies the additional vacuum term that cancels these negative coefficients.

Any use of (7) in a full positivity proof must therefore retain cancellation among its different native source orders. Equations (2)--(8) give exact all-order algebraic input, while (10) excludes a stronger termwise positivity claim. A separate [endpoint norm obstruction](ward-native-endpoint-norm-obstruction-33.md) shows that grouping the complete packet by final partitions also requires cancellation between endpoints.
