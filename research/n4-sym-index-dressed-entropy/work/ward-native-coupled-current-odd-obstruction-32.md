# Coupled current odd-homology obstruction

Date: 2026-10-23. The full two-speed current complex cannot prove normalized packet positivity by concentration in even total parity. For every rank $N\ge4$, there is one finite paired source and one fixed tridegree in which its odd cohomology is nonzero for every numerical choice of the three deformation parameters. This is a statement about the complete coupled differential, after the external central-current character has been canceled. It does not assert a negative packet coefficient. The derivation combines the shifted-jet dimension obstruction with a positive-weight Koszul argument and a surviving Hochschild–Serre class; it is new and awaits separate review.

## Statement

Use the exact Lie superalgebra and free-current module of [the two-speed model](ward-native-skew-current-complex-31.md):

$$
\mathcal F_{N,r}
=\frac{\mathcal S_{N,r}(q,h,u)}{(1-h)^{2r}}
=\chi_{\rm tot}C_\bullet(\mathfrak Q_N^{a,b,\kappa},\mathfrak{gl}_N;E_r).
\tag{1}
$$

Here

$$
E_r=\mathbb C[z_1,\ldots,z_r,w_1,\ldots,w_r]
\otimes V^{\otimes r}\otimes(V^*)^{\otimes r},
\qquad V=\mathbb C^N,
\tag{2}
$$

and all polynomial variables have weight $h$. The nilpotent-sector cochains have even matrix variables $X_m,Y_m$ of weights $qh^m,uh^m$ and odd matrices $\Theta_m$ of weight $quh^m$. Their Koszul differential is

$$
d_K\Theta_m=F_m,
\qquad
\sum_{m\ge0}F_mt^m=X(t)Y(at)-\kappa Y(t)X(bt).
\tag{3}
$$

Positive current ghosts take values in $t\mathfrak{sl}_N[t]$ and have weights $h^m$, $m\ge1$. Set the cohomological degree to be usual Chevalley–Eilenberg degree minus the total $q,u$ degree. Then $X,Y$ have degree zero, $\Theta$ degree $-1$, and current ghosts degree $+1$. Its parity is exactly the total Euler parity in (1).

**Proposition.** For every $N\ge4$ there exist finite integers

$$
r_N=A_N+B_N-1\ge1,\qquad A_N,B_N\ge1,\qquad C_N\ge1
\tag{4}
$$

such that, in tridegree $q^{A_N}u^{B_N}h^{C_N}$, the graded-dual relative complex in (1) has nonzero cohomology in degree $-1$, for every
$a,b,\kappa\in\mathbb C^\times$. The integers in (4) can be chosen independently of these numerical parameters. This argument proves their existence; it does not give their values.

Consequently even choosing a different numerical twist separately for each coefficient cannot make this entire family concentrate in even parity.

## Positive Koszul homology exists

Work first over the parameter field

$$
K=\mathbb C(a,b,\kappa).
$$

The zero-mode quantum-plane equations $X_0Y_0-\kappa Y_0X_0=0$ form a regular sequence. The quantum-plane parameter is transcendental, so the complete-intersection theorem used in [the rational-face construction](ward-native-skew-current-complex-31.md#complete-rational-face-interpretation) applies. Contract that regular zero-mode Koszul complex and write

$$
R_0=K[X_0,Y_0]/(X_0Y_0-\kappa Y_0X_0),
\qquad
R=R_0[X_m,Y_m:m\ge1].
\tag{5}
$$

The remaining nilpotent Koszul complex is $K_R(F_{m,ij}:m\ge1)$; every equation has strictly positive $h$-degree $m$.

[The shifted-jet dimension obstruction](ward-native-shifted-jet-dimension-obstruction-32.md) proves

$$
\dim\{F_0=F_1=0\}
\ge2N^2+\lfloor N/4\rfloor^2.
\tag{6}
$$

For $N\ge4$, the $N^2$ equations $F_{1,ij}$ therefore fail to be a regular sequence over $R_0[X_1,Y_1]$. Its first positive Koszul homology is nonzero. One may see this by localizing at the homogeneous maximal ideal: vanishing of first Koszul homology for a sequence in that ideal implies regularity.

Appending all higher modes cannot remove every positive Koszul class. The required graded statement is recorded next; its positive-weight hypothesis is essential.

## Least-weight Koszul lemma

Let $R$ be a nonnegatively graded commutative algebra, and let $f_1,f_2,\ldots$ be homogeneous elements of strictly positive degrees. Write $H_i^{(s)}$ for Koszul homology of the first $s$ elements and

$$
\mu_i^{(s)}=\min\{d:(H_i^{(s)})_d\ne0\},
$$

with $\min\varnothing=+\infty$. Whenever $H_1^{(s)}\ne0$,

$$
\mu_i^{(s)}\ge\mu_1^{(s)}+i-1\qquad(i\ge1).
\tag{7}
$$

Also, once $H_1$ is nonzero, appending another positive-degree element cannot increase its least nonzero degree.

For a direct proof, adjoining an element $f$ of degree $w\ge1$ gives the mapping-cone exact sequence

$$
0\longrightarrow H_i^{(s)}/fH_i^{(s)}
\longrightarrow H_i^{(s+1)}
\longrightarrow\operatorname{Ann}_{H_{i-1}^{(s)}}(f)(-w)
\longrightarrow0.
\tag{8}
$$

The least-degree part of a nonzero $H_1^{(s)}$ survives the quotient by $f$. Thus $\mu_1^{(s+1)}\le\mu_1^{(s)}$. For $i\ge2$, the left term in (8) starts in degree at least $\mu_1^{(s)}+i-1$, and the right term starts in degree at least
$\mu_1^{(s)}+i-2+w$. Induction proves (7). If the previous $H_1$ is zero, all previous positive homology is zero by the same induction, and a newly nonzero $H_1$ is the only possible first positive homology at that step. This starts the argument without any finite-generation assumption.

In the present mode sequence, only finitely many equations have degree at most any given bound. Once a finite prefix has nonzero $H_1$ in some least degree $d$, prefix minima remain at most $d$. After all mode equations of degree at most $d$ have been included, later equations cannot change any homology in degrees at most $d$. Hence the infinite mode complex has nonzero $H_1$ and a finite minimum

$$
\delta=\min\{c:H_1(K_R(F_{m,ij}:m\ge1))_c\ne0\}\ge1,
\tag{9}
$$

and its positive homology satisfies

$$
\min_h H_i\ge\delta+i-1.
\tag{10}
$$

Higher polynomial jet variables cause no difficulty: adjoining them is flat, they have positive $h$-degree, and variables beyond a fixed degree do not change that degree. An independent formulation of this elementary lemma is in [the positive-weight Koszul note](ward-positive-weight-koszul-rigidity-32.md).

## A finite frame detects the least class

Choose a nonzero finite-dimensional $GL_N$-irreducible constituent $M$ of $H_1$ in one tridegree $q^Au^Bh^\delta$. In the original matrix Koszul complex, a degree-one term in this bidegree contains one $\Theta$, $A-1$ copies of $X$, and $B-1$ copies of $Y$. Thus its constant-group representation is a subquotient of a direct sum of copies of

$$
T=\operatorname{End}(V)^{\otimes(A+B-1)}.
\tag{11}
$$

Reductivity makes every such subquotient semisimple, so $M$ occurs in $T$. The trace pairing makes $T$ self-dual, hence $M^*$ occurs in the same tensor power. This gives the concrete frame choice $r=A+B-1$, without an additional representation-theoretic existence argument.

For this $r$, the degree-zero part of the graded-dual source $E_r^\vee$ is isomorphic to $T$ and contains $M^*$. Consequently

$$
\bigl(H_1[q^Au^Bh^\delta]\otimes E_r^\vee[h^0]\bigr)^{GL_N}\ne0.
\tag{12}
$$

The graded dual here retains the positive bookkeeping weight of each finite-dimensional graded piece; the dual positive-current action lowers that weight. Thus positive currents annihilate (12): on $H_1$ they would land below the minimal degree $\delta$, and on the source they would land below degree zero.

## Survival under the complete current differential

Let $\mathfrak u=t\mathfrak{sl}_N[t]$. The relative Hochschild–Serre spectral sequence, after taking exact constant-group invariants, has the form

$$
E_2^{p,-i}
=H^p\!\left(\mathfrak u;H_i(K)\otimes E_r^\vee\right)^{GL_N}
\Longrightarrow H^{p-i}(\mathfrak Q_N^{a,b,\kappa},\mathfrak{gl}_N;E_r^\vee).
\tag{13}
$$

All terms and filtrations are finite in the fixed tridegree under consideration. Equation (12) defines a nonzero term at $(p,-i)=(0,-1)$ and total $h$-degree $\delta$.

No differential can enter it, because that would require negative current-cochain degree. An outgoing differential on page $s\ge2$ has target

$$
(0,-1)\longmapsto(s,-s).
\tag{14}
$$

This target uses $H_s(K)$ and $s$ positive current ghosts. By (10), its $h$-degree is at least

$$
(\delta+s-1)+s>\delta.
\tag{15}
$$

It is therefore zero in the chosen tridegree. The first current differential already vanishes by the annihilation argument following (12). The class survives to full cohomology in degree $-1$, which has odd total parity.

In particular, this is not a possible differential from ordinary Koszul degree zero into degree one. At fixed $q^Au^B$, nilpotent Chevalley–Eilenberg degree is $A+B-i$ on Koszul $H_i$. In the equivalent homological convention, a differential entering the class at current degree zero and nilpotent degree $A+B-1$ must start at current degree $s$ and nilpotent degree $A+B-s$, which is Koszul $H_s$, not $H_0$. The same positive-$h$ bound excludes it.

This step retains both the matrix Koszul differential and every positive-current differential. In particular, it does not assume that a Koszul class remains merely because it is visible before gauging; minimal degree and the spectral-sequence directions prove that it remains.

## Uniform numerical specialization

The construction above chooses one finite $r,A,B,\delta$ over $K$. In that fixed tridegree, the original relative complex is a finite complex of vector spaces with bases independent of $a,b,\kappa$. Constant-group invariant subspaces are also independent of them. Its differential matrices have polynomial entries in these numerical parameters.

For any such finite complex,

$$
\dim H^j=\dim C^j-\operatorname{rank}d_j-\operatorname{rank}d_{j-1}.
\tag{16}
$$

Each specialized rank is at most its rank over $K$. Consequently specialized homology dimension is at least its generic dimension. The nonzero degree-$-1$ homology found above therefore persists for every $a,b,\kappa\in\mathbb C^\times$, in the same source and tridegree. A particular generic representative need not specialize nontrivially; the dimension statement is what persists. This proves the proposition, including parameter values where the zero-mode regularity argument is unavailable.

## Explicit equal-speed obstruction

There is also a completely explicit vacuum obstruction on the equal-speed locus $a=b$, already at rank two. It is independent of the dimension argument above.

For $1\le p\le N-1$, define

$$
D_p(t)=[s^{N-p}]\det(X(t)+sY(t)).
\tag{17}
$$

When $a=b$, the matrix pencil transforms as
$X+sY\mapsto g(t)(X+sY)g(at)^{-1}$. Since the positive gauge group is special linear and the constant group acts by conjugation, every coefficient of (17) is a closed even class. Its weight is $q^pu^{N-p}h^m$ at mode $m$.

None of these classes is zero. Set

$$
X(t)=\operatorname{diag}(x_1(t),\ldots,x_p(t),0,\ldots,0),\qquad
Y(t)=\operatorname{diag}(0,\ldots,0,y_1(t),\ldots,y_{N-p}(t)).
\tag{18}
$$

All shifted equations vanish identically, while $D_p(t)=\prod_i x_i(t)\prod_j y_j(t)$ has a nonzero coefficient at every mode. Evaluation on this solution with all ghosts set to zero annihilates every full BRST boundary: differentials of $X,Y$ contain current ghosts, current-ghost differentials contain ghosts, and $d\Theta$ evaluates to the shifted equations. Thus this evaluation proves nontriviality in the complete coupled cohomology, not merely in a preliminary invariant ring.

On the other hand, the exact full-bath boundary product in [the normalized packet note](ward-native-normalized-packet-conjecture-30.md#conditional-estimate) gives

$$
[q^pu^{N-p}h^m]\mathcal S_{N,0}=\begin{cases}1,&m=1,\\0,&m\ge2.\end{cases}
\tag{19}
$$

Indeed, in a bath partition $\nu$ with $|\nu|=p<N$, a positive-$h$ factor $h^au^d$ can contribute at $u$-degree $N-p$ only if $d\le N-p$ and $\nu_{N-d}\ge1$. These conditions force $\nu=(1^p)$ and $d=N-p$. The unique eligible factor is $(1-hu^{N-p})^{-1}$, from which precisely one copy can be used. The scalar bottom and tail factors supply no other positive-$h$ contribution at this bidegree.

For every $m\ge2$, the Euler coefficient in (19) is zero while (17) supplies nonzero even cohomology. Odd cohomology must therefore also be present. The smallest case is $N=2$, $r=0$, and $quh^2$. Different nonresonant speeds remove this particular determinant-pencil invariant; the preceding proposition supplies the separate all-parameter obstruction with a finite frame when $N\ge4$.

## Implication for positivity

The complete Euler character (1) remains exact. What fails is the proposed identification of this entire deformation family with an even-parity cohomology space. The obstruction also rules out repairing that specific proof by choosing numerical speeds separately for individual coefficients.

This result does not show that $\mathcal F_{N,r}$ has a negative coefficient. Surviving odd classes can coexist with larger even cohomology in the same tridegree. A positivity proof must therefore supply a cancellation or comparison mechanism inside the full Euler character, or use a different complex whose cohomology has a suitable positive interpretation.
