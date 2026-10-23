# Full-nome source resummation on the three-hook sector

Date: 2026-10-23. Batch 34. The $(3,3)$ source hook has an exact six-coordinate factorization at zero auxiliary nome. At the complete physical nome, an exact pole expansion retains every alphabet level. Its dominant triple-pole block multiplies the zero-nome factorization by one explicit nonzero amplitude; the error is exponentially small in the shortest outer arm or leg. Extending through every fixed alphabet prefix determines the full source's absolute Schur-character variation rate exactly as $1.1066903578\ldots$. The same exponential rate occurs as a limsup after the actual stable character contraction. Consequently the complete character decomposition cannot be summed absolutely with a rank-uniform bound. This identifies necessary signed cancellation and does not prove growth of the physical index. The deductions await separate review.

## Exact three-hook coefficient

Use the complete virtual alphabet $Y=A-B$ from [the source filtration](one-nome-source-superhook-33.md), with

$$
p_m(Y)=\frac{3x^m-3x^{2m}-q^m(1-p^m)}{1-q^m}.
\tag{1}
$$

At $q=0$ with $x,p$ formally fixed, write $Y_0=3x-3x^2$. Its Schur coefficient vanishes unless $\lambda_4\le3$. If $\lambda$ also contains the $3\times3$ square, define

$$
\alpha=(\lambda_1-3,\lambda_2-3,\lambda_3-3),\qquad
\beta=(\lambda'_1-3,\lambda'_2-3,\lambda'_3-3).
\tag{2}
$$

These are arbitrary partitions with at most three parts, and $d=|\lambda|=9+|\alpha|+|\beta|$. Put

$$
d_3(\alpha)=
\frac{(\alpha_1-\alpha_2+1)(\alpha_1-\alpha_3+2)
(\alpha_2-\alpha_3+1)}2.
\tag{3}
$$

The [Berele–Regev factorization](https://doi.org/10.1016/0001-8708(87)90007-7), followed by the ordinary three-variable Weyl dimension formula, gives

$$
\boxed{
s_\lambda(Y_0)
=(x-x^2)^9x^{|\alpha|}(-x^2)^{|\beta|}
d_3(\alpha)d_3(\beta).
}
\tag{4}
$$

The minus sign belongs to the odd alphabet. At the physical $x=ir$, $r=e^{-1.3}$, this becomes

$$
\boxed{
s_\lambda(Y_0)
=(r^2+ir)^9 i^{|\alpha|}r^{|\alpha|+2|\beta|}
d_3(\alpha)d_3(\beta).
}
\tag{5}
$$

Thus the legs have positive weights, and the remaining phase is exactly the four-periodic arm phase $i^{|\alpha|}$, apart from a common prefactor.

There is also an exact finite-coordinate generating function. Write the arm gaps as $u=\alpha_1-\alpha_2$, $v=\alpha_2-\alpha_3$, $w=\alpha_3$. Then

$$
\sum_{u,v,w\ge0}\frac{(u+1)(v+1)(u+v+2)}2
U^uV^vW^w
=\frac{1-UV}{(1-U)^3(1-V)^3(1-W)}.
\tag{6}
$$

Applying (6) separately to the arm and leg gaps sums the uncontracted six-coordinate coefficient (4) as a product of two rational functions. The substitutions are $(U,V,W)=(x,x^2,x^3)$ for the arms and $(-x^2,x^4,-x^6)$ for the legs. Arbitrary marking variables can be retained in these substitutions. In the physical trace, the factor $\operatorname{Tr}(D_N\mathsf K_\lambda)$ remains coupled to these coordinates and cannot be replaced by a product of one-hook traces.

## Complete generating function

Let $\mathcal H$ and $\mathcal E$ be the complete and elementary generating functions of the entire alphabet (1):

$$
\begin{aligned}
\mathcal H(z)&=\exp\sum_{m\ge1}\frac{p_m(Y)}m z^m
=\frac{(x^2z;q)_\infty^3(qz;q)_\infty}
{(xz;q)_\infty^3(pqz;q)_\infty},\\
\mathcal E(z)&=\mathcal H(-z)^{-1}.
\end{aligned}
\tag{7}
$$

For Frobenius hook coordinates $(a\mid b)$, define

$$
\mathcal K(u,v)=\sum_{a,b\ge0}s_{(a\mid b)}(Y)u^av^b
=\frac{\mathcal H(u)\mathcal E(v)-1}{u+v}.
\tag{8}
$$

The apparent divisor $u+v=0$ is removable away from the individual poles, since $\mathcal E(v)=1/\mathcal H(-v)$. Giambelli is the finite exact source identity

$$
s_\lambda(Y)=\det\bigl[s_{(a_i\mid b_j)}(Y)\bigr]_{i,j=1}^{\delta},
\qquad
a_i=\lambda_i-i,\quad b_i=\lambda'_i-i,
\tag{9}
$$

where $\delta$ is the Durfee size. This determinant concerns the source coefficients. It does not factor the contracted trace functional.

## Exact full-nome pole expansion

Now impose the physical balancing $pq=x^3$. The generating function obeys

$$
\frac{\mathcal H(qz)}{\mathcal H(z)}
=\frac{(1-xz)^3(1-pqz)}{(1-x^2z)^3(1-qz)}
\longrightarrow\frac1q\qquad(z\to\infty).
\tag{10}
$$

On circles whose radii increase geometrically by $|q|^{-1}$ and avoid the pole orbits, iteration of (10) gives

$$
\mathcal H(z)=O(|z|^{-1}),\qquad
\mathcal E(z)=O(|z|).
\tag{11}
$$

For completeness, after removing the limiting factor $1/q$ from (10), its remaining factor is $1+O(|z|^{-1})$. Along a geometric orbit these errors have summable absolute values. The resulting products are uniformly bounded on any fixed starting circle that avoids the finitely many pole radii modulo $|q|^\mathbb Z$. This proves (11), including the uniformity needed for contour enlargement.

Let

$$
\mathcal U=\{(xq^k)^{-1},(pq^{k+1})^{-1}:k\ge0\},
\qquad
\mathcal V=\{-(x^2q^l)^{-1},-(q^{l+1})^{-1}:l\ge0\}.
\tag{12}
$$

The first orbit in each set has triple poles and the second has simple poles. At the stated physical point these pole sets have no internal collision or cancellation with the numerator. Their opposite pole radii are uniformly separated after division by the larger radius. This follows from the distinct radial exponents modulo $|q|^\mathbb Z$; here $\log|x|/\log|q|=17/50$ and $\log|p|/\log|q|=1/50$.

For $a\ge0$ and $b\ge1$, the exact full coefficient is

$$
\boxed{
s_{(a\mid b)}(Y)
=\sum_{u_0\in\mathcal U}\sum_{v_0\in\mathcal V}
\operatorname*{Res}_{u=u_0}\operatorname*{Res}_{v=v_0}
\frac{\mathcal H(u)\mathcal E(v)}
{(u+v)u^{a+1}v^{b+1}}.
}
\tag{13}
$$

Each summand is a finite derivative of order at most two in either coordinate. To derive (13), enlarge first the $u$ contour in (8), using its $O(u^{-1})$ behavior for fixed $v$. Each resulting pole part is a linear combination of $\mathcal E(v)/(u_0+v)^j$, $1\le j\le3$. This is $O(1)$ along the large $v$ circles, so its coefficient contour has vanishing outer contribution when $b\ge1$. The two contour enlargements contribute two minus signs. The term $-1/(u+v)$ has no pole at the selected pair and hence contributes no double residue.

The double series is absolutely convergent. Small relative contours around the two base pole types, followed by the scaling $u=q^{-k}\widehat u$, $v=q^{-l}\widehat v$, bound a residue term by

$$
C_{a,b}|q|^{k(a+1)+l(b-1)+\max(k,l)}.
\tag{14}
$$

The final exponent comes from the uniform bound for $(u+v)^{-1}$. For $a\ge0,b\ge1$, summing separately over $k\ge l$ and $l>k$ proves convergence. Thus no unordered conditionally convergent residue sum is being substituted for the source.

The boundary hook is retained separately:

$$
\boxed{
s_{(a\mid0)}(Y)=h_{a+1}(Y)
=-\sum_{u_0\in\mathcal U}
\operatorname*{Res}_{u=u_0}\frac{\mathcal H(u)}{u^{a+2}}.
}
\tag{15}
$$

Equations (9), (13), and (15) give an exact finite determinant of complete nome sums for every fixed Durfee size. In particular they retain all six arm and leg coordinates of the Durfee-three sector, including a zero final leg.

## Dominant triple-pole block

Separate the zero-nome generating function from its full tail:

$$
\mathcal H_0(z)=\frac{(1-x^2z)^3}{(1-xz)^3},\qquad
T(z)=\frac{\mathcal H(z)}{\mathcal H_0(z)}
=\frac{(x^2qz;q)_\infty^3(qz;q)_\infty}
{(xqz;q)_\infty^3(pqz;q)_\infty}.
\tag{16}
$$

Let $\mathcal K_{00}$ be the part of (8) principal at both $u=x^{-1}$ and $v=-x^{-2}$. If $\mathcal K_0$ denotes the kernel for $Y_0$, then

$$
\mathcal K(u,v)
=\frac{T(u)}{T(-v)}\mathcal K_0(u,v)
+\frac{T(u)/T(-v)-1}{u+v}.
\tag{17}
$$

The second term is regular at the two selected poles. The kernel $\mathcal K_0$ is proper in both variables and has only these triple poles. Multiplication by $T(u)$ on the three-dimensional principal-part space has an upper triangular matrix with diagonal $T(x^{-1})$. The corresponding matrix in $v$ has diagonal $T(x^{-2})^{-1}$. Therefore, for any three distinct arm coordinates and three distinct leg coordinates,

$$
\boxed{
\det\bigl[[u^{a_i}v^{b_j}]\mathcal K_{00}\bigr]_{i,j=1}^3
=\mathcal A_q\,s_\lambda(Y_0),
\qquad
\mathcal A_q=\left[\frac{T(x^{-1})}{T(x^{-2})}\right]^3.
}
\tag{18}
$$

This is an exact statement about the dominant pole block, not merely its leading polynomial degree. Its amplitude is

$$
\boxed{
\mathcal A_q=
\left[
\frac{(xq;q)_\infty^3(q/x;q)_\infty^4(pq/x^2;q)_\infty}
{(q;q)_\infty^6(pq/x;q)_\infty(q/x^2;q)_\infty}
\right]^3\ne0.
}
\tag{19}
$$

At physical balance the last two $pq$ arguments become $x$ and $x^2$. Every product argument in (19) has modulus below one, proving nonvanishing. Numerically, only as a diagnostic,

$$
\mathcal A_q\simeq1.7000595250-0.4510026478i.
$$

## Uniform bulk error

For $\lambda$ as in (2), put $m=\min(\alpha_3,\beta_3)$. At the physical target there is a fixed constant $C$ such that

$$
\boxed{
s_\lambda(Y)
=\mathcal A_qs_\lambda(Y_0)
\left[1+\varepsilon_\lambda\right],
\qquad
|\varepsilon_\lambda|\le C(d+1)^{12}3^{-m}.
}
\tag{20}
$$

To see this, write $Q=|q|$ and choose coefficient contours of radii

$$
R_u=r^{-2},\qquad R_v=\frac9{10Q}.
\tag{21}
$$

Inside these circles, $\mathcal H$ has only its dominant triple pole and $\mathcal E$ has only its dominant triple pole. After subtracting the appropriate principal parts, the other pieces are analytic on slightly larger disks. Standard Cauchy estimates give, for $k_{ab}=[u^av^b]\mathcal K$ and $k^{00}_{ab}=[u^av^b]\mathcal K_{00}$,

$$
\begin{aligned}
|k_{ab}-k^{00}_{ab}|
\le C\big[&(a+1)^2r^aR_v^{-b}
+(b+1)^2r^{2b}R_u^{-a}
+R_u^{-a}R_v^{-b}\big].
\end{aligned}
\tag{22}
$$

The normalized geometric ratios are

$$
\frac1{rR_u}=r<\frac13,
\qquad
\frac1{r^2R_v}=\frac{10Q}{9r^2}<\frac13.
\tag{23}
$$

The second strict inequality follows already from $r>0.272$ and $Q<0.0219$, and is checked in the author certificate. Expanding the $3\times3$ determinant difference, at least one entry comes from (22). After removing the common factor $r^{\sum_i a_i+2\sum_jb_j}$, the resulting error is at most $C(d+1)^{12}3^{-m}$. The modulus of the similarly normalized zero-nome determinant is

$$
|1-x|^9d_3(\alpha)d_3(\beta)\ge|1-x|^9>0.
$$

Dividing by this expression and by the fixed nonzero amplitude proves (20). In particular the relative error tends to zero whenever $m$ grows linearly with $d$, or sufficiently faster than $\log d$. No approximation is asserted merely because $d$ is large while an outer arm or leg remains short; those boundary families are still covered by the exact expansion (13)–(15).

## Absolute character variation already grows in Durfee three

Define the full physical source variation

$$
M_d=\sum_{\lambda\vdash d}f^\lambda|s_\lambda(Y)|.
\tag{24}
$$

Consider the explicit family

$$
\lambda(a,b)=((a+3)^3,3^b),\qquad d=3a+3b+9.
\tag{25}
$$

It has $\alpha=(a,a,a)$, $\beta=(b,b,b)$, hence $d_3(\alpha)=d_3(\beta)=1$. The Frobenius hook-length formula is

$$
f^{\lambda(a,b)}
=\frac{4d!}
{\displaystyle\prod_{i=0}^2(a+i)!(b+i)!
\prod_{i,j=0}^2(a+b+i+j+1)}.
\tag{26}
$$

Choose $a+b=n$ and $a/n\to t\in(0,1)$. Stirling's formula gives

$$
\frac1d\log f^{\lambda(a,b)}\longrightarrow
\log3-t\log t-(1-t)\log(1-t).
$$

Equations (4), (20), and the nonzero amplitude then imply

$$
\lim_{n\to\infty}
\bigl(f^{\lambda(a,b)}|s_{\lambda(a,b)}(Y)|\bigr)^{1/d}
=3e^{-t\log t-(1-t)\log(1-t)}r^{2-t}.
\tag{27}
$$

The maximum occurs at $t=1/(1+r)$ and equals $3r+3r^2$. Consequently

$$
\boxed{
\limsup_{d\to\infty}M_d^{1/d}
\ge3r+3r^2
=1.0404161137\ldots>1.
}
\tag{28}
$$

This already concerns the complete physical source, not only its zero-nome specialization. A bound for the contracted characters of the form $|\operatorname{Tr}(D_N\mathsf K_\lambda)|\le e^{o(d)}f^\lambda$ would leave an exponentially growing absolute majorant when inserted term by term. The following refinement determines the precise variation rate and shows that this obstruction survives the actual stable contraction.

## Exact full-source variation rate

Let $A_K,B_K$ contain the alphabet levels $0,\ldots,K$ from the source-filtration note, so that each has $M=4K+3$ letters counted with multiplicity. Write their moduli in decreasing order as $\rho_1\ge\cdots\ge\rho_M$ and $\sigma_1\ge\cdots\ge\sigma_M$, and put

$$
S_K=\sum_{i=1}^M(\rho_i+\sigma_i),\qquad
S=\lim_{K\to\infty}S_K
=\frac{3r+3r^2+(1+P)Q}{1-Q},
\quad P=|p|,\ Q=|q|.
\tag{29}
$$

Then

$$
\boxed{
\lim_{d\to\infty}M_d^{1/d}=S
=1.1066903578\ldots.
}
\tag{30}
$$

The upper bound is immediate from the positive supertableau comparison:

$$
M_d\le\sum_{\lambda\vdash d}f^\lambda
s_\lambda(A^+\mid B^+)=S^d,
\tag{31}
$$

where $A^+,B^+$ are the complete modulus alphabets at $Q$.

For the lower bound, fix $K$ first. Let $\mathcal H_K$ be the rational generating function of $A_K-B_K$ and $T_K=\mathcal H/\mathcal H_K$. Every omitted letter has modulus at most $Q^{K+1}$, whereas every retained letter has modulus at least $r^2Q^K$. Since $Q<r^2$, the tail $T_K$ is analytic and nonzero at every retained even and odd pole. Multiplication on the $M$-dimensional principal-part spaces therefore has determinant

$$
\mathcal A_K
=\frac{\displaystyle\prod_{a\in A_K}T_K(1/a)}
{\displaystyle\prod_{b\in B_K}T_K(1/b)}\ne0.
\tag{32}
$$

Products count repeated letters. Thus the complete retained-pole block is exactly $\mathcal A_Ks_\lambda(A_K-B_K)$ for every partition of Durfee size $M$.

Here is the needed dominance statement, including why an entrywise estimate is insufficient when retained pole moduli differ. Expand the exact hook kernel in normalized pole-jet bases

$$
F_{a,j}(n)=\binom{n+j-1}{j-1}a^n,
\qquad
G_{b,l}(n)=\binom{n+l-1}{l-1}(-b)^n,
\quad 1\le j,l\le3,
\tag{33}
$$

using only $j=1$ or $l=1$ for a simple pole. Its middle coefficient matrix is uniformly bounded over all nome levels. Indeed, normalized principal coefficients of $\mathcal H$ at level $k$ are $O(Q^k)$ and those of $\mathcal E$ at level $l$ are $O(Q^{-l})$, by (10)–(11). The Cauchy factor and its finitely many derivatives in relative pole coordinates are $O(Q^{\max(k,l)})$. Hence those matrix coefficients are bounded by $C Q^{k-l+\max(k,l)}\le C$.

Apply Cauchy–Binet to the $M\times M$ determinant (9). Its even and odd pole-jet selections have distinct labels, so no pole can occur more often than its multiplicity. If the arm coordinates are decreasing, the largest modulus of a selected even alternant is obtained by assigning its largest selected letter modulus to the largest arm. The same holds for the odd alternant and legs. Replacing any retained jet by an omitted one therefore loses at least a factor $\zeta^{a_M}$ or $\zeta^{b_M}$ for some fixed $\zeta<1$ depending on $K$. This estimate is summable over all omitted selections: for instance,

$$
\sum_{a\in A\setminus A_K}(|a|/\rho_M)^n
\le C_K\zeta_K^n\qquad(n\ge1),
\tag{34}
$$

and an $M$-element replacement sum is bounded by a fixed polynomial in this tail mass. The binomial factors in (33) cost only a polynomial in $d$ at fixed $M$. The same argument applies to the odd selections. Absolute convergence in (13) justifies Cauchy–Binet by finite truncation and passage to the limit. Thus the total contribution of all other selections is exponentially smaller whenever every arm and leg grows linearly with $d$.

Choose strict Frobenius coordinates, for every sufficiently large integer $d$, with

$$
\frac{a_i}{d}\longrightarrow\frac{\rho_i}{S_K},
\qquad
\frac{b_j}{d}\longrightarrow\frac{\sigma_j}{S_K},
\qquad M+\sum_i a_i+\sum_j b_j=d.
\tag{35}
$$

Rounding and fixed offsets give strict coordinates; a bounded adjustment of the first arm enforces the degree equation. Within a repeated triple of equal letter moduli the coordinates can have fixed consecutive gaps. Between distinct moduli, the Weyl alternants then have a unique maximal-modulus block assignment. Each repeated block is confluent: its leading determinant is a common phase times the nonzero Vandermonde of the corresponding integer coordinates. All other block assignments have an exponential loss, whereas their derivative factors grow only polynomially. The retained block in (32) is consequently nonzero and has exponential modulus

$$
\exp\!\left[
\sum_i a_i\log\rho_i+\sum_jb_j\log\sigma_j+o(d)
\right].
$$

Its fixed coefficient matrix has nonzero determinant by the finite-alphabet Berele–Regev factorization and (32). Therefore the preceding Cauchy–Binet estimate applies relatively to this retained term as well.

Finally, the Frobenius dimension formula

$$
f^\lambda=
\frac{d!\,\Delta(a)\Delta(b)}
{\prod_i a_i!\prod_j b_j!\prod_{i,j}(a_i+b_j+1)}
\tag{36}
$$

and Stirling's formula show that the single selected character contributes

$$
\bigl(f^\lambda|s_\lambda(Y)|\bigr)^{1/d}\longrightarrow S_K.
$$

All Vandermonde and cross factors in (36) have only polynomial cost at fixed $M$. This proves $\liminf M_d^{1/d}\ge S_K$ for every fixed $K$. Letting $K\to\infty$ after that degree limit and using (31) proves (30). No estimate uniform in a growing prefix is required.

## Actual stable contraction and failure of uniform absolute summation

Put

$$
c_{\infty,\lambda}
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\lambda)
=\sum_{\nu\vdash d}\chi^\lambda(\nu),
\qquad
V_d=\sum_{\lambda\vdash d}|s_\lambda(Y)|c_{\infty,\lambda}.
\tag{37}
$$

The integer $c_{\infty,\lambda}$ is nonnegative: it is the multiplicity of $V_\lambda$ in the conjugation representation of $S_d$. Indeed, the character of that permutation representation at cycle type $\nu$ is the centralizer order $z_\nu$, so its character pairing with $\chi^\lambda$ is the sum in (37). In particular $c_{\infty,\lambda}\le p(d)f^\lambda$.

For prime $d$ and a nonhook partition $\lambda$, the single conjugacy class of $d$-cycles already contributes

$$
\left\langle\operatorname{Ind}_{C_d}^{S_d}\mathbf1,V_\lambda\right\rangle
=\frac1d\left[f^\lambda+(d-1)\chi^\lambda((d))\right]
=\frac{f^\lambda}{d}.
\tag{38}
$$

The last equality is the rim-hook character rule: a nonhook diagram has zero character on a full $d$-cycle. The partitions constructed in (35) have Durfee size $M\ge3$, and their construction applies to every sufficiently large prime degree as well. Therefore (30), (36), and (38), together with the subexponential partition count, give

$$
\boxed{
\limsup_{d\to\infty}V_d^{1/d}=S
=1.1066903578\ldots>1.
}
\tag{39}
$$

This is the absolute sum after the actual stable character contraction, rather than a proposed dimension majorant.

For the original finite operator, let $c_{N,\lambda}=\operatorname{Tr}(D_N\mathsf K_\lambda)$. One has $c_{N,\lambda}=c_{\infty,\lambda}$ whenever $N>d$. Hence (39) proves

$$
\boxed{
\sup_{N\ge1}\sum_{d\ge0}\sum_{\lambda\vdash d}
|s_\lambda(Y)c_{N,\lambda}|=+\infty.
}
\tag{40}
$$

To justify the quantifiers, for every finite degree cutoff choose $N$ larger than that cutoff. Its entire absolute prefix is then the stable prefix, and those prefixes are unbounded by (39). This argument does not claim divergence at each fixed $N$.

Fixed-degree character regrouping remains exact. The complete power-sum source series also retains its established weighted trace norm below $300$ at degree weight $7/6$. Thus (39)–(40) prove that signed cancellation is necessary in this particular character expansion; they do not show growth, a zero, or a failure of convergence of the signed physical index.

The large-Durfee sector remains controlled by [the batch-33 theorem](one-nome-source-superhook-33.md). The explicit family (25) lies in its unresolved complement. The remaining problem is an estimate for the signed six-coordinate sum with the actual finite-rank contracted character; replacing that sum by the absolute variation (24) loses necessary source cancellation.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-source-hook-resummation-34.py
```

The certificate checks the new zero-nome factorization on rational specializations, the finite-coordinate generating-function numerator, the Frobenius dimension formula against the ordinary hook product, and the strict physical inequalities used in (23), (28), and (30). The full-nome contour, fixed-prefix determinant, and stable-character arguments are given above. No earlier certificate is rerun.
