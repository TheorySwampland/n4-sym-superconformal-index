# Determinant Bockstein tower and PBW uncurving

Date: 2026-10-23. The determinant cancellation from batch 33 extends to every loop degree at least two and every mixed determinant coefficient. Its nonboundary certificate is one explicit Koszul cycle. These parameter Bocksteins cannot reach the generic odd cohomology, because their images are parameter torsion. Separately, the framed PBW complex admits an exact correction of its curved de Rham operator using one additional odd variable. An explicit conjugacy identifies the corrected complex with the quotient by the central PBW scalar, so this correction supplies no new positivity theorem. The full relative curvature also has a constant-current residue which rules out a correction using only Koszul contractions by the source positions. The derivations are new and await separate review.

## All-loop determinant pair

Use the full cochain differential and parameter conventions of [the rank-two Bockstein calculation](ward-native-rank-two-trace-bockstein-33.md). Fix $a\in\mathbb C^\times\setminus\{1\}$ and $\kappa\in\mathbb C^\times$, and let $b$ vary. For $N\ge2$, $1\le p<N$, and $m\ge0$, put

$$
D_{N,p,m}=[t^m s^{N-p}]\det(X(t)+sY(t)).
\tag{1}
$$

Every $D_{N,p,m}$ is closed at $b=a$. With

$$
[j]_{a,b}=\sum_{k=0}^{j-1}a^{j-1-k}b^k,
$$

its divided differential is the polynomial expression

$$
\begin{aligned}
\Omega_{N,p,m,b}
={}&-[t^m s^{N-p}]\,s\operatorname{Tr}\!\left(
\operatorname{adj}(X(t)+sY(t))Y(t)
\sum_{j=1}^m[j]_{a,b}t^j c_j\right),\\
d_bD_{N,p,m}={}&(b-a)\Omega_{N,p,m,b},
\qquad d_b\Omega_{N,p,m,b}=0.
\end{aligned}
\tag{2}
$$

The even and odd elements in (2) have the same tridegree $q^pu^{N-p}h^m$. The second equality follows from $d_b^2=0$ and the absence of $(b-a)$-torsion in the chain modules.

For $N=2,p=1$, use the diagonal quotient from the preceding note. Its images at $b=a$ are

$$
\overline D_m=\sum_{i=0}^m x_i y_{m-i},
\qquad
\overline\Omega_{m,a}
=\sum_{j=1}^m j a^{j-1}\gamma_j
\sum_{i=0}^{m-j}x_i y_{m-j-i}.
\tag{3}
$$

The quotient has no negative cohomological degree, so every nonzero $\overline D_m$ is a nonboundary. To certify the odd class in all degrees at once, dualize its fixed $xy$-bidegree. The resulting chain complex is the Koszul complex over $\mathbb C[z,w]$ on

$$
f_j=(1-a^j)z^j-(1-b^j)w^j,
\qquad j\ge1,
\tag{4}
$$

with exterior generator $e_j$ of loop degree $j$. The pairing uses $x_i y_k$ dual to $z^i w^k$, and $\gamma_j$ dual to $e_j$. Each fixed loop degree is finite, so this duality requires no completion choice.

At $b=a$, the identity

$$
f_2=(1+a)(z+w)f_1
$$

shows that

$$
Z_m=z^{m-2}\bigl(e_2-(1+a)(z+w)e_1\bigr),
\qquad m\ge2,
\tag{5}
$$

is a Koszul cycle. Its pairing with (3) is

$$
\langle\overline\Omega_{m,a},Z_m\rangle
=2a-2(1+a)=-2.
\tag{6}
$$

Hence every $\Omega_{2,1,m,a}$, $m\ge2$, is nonzero in the full cohomology. This certificate remains valid at $a=-1$; the exclusion of that value in the original degree-two functional was unnecessary for this stronger argument.

Adding $p-1$ constant $X$ eigenlines and $N-p-1$ constant $Y$ eigenlines gives the same chain map as in [the determinant extension](ward-native-rank-two-trace-bockstein-33.md#determinant-extension). Projection to spectator multidegree one reduces the pairing to (6). Consequently both classes in (2) survive at $b=a$ for every $N,p$ and $m\ge2$.

For each fixed $N,p$, these classes give an explicit graded comparison

$$
\operatorname{span}\{[\Omega_{N,p,m,a}]:m\ge2\}
\hookrightarrow
\operatorname{span}\{[D_{N,p,m}]:m\ge0\},
\qquad [\Omega_{N,p,m,a}]\longmapsto[D_{N,p,m}].
\tag{7}
$$

Its cokernel on the displayed spans has one basis element in each of loop degrees zero and one. No assertion that these spans exhaust full cohomology, or form modules under an additional multiplication, is needed.

## Normal form near equal speed

The quotient calculation admits a complete local normal form. Work over
$R=\mathbb C[b]_{(b-a)}$ and put $\varepsilon=b-a$. Since $1-b$ is a unit, eliminate the regular first equation in (4) by

$$
w=\lambda z,\qquad \lambda=\frac{1-a}{1-b}.
$$

The remaining equations are $g_j(b)z^j$, where

$$
g_j(b)=1-a^j-(1-b^j)\lambda^j,
\qquad
g_2(b)=-\frac{2(1-a)}{1-b}\varepsilon.
\tag{8}
$$

Every $g_j$ vanishes at $b=a$, and $g_2/\varepsilon$ is a unit. For $j\ge3$, the triangular generator change

$$
e'_j=e_j-\frac{g_j(b)}{g_2(b)}z^{j-2}e_2
\tag{9}
$$

is defined over $R$ and makes $e'_j$ closed. Thus, after the regular first equation is contracted, the quotient is

$$
K_{R[z]}\!\left(-\frac{2(1-a)}{1-b}\varepsilon z^2\right)
\otimes\Lambda(e'_3,e'_4,\ldots).
\tag{10}
$$

This is an exact normal form in each finite loop degree. Its first parameter Bockstein sends $e_2$ to $-2z^2$ and kills the other displayed exterior generators. Dualizing explains the entire tower (7). The extra closed exterior generators in (10) also show why the diagonal quotient alone does not imply concentration of any full generic complex.

## Parameter torsion boundary

Let $C_R$ be any finite complex of free modules over an integral parameter ring $R$, and let $0\ne\varepsilon\in R$. In the coefficient sequence

$$
0\longrightarrow C_R\xrightarrow{\varepsilon}C_R
\longrightarrow C_R/\varepsilon C_R\longrightarrow0,
$$

the connecting map has image in $\ker(\varepsilon:H(C_R)\to H(C_R))$. Thus every such image vanishes after tensoring with $\operatorname{Frac}(R)$. Higher parameter Bocksteins are similarly supported by parameter torsion. Taking sums or extensions of these torsion contributions cannot produce a nonzero generic fiber.

Applied to (2), the universal odd classes give copies of $R/(\varepsilon)$ in $H^1(C_R)$, one in each loop degree $m\ge2$. Their nonzero specialization is certified by (6), and $\varepsilon\Omega=dD$. This identifies exactly what the determinant construction controls.

In contrast, [the batch-32 framed theorem](ward-native-coupled-current-odd-obstruction-32.md#statement) supplies nonzero odd cohomology over $\mathbb C(a,b,\kappa)$ in some fixed finite source and tridegree for every $N\ge4$. Parameter-torsion comparisons alone cannot reach that nonzero generic sector. This is a limitation of the proposed comparison, not a negative Euler coefficient.

## Exact PBW uncurving

Use the relative PBW chain model of [the one-odd current note](ward-native-pbw-cyclic-source-33.md). Work with total parity, writing $d$ for its odd Chevalley–Eilenberg differential, $B$ for the odd PBW de Rham operator, and

$$
D=dB+Bd.
\tag{11}
$$

Here $B^2=d^2=0$, so $D$ commutes with both $d$ and $B$. The operator $B$ lowers thermal degree by one, and $D$ does likewise while preserving parity. Let $c$ be the constant scalar PBW generator of weight $q$. It is closed, is central for the adjoint action, and satisfies $Bc=0$ in the relative complex. Consequently $D(c\,v)=cD(v)$.

Adjoin one odd variable $\theta$ of weight $q$, independent of the original matrix Koszul variable $\Theta$. Define

$$
\boxed{\qquad
Q=d+cB+\theta D-c\partial_\theta.
\qquad}
\tag{12}
$$

Every term is odd and preserves $q,u,h$. The square of $d+cB$ is $cD$, while the anticommutator of $\theta D$ and $-c\partial_\theta$ is $-cD$. All other terms cancel or vanish. Hence $Q^2=0$.

This is a genuine finite correction, but its complete interpretation is elementary. The even operator $\theta B$ squares to zero. Set

$$
U=1+\theta B,\qquad U^{-1}=1-\theta B.
$$

Then

$$
\boxed{\qquad
Q=U(d-c\partial_\theta)U^{-1}.
\qquad}
\tag{13}
$$

Indeed, $[\theta B,d]=\theta D$ and
$[\theta B,-c\partial_\theta]=cB$; the next commutators vanish. The corrected complex is therefore the ordinary Koszul cone of multiplication by $c$.

The original chain complex is $\mathbb C[c]\otimes C'$ with differential independent of $c$. Thus

$$
H(C[\theta],Q)\cong H(C/(c),d),
\qquad
\chi(C[\theta],Q)=(1-q)\mathcal F_{N,r}.
\tag{14}
$$

The construction removes exactly the known central scalar factor. It does not discard a contractible weight-zero pair, and it does not alter the persistent odd cohomology carried by $C'$. Its extra Euler factor is $1-q$, not a source-position factor $1-h$.

## Relative constant-current residue

There is a further obstruction to an attempted uncurving using only the $2r$ source-position variables. The full curvature includes constant-current terms. Their removal from the exterior relative chain factor does not remove their action on the coefficient representation.

For one source, identify its constant tensor space with $\operatorname{End}V$. Let $\{T_A\}$ be a trace-orthonormal basis of $\mathfrak{sl}_N$, and let $X_{0,A}$ denote the corresponding zero-mode PBW generator. The relative invariant chain

$$
F=\sum_{A,B}X_{0,A}\otimes(T_Bt)\otimes[T_A,T_B]
\tag{15}
$$

has PBW degree one and positive-current chain degree one. On constants, the source action is $T\cdot M=[T,M]$. The complete curvature identity therefore gives

$$
\begin{aligned}
DF
&=\sum_{A,B}(T_Bt)\otimes[T_A,[T_A,T_B]]\\
&=2N\sum_B(T_Bt)\otimes T_B\ne0.
\end{aligned}
\tag{16}
$$

No positive PBW mode occurs in (15), so no positive-mode source term contributes. Equation (16) is independent of the source positions $z,w$, and remains nonzero at $z=w=0$. Both sides are constant-group invariants in the relative chain space. This does not contradict the positive-mode formula in the preceding note, which explicitly concerned inputs involving only positive PBW modes.

In particular, $D$ does not take values in the ideal $(z,w)$ globally. More generally, one cannot cancel $cD$ by an ansatz whose additional odd variables have Koszul contractions only by $z_i,w_j$, and whose remaining correction terms contain those odd variables. Reducing modulo all source positions and setting the extra odd variables to zero leaves $cD$, which is nonzero by (16); contractions by positions cannot contribute a compensating constant term. Additional coefficient data or a correction already nonzero at the source origin would be necessary.

The all-loop comparison (7), the exact corrected differential (12), and the residue (16) leave the same central task: a comparison for the generic odd part of the complete Euler complex. None of these constructions proves coefficient positivity beyond the stated determinant subspace.
