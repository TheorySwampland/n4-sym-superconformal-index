# Mixed parameter Bockstein comparison

Date: 2026-10-23. The first speed derivative gives a canonical map from the mixed odd annihilator into the even bracket kernel. For rank two this map is injective for every paired source, including the equal-speed fiber with surviving odd homology. It realizes the square-coordinate injection of the batch-33 conductor calculation as a genuine deformation map. For arbitrary rank, the [mixed source depth theorem](ward-native-mixed-source-depth-34.md) separately proves that its domain vanishes at generic unequal speeds.

## Canonical map

Use the complete mixed-$qu$ reduction of [the conductor note](ward-native-mixed-pieri-conductor-33.md#exact-source-comparison-criterion). Fix $a\ne0,1$ and set

$$
M_r=H_0^{\rm cur}(X_a\otimes E_{r+1}),
\qquad v_b=w-bz,
\qquad
T_b=H_0^{\rm cur}(\Theta_{ab}\otimes E_r).
\tag{1}
$$

For $ab\ne1$ and $\kappa\notin\{a^m:m\ge0\}$, the bracket gives a surjection

$$
\phi_b:M_r/v_bM_r\twoheadrightarrow T_b.
\tag{2}
$$

The full mixed coefficient has even and odd groups

$$
K_b=\ker\phi_b,
\qquad
O_b=\operatorname{Ann}_{M_r}(v_b)(-1).
\tag{3}
$$

The second formula includes its degree-one Koszul shift. All remaining source parameters act on both sides.

There is a canonical graded map

$$
\boxed{
\beta_b:O_b\longrightarrow K_b,
\qquad
m\longmapsto-zm\pmod{v_bM_r}.
}
\tag{4}
$$

To prove that its image lies in the bracket kernel, work with the parameter $b$ near a fixed $b_0$ such that $ab_0\ne1$. The current complex for $\Theta_{ab}\otimes E_r$ has finite-dimensional chain spaces in each homogeneous degree and polynomial differential matrices in $b$. Its higher homology vanishes throughout this neighborhood by the one-letter theorem. Its degree-zero Hilbert series is independent of $b$. Consequently the family $T_b$ is locally free in each homogeneous degree, in particular torsion-free in $b-b_0$.

The universal bracket supplies a map $\Phi_b:M_r\to T_b$ with $\Phi_b(v_bM_r)=0$. If $v_{b_0}m=0$, then

$$
v_bm=-(b-b_0)zm.
$$

Applying $\Phi_b$ and using torsion-freeness gives $\Phi_b(zm)=0$ near $b_0$. Specializing proves $\phi_{b_0}(zm)=0$, which establishes (4). This argument does not require the bracket to be linear over the distinguished $z,w$; it is linear over the other source-position variables.

The map is the first parameter Bockstein of the complete three-term model

$$
M_r(-1)\xrightarrow{\ v_b\ }M_r
\xrightarrow{\ \Phi_b\ }T_b.
\tag{5}
$$

Differentiating the first differential gives $-z$. The flat-target argument is what ensures that the resulting class lands in the even kernel of the full mixed complex.

## What the derivative detects

Formula (4) need not be injective for an arbitrary module. Its exact kernel condition is

$$
\ker\beta_b
=\{m\in\operatorname{Ann}_{M_r}(v_b):zm\in v_bM_r\}(-1).
\tag{6}
$$

In particular, it kills a class which extends to a family of annihilators. If $m(b)$ satisfies $v_bm(b)=0$ near $b_0$, differentiation gives

$$
-zm(b_0)+v_{b_0}m'(b_0)=0.
\tag{7}
$$

Thus $\beta_{b_0}[m(b_0)]=0$. This explains why differentiating a numerical twist cannot remove persistent generic odd homology. The map detects the first special-fiber torsion layer; higher-order torsion could require higher Bocksteins. No such general vanishing is assumed below.

## Equal-speed vacuum calculation

At $N=2$, $r=0$, $b=a$, and $a\ne0,\pm1$, the conductor module has the presentation

$$
M=\langle r,l\mid fr=0,\ vl=zr\rangle,
\qquad
v=w-az,
\qquad
f=(z-w)(z-aw).
\tag{8}
$$

Here $r,l$ both have degree zero. This is a choice of generator for the unique nonzero graded extension from the batch-33 note. Writing

$$
f=Cz^2+Dzv+av^2,
\qquad
C=(1-a)(1-a^2),
\qquad
D=(a-1)(2a+1),
\tag{9}
$$

an annihilator generator is

$$
m=(Dz+av)r+Czl.
\tag{10}
$$

Indeed, $vm=fr=0$. Modulo $v$, the relation $zr=0$ gives

$$
\beta_a(m)=-Cz^2l.
\tag{11}
$$

Since $C\ne0$, this is precisely the injection $L(-2)\hookrightarrow L$ by multiplication by the square of the line coordinate, up to a nonzero scalar. The mixed bracket removes the extra loop-zero summand, so the target in (11) is the actual even group. Its cokernel has Hilbert series $1+h$.

Thus the earlier odd-to-even comparison is not merely an equality of Hilbert series. It is induced by differentiating the second numerical speed while retaining the full relation map.

## Arbitrary rank-two source

**Theorem.** For $N=2$, every $r\ge0$, and

$$
a\in\mathbb C^\times\setminus\{1\},
\qquad
b\in\mathbb C^\times,
\qquad ab\ne1,
\qquad
\kappa\notin\{a^m:m\ge0\},
\tag{12}
$$

the map (4) is injective. Therefore

$$
[qu]\mathcal F_{2,r}
=\operatorname{Hilb}(K_b/\beta_bO_b)
\in\mathbb Z_{\ge0}[[h]].
\tag{13}
$$

This includes $b=1$ and $b=a$ when $a^2\ne1$, where the odd module can be nonzero.

Here is the geometric module argument, detailed also in [the source conductor note](ward-native-mixed-source-conductor-34.md). Put $s=r+2$ and $P_s=H_0^{\rm cur}(E_s)$. For $\mathfrak{sl}_2$, identify each $V^*$ with $V$ using the alternating form. Current Schur–Weyl then identifies $P_s$ with the global Kato module $K_{(s,s)}$. It is Cohen–Macaulay of dimension $s$ over the full source polynomial ring. Its support is the union of perfect-matching diagonals in the $2s$ endpoint positions.

There is a natural evaluation map into the sum of their coordinate rings,

$$
\iota:P_s\longrightarrow\bigoplus_\pi\mathbb C[L_\pi].
\tag{14}
$$

It is an isomorphism at each minimal component: after separating its matching pairs by polynomial Chinese remainder, each two-point current coinvariant module is the reduced diagonal ring. Cohen–Macaulayness gives no embedded associated prime, so the kernel of (14), which would be supported away from every minimal component, is zero.

Distinguish the first two endpoint pairs $(x,y)$ and $(z,w)$, and put $\ell_a=y-ax$. The cokernel of (14) inherits locally nilpotent simultaneous translation. Since its commutator with $\ell_a$ is $1-a$, multiplication by $\ell_a$ is injective on that cokernel. Specializing (14) therefore preserves the embedding:

$$
M_r=P_s/\ell_aP_s
\hookrightarrow
\bigoplus_\pi\mathbb C[L_\pi]/(\ell_a).
\tag{15}
$$

Each nonzero summand is a polynomial domain of dimension $s-1$, since $\ell_a$ restricts to a nonzero linear form on every matching component when $a\ne1$.

For $m\in\operatorname{Ann}_{M_r}(v_b)\cap v_bM_r$, inspect (15). On a component where $v_b$ is nonzero, its annihilator is zero. On a component where $v_b$ vanishes identically, every element of $v_bM_r$ has zero component. Hence $m$ has zero image in every summand, and

$$
\operatorname{Ann}_{M_r}(v_b)\cap v_bM_r=0.
\tag{16}
$$

Moreover $z$ is not identically zero on any component where $v_b$ vanishes identically. These resonance components have one of three forms:

* $b=1$: the second distinguished pair is matched internally;
* $b=a$: the matching pairs are $\{x,z\}$ and $\{y,w\}$;
* $b=a^{-1}$: they are $\{x,w\}$ and $\{y,z\}$.

In every case $z$ is a free, nonzero component coordinate. It follows from (15) that multiplication by $z$ is injective on $\operatorname{Ann}_{M_r}(v_b)$. Combining this with (16) and (6) proves injectivity of $\beta_b$.

The third resonance has $ab=1$. Its module-theoretic injection into $M_r/v_bM_r$ still exists, but the mixed target can have higher current homology there. It is therefore excluded from the full-complex conclusion (13). This is why the flat-target hypothesis in the construction of (4) is substantive.

## Higher-rank conclusion

The [all-rank depth theorem](ward-native-mixed-source-depth-34.md) proves $O_b=0$ for every $N,r$ at generic unequal speeds satisfying $b\notin\{1,a,a^{-1}\}$. Thus it realizes the complete $qu$ coefficient as a genuine even kernel in that regime. The present theorem additionally gives a nontrivial, explicit odd-to-even injection for every rank-two source on the admissible resonant fibers.

The subsequent [all-rank source normalization theorem](ward-native-source-normalization-34.md) proves the normalization embedding and extends the resonant Bockstein injection to every rank and source under the admissible parameter conditions. The local rank-two proof above remains an explicit realization of that comparison. These results do not extend automatically to higher mixed degree, where the known generic odd classes prevent a full concentration argument.
