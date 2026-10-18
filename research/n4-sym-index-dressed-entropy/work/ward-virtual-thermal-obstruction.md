# Virtual thermal normalization for the hook generator

The complete hook generator admits an exact native Macdonald factorization, but its positive scalar boundary normalization does not extend coefficientwise. A degree-two coefficient is negative at every strict positive physical parameter point. The factorization nevertheless gives a complete grand-fugacity and complex-hook-disk bound when the thermal and tangential parameters are real. That bound does not control their coefficient norms.

## Exact native factorization

Use the convention of [ward-hook-resummation.md](ward-hook-resummation.md), and set

$$
c_m=h^m(1-(-z)^m),\qquad
Z_c=\prod_{m\geq1}(1-c_m)^{-1},\qquad
Z_h=(h;h)_\infty^{-1},\qquad
F(h,z)=\frac{\operatorname{Tr}(\Psi_c\mathsf R_\xi)}{R_\infty}.
$$

The exact Gaussian Ward formula gives
$F=Z_c\sum_{N\geq0}\xi^N\mathbb E_{U(N)}\Omega[fZZ^{-1}]$, where $f_m=1-(1-q^m)(1-u^m)/(1-c_m)$.
Put $v=-hz$ and define the virtual alphabet $A$ by

$$
\boxed{
A_m=\frac{q^m(1-h^m)+v^m}{1-h^m+v^m}
=q^m+\frac{(1-q^m)v^m}{1-h^m+v^m}.
}
\tag{1}
$$

Then the exact splitting is

$$
f_m=\frac{u^m-h^m}{1-h^m}
+\frac{1-u^m}{1-h^m}A_m.
\tag{2}
$$

The first term supplies the native Macdonald measure with parameters $(h,u)$. For its ordinary dual basis $P_\kappa,Q_\kappa$, define

$$
a_\kappa(A)=[Q_\kappa(X)]\,Q_\kappa[AX],
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},\qquad
D_{N,\kappa}=\prod_{i=1}^{\ell(\kappa)}
\frac{(u^{N-i+1};h)_{\kappa_i}}
{(hu^{N-i};h)_{\kappa_i}}.
$$

Native Cauchy expands the second term in (2) as
$\sum_\kappa P_\kappa(Z)Q_\kappa[AZ^{-1}]$.
Finite orthogonality therefore proves

$$
\boxed{
F(h,z)=\frac{Z_c}{Z_h}
\sum_{N\geq0}\xi^N W_N
\sum_{\ell(\kappa)\leq N}D_{N,\kappa}a_\kappa(A).
}
\tag{3}
$$

The identity first holds formally. It retains the complete original factor $R_\infty$. At $z=0$, $A_m=q^m$ and $a_\kappa(A)=q^{|\kappa|}$, recovering [ward-scalar-pressure-gap.md](ward-scalar-pressure-gap.md). For nonzero $z$, $a_\kappa(A)$ is a diagonal plethystic matrix coefficient; it is not the specialization $Q_\kappa[A]$. The completed factors $W_ND_{N,\kappa}$ remain positive, but the new diagonal need not be positive. Already

$$
a_{(1)}(A)=A_1=\frac{q(1-h)-hz}{1-h-hz}<0
\quad\text{if}\quad
\frac{q}{q+z}<h<\frac1{1+z},\qquad 0<q,z<1.
\tag{4}
$$

Thus the loss of positivity occurs strictly inside the hook vacuum's convergence domain.

## Degree-two obstruction

There is an obstruction in the completed trace itself, independent of the expansion in (3). In degree two,

$$
\widetilde H_{(2)}=s_{(2)}+q s_{(1,1)},\qquad
\widetilde H_{(1,1)}=s_{(2)}+u s_{(1,1)},\qquad
\mathsf K_{(1,1)}=\omega.
$$

Conjugating the two diagonal eigenvalues $R_{(2)},R_{(1,1)}$ by this basis change gives

$$
X_{(1,1)}
=\frac{(1-qu)(R_{(1,1)}-R_{(2)})}{u-q}
=-\frac{\xi(1-\xi)(1-qu)^2}
{(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2)}.
\tag{5}
$$

The last expression also covers $q=u$. Since the hook Schur specialization in degree two is $(1+z)(s_{(2)}+z s_{(1,1)})$, while $[h^2z^2]Z_c=0$, it follows that

$$
\boxed{
[h^2z^2](F-Z_c)
=-\frac{\xi(1-\xi)(1-qu)^2}
{R_\infty(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2)}<0
\qquad(0<\xi,q,u<1).
}
\tag{6}
$$

Consequently neither the whole normalized hook trace nor its remainder from $Z_c$ has nonnegative $h,z$ coefficients, even after all physical parameters are evaluated positively. This excludes a positive expansion that specializes coefficientwise nonnegatively to the hook alphabet. At the origin, the simpler joint witness is $[\xi h^2z](F-Z_c)=-1$. The origin two-row generator has the same $[\xi h^2z]$ witness, by the $k=1$ threshold in [ward-two-row-origin.md](ward-two-row-origin.md).

## Vacuum singularity

For fixed $0<z<1$, the vacuum factor has the exact decomposition

$$
Z_c(h,z)=\frac{C(h,z)}{1-h(1+z)},\qquad
C(h,z)=\prod_{m\geq2}\frac1{1-h^m(1-(-z)^m)}.
\tag{7}
$$

The product $C$ is analytic and nonzero in a disk strictly larger than $|h|\leq(1+z)^{-1}$: one can use any radius smaller than $(1+z^2)^{-1/2}$. Hence the positive real singularity is a genuine simple pole, and

$$
[h^d]Z_c(h,z)
=C\!\left((1+z)^{-1},z\right)(1+z)^d+O(R^{-d})
\quad\text{for some }R>(1+z)^{-1}.
\tag{8}
$$

The vacuum coefficients in $h,z$ are nonnegative: $\Psi_{1-(-z)}$ has Schur matrix entries obtained from $s_\lambda[X+\epsilon zX]=\sum_{\eta,\nu}z^{|\nu|}c^\lambda_{\eta,\nu}s_\eta[X]s_{\nu'}[X]$, whose coefficients are nonnegative. Taking its trace proves the assertion. Thus its coefficient-norm boundary is genuine; a fixed nonzero hook disk cannot coexist with $h\uparrow1$. The positive two-letter vacuum $\prod_m(1-h^m(1+z^m))^{-1}$ has the same nearest pole.

This pole represents the expected hook dimension growth, since $\sum_{b=0}^{d-1}\binom{d-1}{b}z^b=(1+z)^{d-1}$. It is not a counterexample to the desired dimension-normalized bound. It does prevent applying the scalar $h\uparrow1$ pressure argument unchanged on a fixed nonzero $z$ disk.

## Real native slice

There is a useful bound for (3) when $h,u,q$ are real in $[0,1)$ and $h>0$, while $z$ is complex. The stable native Macdonald metric is then positive, and

$$
a_\kappa(A)
=\frac{\langle Q_\kappa,\Psi_AQ_\kappa\rangle_{h,u}}
{\langle Q_\kappa,Q_\kappa\rangle_{h,u}}.
$$

The power sums diagonalize $\Psi_A$. Therefore $|a_\kappa(A)|\leq r^{|\kappa|}$ whenever $|A_m|\leq r^m$ for every $m$.
Fix a hook radius $s>0$ and put

$$
t=\frac{hs}{1-h}<\frac12,\qquad c=\frac{t}{1-t}<1,\qquad r=q+c-qc<1.
$$

For $|z|\leq s$, (1) implies

$$
|A_m|
\leq q^m+(1-q^m)\frac{(hs)^m}{1-h^m-(hs)^m}
\leq q^m+(1-q^m)c^m
\leq(q+c-qc)^m.
\tag{9}
$$

The middle inequality uses $(1-h)^m\leq1-h^m$ and $(1-t)^m\leq1-t^m$. For the last inequality, the event that all $m$ independent trials of type one succeed or all trials of type two succeed is contained in the event that at every site at least one type succeeds, with respective probabilities $q$ and $c$.

Use the positive scalar native expansion at parameter $q=r$. Since $0<R_\lambda(\rho;r,u)\leq1$ for $0<\rho<1$, and
$|Z_c/Z_h|\leq\prod_m(1-h^m)/(1-h^m-(hs)^m)$, (3) yields

$$
\boxed{
\sum_{N\geq0}\rho^N\bigl|[\xi^N]F(h,z)\bigr|
\leq\frac{Z_2(h,s)}{R_\infty(\rho;r,u)},\qquad
Z_2(h,s)=\prod_{m\geq1}\frac1{1-h^m-(hs)^m},\qquad |z|\leq s.
}
\tag{10}
$$

In particular, if $h(1+3s)\leq1$, then $t\leq1/3$ and one may replace $r$ by $(1+q)/2$. This produces a prefactor independent of $h,s$ on that region. Cauchy extraction on a slightly larger $z$ circle gives a joint $\xi,z$ coefficient norm on smaller hook disks.

The reality of $h,u$ is essential to the positive metric used here, and the factor $1-q^m$ in (9) uses real $q$. The estimate gives no coefficient norm in $h,q,u$ and therefore no fixed-degree character theorem. The exact factorization supplies a global scalar domination on this real slice; the remaining problem is a cancellation-preserving extension to the required joint coefficient norm, not an absent scalar normalization.

For the first mode the loss under separate absolute coefficients is exact, with $h$ kept real:

$$
A_1=q-(1-q)\sum_{k\geq1}\left(\frac{hz}{1-h}\right)^k,
\qquad
\|A_1\|_{q,Q;z,s}=Q+(1+Q)\frac{t}{1-t}.
\tag{11}
$$

This exceeds one as soon as $Q>1-2t$. Thus any fixed $t>0$ loses the scalar activity radius when $Q$ approaches one under this coefficientwise majorant. This is an obstruction to that particular positive-metric continuation; it is not an obstruction to the complete hook trace, which can cancel these coefficients.
