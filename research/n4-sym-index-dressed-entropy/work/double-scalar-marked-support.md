# Double scalar marked support

Date: 2026-10-18. The four color assignments of two axis triples form a genuine obstruction to estimating the complete deficit-four current one marked-support pattern at a time. Their color-confluent sum has a nonzero double pole when the two original roots coincide. The complete fixed-deficit current has a quadratic zero there, so additional cluster-size assignments must participate in the cancellation. This note proves the double-pole coefficient, identifies its collision-profile partners, and records one exact rational check of the enlarged group. It gives no growing-deficit norm estimate.

## Convention

Use the full scalar kernel

$$
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{1}
$$

For a Young diagram $\lambda$, write $a_\lambda(i,j)$ and $\ell_\lambda(i,j)$ for the arm and leg of its box $(i,j)$, with the southwest box numbered $(0,0)$. Its physical activity is

$$
A_\lambda(t,u)=
\frac{(1-tu)\displaystyle\prod_{(i,j)\in\lambda\setminus\{(0,0)\}}
(1-t^{-i}u^{-j})(1-t^{i+1}u^{j+1})}
{\displaystyle\prod_{(i,j)\in\lambda}
(1-t^{a_\lambda(i,j)+1}u^{-\ell_\lambda(i,j)})
(1-t^{-a_\lambda(i,j)}u^{\ell_\lambda(i,j)+1})}.
\tag{2}
$$

This is $A_\lambda=c_{\rm sc}^{|\lambda|}C_\lambda$ in [double-scalar-common-circle.md](double-scalar-common-circle.md). It includes the scalar normalization of every box. For two diagrams and the root ratio $z=v_1/v_2$, put

$$
K_{\lambda,\mu}(z;t,u)=
\prod_{(i,j)\in\lambda}\prod_{(k,l)\in\mu}
Q_{t,u}(z t^{i-k}u^{j-l}).
\tag{3}
$$

Let $R=(3)$ and $C=(1,1,1)$. With $v_2=1$ and $v_1=z$, define the four-term axis density

$$
\mathcal H_{\rm ax}(z;t,u;F)=
\sum_{\lambda,\mu\in\{R,C\}}
A_\lambda A_\mu K_{\lambda,\mu}(z;t,u)
F\!\left(z\lambda(t,u)\cup\mu(t,u)\right),
\tag{4}
$$

where $\lambda(t,u)=\{t^iu^j:(i,j)\in\lambda\}$. The insertion $F$ is symmetric and holomorphic near the relevant alphabets and may depend holomorphically on $t,u$. Frozen spectator alphabets and their full interactions may be included in $F$, provided they are holomorphic in this neighborhood. The choice $v_2=1$ is a local scale convention; it introduces no integration or abelian normalization.

Equation (4) is a density for two specified root slots. Its cluster sizes are $3+3$, hence its deficit is four. There is no $1/2!$ in (4); the complete two-center integral has its usual Weyl factor $1/2!$. No auxiliary-label factor is omitted.

## Kernel specialization

Fix generic $q\ne0$, set $t=q$, and take $u\to q$. All four pair kernels in (4) specialize to the same rational function. Direct cancellation of the nine full factors (1) gives

$$
\boxed{
K_0(z;q)=K_{R,R}(z;q,q)
=\frac{(z-q^2)(z-q^4)(q^2z-1)(q^4z-1)}
{q^4(z-q)^2(qz-1)^2}.
}
\tag{5}
$$

In particular,

$$
\kappa(q):=K_0(1;q)
=\frac{(q+1)^4(q^2+1)^2}{q^4}\ne0
\tag{6}
$$

at generic $q$. The apparent small-return factors $(1-q^3z)(1-q^3/z)$ and the apparent diagonal factors $(1-z)(1-z^{-1})$ cancel against mixed factors in the full kernel. Thus the isolated kernel does not retain a quadratic root-diagonal zero after setting $t=u$. Its activities are singular at that specialization and cannot be omitted when taking the limit.

## Color-confluent principal part

Put $\epsilon=u-q$ and define $B_R=\epsilon A_R$, $B_C=\epsilon A_C$. Formula (2) gives

$$
B_R(q)=b(q),\qquad B_C(q)=-b(q),\qquad
b(q)=\frac{(q+1)^2(q^2+1)}q.
\tag{7}
$$

At generic $z$, the complete axis family in (4) is a twice-confluent color divided difference. Its apparent $\epsilon^{-2}$ and $\epsilon^{-1}$ principal parts cancel, and its finite value is

$$
\mathcal H_{\rm ax}(z;q,q;F)
=\frac12\sum_{\lambda,\mu\in\{R,C\}}
\left.\partial_u^2\left[
B_\lambda B_\mu K_{\lambda,\mu}
F\!\left(z\lambda(t,u)\cup\mu(t,u)\right)
\right]\right|_{t=u=q}.
\tag{8}
$$

One can check the cancellation before taking any root limit. At $u=q$, all four evaluated alphabets coincide, while the activity principal parts have opposite signs. The first derivative of the evaluated alphabet splits into a contribution from each root slot; every such term is multiplied by the zero sum of the activity principal parts in the other slot. The same cancellation holds for the first derivative of the cross-kernel: differentiating its pair-product logarithm gives a common explicit-parameter term plus a term from each slot. This proves the claimed cancellation for holomorphic parameter-dependent $F$ as well as for $F=1$.

For completeness, the kernel derivatives needed for the root principal part are

$$
\lim_{z\to1}(z-1)\,
\left.\partial_u\log K_{\lambda,\mu}(z;q,u)\right|_{u=q}=0,
\tag{9}
$$

and

$$
\lim_{z\to1}(z-1)^2\,
\left.\partial_u^2\log K_{\lambda,\mu}(z;q,u)\right|_{u=q}
=
\begin{cases}
2/q^2,&\lambda=\mu,\\
0,&\lambda\ne\mu.
\end{cases}
\tag{10}
$$

These identities follow term by term from (1) and (3). For a factor $1-q^A u^Bz^Z$, $Z\in\{1,-1\}$, only $A+B=0$ contributes to these root principal parts. Its contributions to the limits in (9) and (10) are respectively $B/(qZ)$ and $-B^2/q^2$, multiplied by its numerator or denominator sign. Summing the nine pair factors gives (9)–(10). The first logarithmic derivative has at most a simple root pole, so (9) also says it is regular there.

Consequently the only double-root-pole contribution in (8) comes from (10). With

$$
\mathcal A_0=\{1,1,q,q,q^2,q^2\},
\tag{11}
$$

the exact result is

$$
\boxed{
\lim_{z\to1}(z-1)^2\mathcal H_{\rm ax}(z;q,q;F)
=\frac{2(q+1)^8(q^2+1)^4}{q^8}\,F(\mathcal A_0;q,q).
}
\tag{12}
$$

Indeed, the coefficient is $2\kappa(q)b(q)^2/q^2$. Holomorphic source derivatives in (8) cannot remove this coefficient. The coefficient of $(z-1)^{-1}$ can also involve the first root-normal jet of $F$ through the expansion of its common alphabet. A proposed cancellation for arbitrary $F$ must therefore preserve the full source and the relevant jets, not merely match a numerical coefficient for $F=1$.

## Cross-support partner

At $t=u=q$, the multiplicities of the powers $(1,q,q^2)$ in (11) are $[2,2,2]$. Besides the four axis-pair assignments, the same profile is realized by a singleton and any one of

$$
(3,2),\qquad (3,1,1),\qquad (2,2,1),
\tag{13}
$$

in either root slot. Each five-box diagram in (13) has profile $[1,2,2]$. These six assignments have cluster sizes $1+5$ or $5+1$ and still have deficit four. Together with (4), they form the ten-term collision-profile group.

This identifies the necessary cross-support candidates; it is not, by itself, a proof that their complete principal jets cancel for every holomorphic source. The complete fixed-deficit density has a quadratic root-diagonal zero: by [double-scalar-outward-current.md](double-scalar-outward-current.md), it is $c_{\rm sc}^N\mathscr Q_r a_D$, with $a_D$ holomorphic on a common thin annulus and $\mathscr Q_r$ carrying the quadratic zero. Equation (12) proves that the restricted four-term family cannot inherit this property. A grouping confined to two three-box supports is therefore insufficient.

As an exact rational verification, take $F=1$ and $q=2$, apply (8) to the axis terms, and apply the analogous second-order coefficient extraction to the six additional terms. The axis double-pole coefficient is

$$
\frac{4100625}{128}.
\tag{14}
$$

The ten-term sum instead factors as

$$
-\frac{27(z-1)^2P_{16}(z)}
{12544(z-8)^4(z-4)(z-2)^4(2z-1)^4(4z-1)(8z-1)^4},
\tag{15}
$$

where $P_{16}(z)=\sum_{j=0}^7p_j(z^j+z^{16-j})+p_8z^8$, with the exact coefficient list

```text
(2337598865408, -128697022742528, 2956735059296256,
 -37093930085723136, 279203843171347776, -1308013156797264288,
 3849826062085731328, -7188657093083987380, 8731394232362831925).
```

This polynomial is nonzero at $z=1,8,1/8$. Thus this particular exact check restores the quadratic diagonal zero and has fourth-order outgoing poles at $z=8,1/8$. It is a finite check at $q=2$, not a general source-jet cancellation proof or a bound in a physical cubic neighborhood.

The obstruction (12) is the conclusion used here. A determinant or Cauchy-forest identity for an isolated one-color return factor does not control the full two-color current unless the cross-support regrouping, its source jets, and its resulting return multiplicities have first been supplied.
