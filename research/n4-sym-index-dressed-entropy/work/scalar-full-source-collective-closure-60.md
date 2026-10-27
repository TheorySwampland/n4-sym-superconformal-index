# Complete four-source assembly with few centers

Date: 2026-10-27. Batch 60. Every actual scalar-string term with \(k\) centers has a bound for its complete four-source coefficient prefix at the original exterior radius. For transverse degree \(H\le K\le C_0N^2\), the logarithmic bound is
\[
C_{\kappa,C_0}\left[
N^2(k/N)^{1/3}+k\log(N+1)+N
\right].
\tag{1}
\]
The complete signed sum over partitions with at most \(k_N=o(N)\) centers therefore has coefficient norm \(e^{o(N^2)}\). This includes every source order and the actual center projection. It does not require every string to be long.

The proof combines the exact [string continuation](scalar-chain-continuation.md) with the two-orientation endpoint cancellation of [batch 52](scalar-long-string-source-factor-52.md). Taking the exterior determinant's coefficient norm before center projection is sufficient when the total number of centers is small. The companion [multiple-string result](scalar-multiple-string-complete-assembly-60.md) addresses a different family: a large singleton core with few nontrivial strings on the two-scalar face.

The last part gives an exact collective decomposition of the remaining physical source into SU-normalized self-Cauchy factors. It also identifies why the complete face argument of [batch 59](scalar-full-face-complete-paired-bound-59.md) does not immediately bound these factors at an extensive number of centers.

## Actual partition term

Keep the original variables and their relation
\[
g=(1-x)h,
\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad q=xuv/p.
\tag{2}
\]
The original transverse grading is
\[
H(x^a u^b v^c p^d)=b+c+d.
\tag{3}
\]
In particular, \(H(u)=H(v)=H(p)=H(q)=1\), although \(q\) is not an independent variable. Every monomial of \(h\) has strictly positive \(H\). All coefficients below are grouped in \(x,u,v,p\), with (2) imposed.

Let \(\lambda\vdash N\) have parts \(\ell_1,\ldots,\ell_k\) and multiplicities \(m_j\). Define
\[
\begin{gathered}
S_A(x)=1+x+\cdots+x^{A-1},
\qquad
P^+=\sum_{a=1}^kz_aS_{\ell_a}(x),
\qquad
P^-=\sum_{a=1}^kz_a^{-1}S_{\ell_a}(x^{-1}),\\
\mathcal A_\lambda
=\operatorname{PE}\!\left[h(1-x)(P^+P^--1)\right],
\qquad
K^\lambda_{ab}=\frac1{1-x^{\ell_a}z_a/z_b},
\qquad E_N=\frac{N(N-1)}2.
\end{gathered}
\tag{4}
\]
The full SU subtraction is the \(-1\) inside (4). The corresponding term of the scalar-normalized physical numerator is exactly
\[
\boxed{
\mathscr J_\lambda
=\frac{(-1)^{N-k}}{\prod_jm_j!}
(x;x)_N x^{-E_N}
\operatorname{CT}_z
\left[\det K^\lambda\,\mathcal A_\lambda\right].
}
\tag{5}
\]
The constant term means the actual common-circle exterior integral. Each kernel denominator is expanded in negative scalar powers for \(|x|>1\). Formula (5) retains the continuation sign and the exact multiplicity; it introduces neither an additional factor \(1/\ell_a\) nor an extra Weyl factor. The sum of (5) over all partitions, including the all-singleton partition, is the complete continued numerator. Each fixed transverse coefficient of (5) is a Laurent polynomial, as also follows from the marked permutation formula in [batch 52](scalar-crossing-current-coefficient-norm-52.md).

For a series with optional center marks, set
\[
\begin{aligned}
\|F\|_{R,t}
&=\sum_{a,b,c,d,\nu}
\left|[x^au^bv^cp^dz^\nu]F\right|R^a t^{b+c+d},\\
\|F\|_{R,\le K}
&=\sum_{\substack{a,b,c,d,\nu\\0\le b+c+d\le K}}
\left|[x^au^bv^cp^dz^\nu]F\right|R^a.
\end{aligned}
\tag{6}
\]
All center marks have weight one. The source coefficients have finite support at each transverse degree. The exterior kernels have finite norm when \(R>1\). Both multiplication and taking the center constant term satisfy the usual coefficient-norm upper bounds. In particular, applying the constant term to the full signed integrand is legitimate before using its upper bound; no inverse estimate for this projection is used.

## Complete source bound

For positive \(A,B\), both orientations of the string interaction telescope:
\[
\begin{aligned}
D_{A,B}(x)
&=(1-x)S_A(x)S_B(x^{-1})\\
&=\begin{cases}
\displaystyle\sum_{j=0}^{B-1}(x^{-j}-x^{A-j}),&A\ge B,\\[2mm]
\displaystyle\sum_{i=0}^{A-1}(x^{i+1-B}-x^{i+1}),&A<B.
\end{cases}
\end{aligned}
\tag{7}
\]
The positive and negative supports are disjoint, so
\[
\|D_{A,B}\|_1=2\min(A,B).
\]
Consequently the complete string character, including the SU correction, obeys
\[
\boxed{
\begin{aligned}
\left\|(1-x)(P^+P^--1)\right\|_1
&\le Q_\lambda,
&Q_\lambda&=2\sum_{a,b=1}^k\min(\ell_a,\ell_b)+2,\\
Q_\lambda&\le2Nk+2.
\end{aligned}
}
\tag{8}
\]
Indeed, for every first slot \(a\), the sum over \(b\) is at most \(\sum_b\ell_b=N\). The additional two in (8) bound the SU polynomial \(-(1-x)\). All scalar exponents of this character have absolute value at most \(N\).

Use the original exterior scale
\[
R=R_N=e^{\kappa/N^2},
\qquad
\sigma_N=\frac{\kappa(N+1)}{N^2},
\qquad \kappa>0.
\tag{9}
\]
Before grouping equal original monomials, the unsigned majorant of \(h\) is
\[
\overline h(t)
=\frac{4t+2t^2}{(1-t)^2}
=\sum_{j\ge1}(6j-2)t^j.
\tag{10}
\]
A monomial of \(h\) of degree \(j\) has at most \(j\) powers of \(q\), so imposing \(q=xuv/p\) contributes at most \(j\) scalar powers. After multiplication by an endpoint monomial in (8), its absolute scalar exponent is at most \(N+j\le(N+1)j\). Thus its radial weight is absorbed by \(t\mapsto te^{\sigma_N}\). This inequality remains valid under every Adams operation.

Let
\[
G(t)=\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2},
\qquad
\mathcal Z_Q(t)=\prod_{j\ge1}(1-t^j)^{-Q(6j-2)}
=e^{QG(t)}.
\tag{11}
\]
Expanding the exact positive letters as symmetric factors and the exact negative letters as exterior factors, then using the bosonic majorant for their absolute coefficients, proves
\[
\|\mathcal A_\lambda\|_{R,t}
\le \mathcal Z_{Q_\lambda}(te^{\sigma_N}),
\qquad te^{\sigma_N}<1.
\tag{12}
\]
This is a norm of the complete coefficient array. It retains all original source modes and all orders in \(u,v,p,q\). Grouping monomials after imposing the physical relation can only reduce the bound.

For \(0<\eta\le1\),
\[
G(e^{-\eta})
\le6\sum_{m\ge1}
\frac{e^{-m\eta}}{m(1-e^{-m\eta})^2}
\le\frac{6\zeta(3)}{\eta^2}.
\tag{13}
\]
The last inequality follows from

\[
\frac{e^{-s}}{(1-e^{-s})^2}
=\frac1{4\sinh^2(s/2)}\le\frac1{s^2}.
\]

Taking a coefficient prefix in (12) and optimizing \(\eta\) gives
\[
\boxed{
\log\|\mathcal A_\lambda\|_{R,\le K}
\le \sigma_NK
+C\left[
Q_\lambda+Q_\lambda^{1/3}(K+1)^{2/3}
\right].
}
\tag{14}
\]
For example, choose \(\eta=\min\{1,(Q_\lambda/(K+1))^{1/3}\}\), absorbing the numerical constants from (13). In particular, the change of scalar weight costs \(e^{O_\kappa(K/N)}\), including the scalar powers generated by the original relation for \(q\). At \(K=O(N^2)\), this cost is only \(e^{O(N)}\).

## Determinant and signed assembly

The exterior expansion of a kernel entry is
\[
\frac1{1-x^{\ell_a}z_a/z_b}
=-\sum_{m\ge1}x^{-m\ell_a}(z_b/z_a)^m,
\qquad
\left\|K^\lambda_{ab}\right\|_R
=\frac1{R^{\ell_a}-1}
\le\frac{N^2}{\kappa\ell_a}.
\tag{15}
\]
Expanding the determinant only for an upper bound, while retaining the exact term (5), gives
\[
\boxed{
\|\mathscr J_\lambda\|_{R,\le K}
\le B_{N,\lambda}(R)
\|\mathcal A_\lambda\|_{R,\le K},
}
\tag{16}
\]
where
\[
B_{N,\lambda}(R)
=R^{-E_N}\prod_{j=1}^N(1+R^j)
\frac{k!}{\prod_jm_j!}
\prod_{a=1}^k\frac1{R^{\ell_a}-1}.
\tag{17}
\]
Thus every center mark is contracted together with the determinant before the claimed physical bound is made. No source-only projection is substituted for (5).

The scalar factor in (17) is at most \(2^NR^N\). Also \(k!\le N^k\) and the exact multiplicity denominator is at least one. Therefore
\[
\log B_{N,\lambda}(R_N)
\le C_\kappa\left[N+k\log(N+1)\right].
\tag{18}
\]
Combining (8), (14), and (18), uniformly for \(N\ge2\), \(1\le k\le N\), and \(K\ge0\), proves
\[
\boxed{
\begin{aligned}
\log\|\mathscr J_\lambda\|_{R_N,\le K}
\le{}& C_\kappa\left[
N+k\log(N+1)+Nk
+(Nk)^{1/3}(K+1)^{2/3}
\right]\\
&+\frac{\kappa(N+1)K}{N^2}.
\end{aligned}
}
\tag{19}
\]
Equation (1) is the consequence for \(K\le C_0N^2\), because \(k/N\le(k/N)^{1/3}\).

Now retain the complete prescribed signed assembly within the family
\[
\mathscr S_{N,\le k_N}
=\sum_{\substack{\lambda\vdash N\\\ell(\lambda)\le k_N}}
\mathscr J_\lambda.
\tag{20}
\]
There are at most \(p(N)\le2^{N-1}\) partitions. Triangle inequality is applied to (20) only to obtain its upper bound. The additional logarithmic cost is \(O(N)\). Hence
\[
\boxed{
\log\|\mathscr S_{N,\le k_N}\|_{R_N,\le C_0N^2}
\le C_{\kappa,C_0}\left[
N^2(k_N/N)^{1/3}+k_N\log(N+1)+N
\right]
=o(N^2)
}
\tag{21}
\]
whenever \(k_N=o(N)\). The same upper bound holds for any subfamily of these partitions, with its actual signs and multiplicities. For example, summing every partition whose parts are at least \(L_N\to\infty\) costs at most
\[
\exp\!\left[
C_{\kappa,C_0}\left\{
\frac{N^2}{L_N^{1/3}}
+\frac{N\log(N+1)}{L_N}+N
\right\}
\right],
\tag{22}
\]
provided the family is nonempty. More generally, no lower bound on the individual lengths is required in (21).

These are bounds for all scalar Laurent powers, rather than scalar-support statements. They require no special scalar phase, no divisibility condition on a string length, and no positive-sector replacement of the source. They show that a family with \(o(N)\) total centers cannot itself carry a positive quadratic coefficient pressure through \(H=O(N^2)\). They do not compare a source before projection with a physical period by a lower bound.

## Collective remaining source

For an ordinary \(n\)-variable core \(W=(w_1,\ldots,w_n)\), write \(P=P_1(W)\), \(P^-=P_{-1}(W)\), and use the auxiliary monomial
\[
a=xu,
\qquad y=x^{-1}.
\tag{23}
\]
Here \(q=xuv/p\) continues to denote the original physical dependent fugacity; it is not renamed to \(a\). The full source relative to the complete two-scalar face is
\[
\frac{\operatorname{PE}[(1-x)h(PP^--1)]}
{\operatorname{PE}[(1-x)u(PP^--1)]}
=\operatorname{PE}[E(PP^--1)],
\qquad
E=\frac{(1-x)(1-u)(v-p-q+pq)}{(1-p)(1-q)}.
\tag{24}
\]
This uses the exact identity

\[
h-u=\frac{(1-u)(v-p-q+pq)}{(1-p)(1-q)}.
\]

At the face basis parameters \((a,a^2)\), define the SU-normalized self-Cauchy factor
\[
\begin{aligned}
\mathscr K_a^{SU}(t;W)
&=\frac{\Pi_a(W,tW^{-1})}{\Pi_a(1,t)}
=\operatorname{PE}[(1+a)t(PP^--1)],\\
\Pi_a(A,B)&=\operatorname{PE}[(1+a)AB].
\end{aligned}
\tag{25}
\]
The complete physical virtual alphabet has the locally finite expansion
\[
\frac{E}{1+a}
=(1-x)(1-u)(v-p-q+pq)
\sum_{i,j,k\ge0}(-1)^k p^i q^j a^k
=\sum_\alpha\varepsilon_\alpha t_\alpha.
\tag{26}
\]
Here \(\varepsilon_\alpha\in\{1,-1\}\), and \(t_\alpha\) is one of the sixteen signed numerator monomials with its sign removed, multiplied by \(p^iq^ja^k\). Repetitions may be retained or grouped. Every \(t_\alpha\) has positive original \(H\), so only finitely many factors contribute through any fixed transverse degree. The sign \((-1)^k\) in (26) is an integer coefficient of a virtual alphabet; it is not folded into a monomial before applying Adams operations.

Equations (24)–(26) give the exact collective identity
\[
\boxed{
\operatorname{PE}[E(PP^--1)]
=\prod_\alpha
\mathscr K_a^{SU}(t_\alpha;W)^{\varepsilon_\alpha}.
}
\tag{27}
\]
This retains all source orders and the SU normalization. It also remains an identity after evaluating \(W\) on any actual collection of scalar strings. No additional physical grading or independent fugacity has been introduced.

The distinction from the face insertion is visible already in a single inverse factor. Let \(\operatorname{wt}(\mathrm{adj}_{SU(n)})\) be the adjoint weight multiset, including \(n-1\) zero weights. Then
\[
\boxed{
\mathscr K_a^{SU}(t;W)^{-1}
=\prod_{w\in\operatorname{wt}(\mathrm{adj}_{SU(n)})}
(1-tw)(1-atw).
}
\tag{28}
\]
Its degree in \(t\) is \(2(n^2-1)\). Before the SU cancellation, factoring it by the second gauge alphabet produces two elementary generating factors for each of the \(n\) inverse variables. This requires \(2n\) vertical-strip operations if the bound of batch 59 is applied factor by factor. That estimate supplies a cost \(G_1(r)^{O(n^2)}\), where

\[
G_1(r)=\prod_{j\ge1}\frac{1+r^j}{1-r^j},
\]

already for one inverse self-Cauchy factor. Positive self-Cauchy factors also require products of two arbitrary Macdonald functions in the same gauge alphabet. Thus the bounded number of external-strip operations used for the one-string face does not survive this direct factorwise treatment. This is a limitation of that estimate; it is not a lower bound for the exact signed physical current.

## Limit of a single monomial basis

The full source-completed exterior letter is
\[
b=y+(1-x)h,
\qquad
1-b=(1-y)\Xi,
\qquad
\Xi=1+xh
=\frac{(1+xu)(1+xv)-(1+x)(p+q)}{(1-p)(1-q)}.
\tag{29}
\]
At \(p=1\), with the physical relation imposed, the numerator of \(\Xi\) is
\[
-x(1-u)(1-v),
\tag{30}
\]
which is generically nonzero. The same is true at \(q=1\). Consequently both denominator divisors are genuine. In the original Laurent variables their character directions are those of \(p\) and \(q=xuv/p\), which are not parallel. A single binomial \(1-Q\), with \(Q\) one Laurent monomial, has only parallel character divisors, even when \(Q\) is a nonprimitive power.

It follows that the complete generic physical letter cannot be written as one deformed-Schur letter with all parameters Laurent monomials and with only the denominator \(1-Q\). This statement concerns that precise monomial representation. It does not rule out a different collective basis or cancellation mechanism. Factoring a numerator at one Adams mode into algebraic roots does not supply the required monomial identities at every mode or preserve the original coefficient grading automatically.

Equations (19)–(21) settle the complete four-source assembly when the total number of centers is sublinear. Equations (24)–(30) retain the exact remaining source when that restriction fails. The unresolved family has an extensive number of centers with the full mixed source; in particular, the presence of a few long strings among extensively many short strings does not put a term in (21). The companion face theorem controls part of this complementary family, but the present bounds do not establish the full four-charge scalar capture statement.
