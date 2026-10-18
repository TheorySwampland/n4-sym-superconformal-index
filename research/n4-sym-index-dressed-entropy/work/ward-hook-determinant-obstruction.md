# Determinant obstruction for the hook kernel

The paired Ward kernel has an exact ratio of three Cauchy determinants. A single determinant of a rank-independent meromorphic scalar ratio kernel is impossible: ranks two and three would force a zero at $qu$ to repeat at $(qu)^2$, where the paired kernel is nonzero. The same obstruction survives the complete hook source on an explicit neighborhood of $h=0$. The source's diagonal factor is retained throughout. These are algebraic deductions awaiting independent review; they do not give a bound for the interacting grand-rank series.

## Cauchy identity

Use the convention of [ward-gaussian.md](ward-gaussian.md). Put

$$
a=qu,\qquad M=(1-q)(1-u),\qquad
\phi(x)=\frac{(1-x)(1-ax)}{(1-qx)(1-ux)},
\qquad
\Delta_N(z)=\prod_{i\ne j}\phi(z_i/z_j).
$$

For $c\notin\{0,1\}$ define the $N\times N$ Cauchy matrix

$$
K_c(z)_{ij}=\frac{1}{1-cz_i/z_j},
\qquad C_N=\frac{N(N-1)}2.
$$

The Cauchy double-alternant identity gives

$$
\det K_c(z)
=\frac{c^{C_N}}{(1-c)^N}
\prod_{i\ne j}\frac{1-z_i/z_j}{1-cz_i/z_j}.
\tag{1}
$$

Since $q^{C_N}u^{C_N}=a^{C_N}$, division of the three identities in (1) yields

$$
\boxed{\qquad
\left(\frac{1-a}{M}\right)^N\Delta_N(z)
=\frac{\det K_q(z)\det K_u(z)}{\det K_a(z)}.
\qquad}
\tag{2}
$$

Equation (2) is an identity of rational functions. At coincident $z_i$, the ratio is interpreted by its rational continuation; its apparent denominator zeros are removable there. This interpretation preserves the constant-term chamber $|q|,|u|<1$ with all $z_i$ on equal-radius circles.

## Hook source

Write $t$ for the hook fugacity, as in [ward-hook-resummation.md](ward-hook-resummation.md), and set

$$
A_m=h^m\bigl(1-(-t)^m\bigr),\qquad
M_m=(1-q^m)(1-u^m),\qquad
b_m=-\frac{M_mA_m}{1-A_m}.
$$

The finite-rank integral in equation (A2) of that note is

$$
I_N=\mathbb E_{U(N)}
\exp\left[\sum_{m\ge1}\frac{1}{m}
\left(1-\frac{M_m}{1-A_m}\right)
|\operatorname{Tr}U^m|^2\right].
$$

Weyl integration and (2) give the exact signed identity

$$
\boxed{\qquad
I_N=\frac1{N!}\operatorname{CT}_z
\left[
\frac{\det K_q(z)\det K_u(z)}{\det K_a(z)}
\exp\left(\sum_{m\ge1}\frac{b_m}{m}
p_m(z)p_m(z^{-1})\right)
\right].
\qquad}
\tag{3}
$$

To display the diagonal source explicitly, define

$$
V(x)=\sum_{m\ge1}\frac{b_m}{m}x^m,
\qquad \kappa=V(1),
\qquad W_0(x)=\phi(x)\phi(x^{-1}),
$$

$$
W_A(x)=W_0(x)\exp\bigl(V(x)+V(x^{-1})\bigr).
$$

Then (3) is equivalently

$$
\boxed{\qquad
I_N=\frac1{N!}
\left(\frac{1-a}{M}\right)^N e^{N\kappa}
\operatorname{CT}_z\prod_{i<j}W_A(z_i/z_j).
\qquad}
\tag{4}
$$

The factor $e^{N\kappa}$ comes from $i=j$ in $p_m(z)p_m(z^{-1})$ and must be included.

For $H=|h|$, $T=|t|$, and $0<r=H(1+T)<1$, one has $|A_m|\le r^m$ and

$$
|b_m|\le\frac{4r^m}{1-r^m}.
$$

Consequently $V$ is holomorphic on $|x|<r^{-1}$, and its exponential is nonzero there. Thus the extra pair factor in $W_A$ is holomorphic and nonzero on

$$
r<|x|<r^{-1}.
\tag{5}
$$

At $h=0$, one simply has $V=0$ and $W_A=W_0$.

## Zero orbit lemma

Fix $0<|a|<1$. Let $W(x)=W(x^{-1})$ be meromorphic on $\mathbb C^\times$, or on the annulus $\mathcal A_r=\{r<|x|<r^{-1}\}$ for some $0<r<|a|^2$. Suppose it is holomorphic at $a,a^2$, with

$$
W(a)=0,\qquad W(a^2)\ne0.
\tag{6}
$$

There is no scalar function $k$ meromorphic on the same domain, finite and nonzero at $1$, and nonzero constants $c_2,c_3$ such that, whenever all ratios lie in that domain,

$$
\det\bigl[k(z_i/z_j)\bigr]_{i,j=1}^N
=c_N\prod_{i<j}W(z_i/z_j),
\qquad N=2,3.
\tag{7}
$$

The constants may depend on the parameters and on $N$, but $k$ is independent of $N$.

Normalize $k(1)=1$ by rescaling the constants. Rank two gives

$$
k(x)k(x^{-1})=1-c_2W(x).
\tag{8}
$$

In particular the product at $x=a$ is one. Both factors are finite and nonzero there. To justify this even when $k$ is initially allowed poles, suppose $k(x)$ has a pole at $a$. Equation (8) forces $k(x^{-1})$ to have a reciprocal zero. In the rank-three expansion with $z_1/z_2=x$ and $z_2/z_3=y$, choose $y$ away from the isolated zeros and poles of the remaining factors. The forward cycle

$$
k(x)k(y)k((xy)^{-1})
$$

then has a pole at $x=a$. The reverse cycle vanishes there, the pair product in (8) is regular, and the other terms are regular. This contradicts the regular right side of (7). A pole at $a^{-1}$ gives the same contradiction with the cycles reversed.

Set $x=a$ in rank three. Its right side vanishes by (6), while its determinant factors as

$$
\bigl(k(a)k(y)-k(ay)\bigr)
\bigl(k((ay)^{-1})-k(a^{-1})k(y^{-1})\bigr)=0.
\tag{9}
$$

On a connected open set of admissible $y$, one factor therefore vanishes identically. Since $k(a)k(a^{-1})=1$, either factor, together with the substitution $y\mapsto(ay)^{-1}$, gives both identities

$$
k(ay)=k(a)k(y),\qquad
k((ay)^{-1})=k(a^{-1})k(y^{-1}).
$$

Multiplying and applying (8) shows that $W(ay)=W(y)$. At $y=a$ this forces $W(a^2)=W(a)=0$, contradicting (6). This proves the lemma.

## Application

Suppose $0<|q|,|u|<1$ and $a=qu$. Direct inspection gives

$$
W_0(a)=0,\qquad W_0(a^2)\ne0.
\tag{10}
$$

The zero comes from $1-a/x$ at $x=a$. All denominators at $a$ and $a^2$ are nonzero: for example, a denominator zero $q/a^2=1$ would require $qu^2=1$, which is excluded by the strict moduli. The other cases are identical. The remaining numerator factors at $a^2$ are also nonzero.

Thus the paired kernel $\Delta_N$ cannot be represented by (7). For the complete hook source, impose the explicit sufficient condition

$$
\boxed{\qquad |h|(1+|t|)<|qu|^2.\qquad}
\tag{11}
$$

Then $a^{\pm1},a^{\pm2}$ lie in (5), so the nonzero source factor preserves both statements in (10). The zero orbit lemma applies to $W_A$ as well. For the annular version of its proof, the admissible set

$$
\frac{r}{|a|}<|y|<\frac1r
$$

is connected, contains $y=a$, and is preserved by $y\mapsto(ay)^{-1}$. All substitutions in (9) therefore stay inside (5).

## Scope

Equations (2)–(4) retain the signed kernel and the complete hook exponential exactly. The obstruction rules out a single rank-independent scalar meromorphic ratio kernel with finite nonzero diagonal, including arbitrary nonzero rank normalization factors. It leaves matrix-valued kernels, several coupled determinants, auxiliary integrations, and representations after the constant term open. At $q=0$ or $u=0$, the zero used in the proof disappears and the usual one-parameter Cauchy determinant remains available. No convergence estimate for the full hook grand series follows from the ratio of determinants alone.
