# Native grade contraction

The complete native source has an exact trace representation in the stable finite $q$-Whittaker metric, with a single diagonal density inside the current product. In this representation the first stable current commutator supplies a factor $1-h$, while a commutator hitting the density produces an explicit bottom-edge term.

Separately, the actual Schur channel obtained by selecting one interior edge in every power current has an all-degree joint coefficient bound with universal exponential base below sixteen. The proof preserves the source degree and original cycle centralizer; it does not pass through the arbitrary-grid relaxation excluded by [the interacting-block obstruction](ward-hall-interacting-block-obstruction.md). The edge estimate is a bound for the specified native subassembly, not for the complete current. These results await independent review.

## Stable density representation

Let $P_\lambda(Z;h,0)$ be the finite-variable $q$-Whittaker basis, with partitions padded to length $N$. Write

$$
v_\lambda^{\mathrm{fin}}
=\prod_{i=1}^{N-1}(h;h)_{\lambda_i-\lambda_{i+1}},
\qquad
v_\lambda^{\mathrm{st}}
=v_\lambda^{\mathrm{fin}}(h;h)_{\lambda_N}.
\tag{1}
$$

Equip the space of symmetric polynomials in $N$ variables with the diagonal stable metric $v_\lambda^{\mathrm{st}}$. Denote this Hilbert space by $\mathcal H_N^{\mathrm{st}}$ for real $0<h<1$. For multiplication by $p_m$, put

$$
M_m=M_{p_m},
\qquad
B_m=M_m^{*_{\mathrm{st}}},
\qquad
\mathsf D P_\lambda
=\frac1{(h;h)_{\lambda_N}}P_\lambda.
\tag{2}
$$

The density changes the stable metric into the native finite metric:

$$
\langle f,g\rangle_{\mathrm{fin}}
=\langle f,\mathsf Dg\rangle_{\mathrm{st}}.
\tag{3}
$$

Let $L$ be the degree operator. For homogeneous $f,g$ of equal degree, native Cauchy expansion gives the exact identity

$$
\boxed{
\begin{aligned}
\mathcal I_N(f,g)
&:=
\mathcal T_{N,h}\!\left(
\Omega\!\left[\frac{uZZ^{-1}}{1-h}\right]
f(Z)g(Z^{-1})
\right)
\\
&=
\operatorname{Tr}_{\mathcal H_N^{\mathrm{st}}}
\left(u^L B_g\,\mathsf D\,M_f\right).
\end{aligned}
}
\tag{4}
$$

Indeed, the Cauchy expansion of the left side is

$$
\sum_{\ell(\lambda)\le N}
\frac{u^{|\lambda|}}{v_\lambda^{\mathrm{st}}}
\langle fP_\lambda,gP_\lambda\rangle_{\mathrm{fin}}.
\tag{5}
$$

Equation (3) converts each term of (5) into the corresponding diagonal matrix element of $B_g\mathsf D M_f$ in the stable orthonormal basis. The complete bath is inside (4); there is no additional scalar bath factor multiplying that trace.

For a cycle type $\nu=(m_1,\ldots,m_\ell)$, put $M_\nu=\prod_jM_{m_j}$ and $B_\nu=\prod_jB_{m_j}$. The multipliers commute, and their stable adjoints commute. Graded trace cyclicity therefore gives

$$
\boxed{
\left(\prod_{m\in\nu}(1-u^m)\right)
\mathcal I_N(p_\nu,p_\nu)
=
\operatorname{Tr}_{\mathcal H_N^{\mathrm{st}}}
\left(
u^L
\operatorname{ad}_{B_{m_\ell}}\cdots
\operatorname{ad}_{B_{m_1}}
(\mathsf D M_\nu)
\right).
}
\tag{6}
$$

For one step, if $C$ has degree $m$,

$$
\operatorname{Tr}(u^LCB_m)
=u^m\operatorname{Tr}(u^LB_mC).
\tag{7}
$$

Expanding the commuting adjoint operations in (6) and applying (7) supplies one factor $1-u^m$ per cycle. Thus the complete Schur source has the exact all-cycle form

$$
\boxed{
\mathcal C_{N,\eta}
=
(-1)^r
\sum_{\nu\vdash r}\frac{\chi^{\eta'}(\nu)}{z_\nu}
\frac{
\operatorname{Tr}_{\mathrm{st}}\!\left(
u^L
\operatorname{ad}_{B_{m_\ell}}\cdots
\operatorname{ad}_{B_{m_1}}
(\mathsf D M_\nu)
\right)}
{\prod_{m\in\nu}(1-h^m)^2}.
}
\tag{8}
$$

This is an alternative to [the ordinary native boundary trace](ward-hall-native-boundary-commutator.md). It retains the same cycle centralizer.

## First stable current

Use gap coordinates

$$
n_i=\lambda_i-\lambda_{i+1}\quad(i<N),
\qquad
n_N=\lambda_N,
\qquad
|\lambda|=\sum_{i=1}^N i n_i.
\tag{9}
$$

In the stable orthonormal basis all $N$ sites are genuine $q$-oscillators:

$$
b_i|n_i\rangle=\sqrt{1-h^{n_i}}\,|n_i-1\rangle,
\qquad
b_i^\dagger|n_i\rangle
=\sqrt{1-h^{n_i+1}}\,|n_i+1\rangle,
\qquad
Q_i=h^{n_i}.
\tag{10}
$$

In particular, the bottom creation operator is $b_N^\dagger$, rather than the native unilateral isometry $S$. Put $b_0=b_0^\dagger=I$. The first currents are

$$
M_1=\sum_{i=1}^N b_{i-1}b_i^\dagger,
\qquad
B_1=\sum_{i=1}^N b_{i-1}^\dagger b_i.
\tag{11}
$$

Cross commutators between distinct summands vanish. The first site contributes $(1-h)Q_1$, and each subsequent same-edge commutator contributes $(1-h)(Q_i-Q_{i-1})$. Therefore

$$
\boxed{
[B_1,M_1]=(1-h)Q_N.
}
\tag{12}
$$

Let $E_N=b_{N-1}^\dagger b_N$ be the bottom lowering edge, with $E_1=b_1$ when $N=1$. Only this summand of $B_1$ changes $\mathsf D$. The elementary density difference

$$
\frac1{(h;h)_k}-\frac1{(h;h)_{k-1}}
=\frac{h^k}{(h;h)_k},
\qquad k\ge1,
\tag{13}
$$

gives the ordered operator identity

$$
\boxed{
[B_1,\mathsf D]=E_NQ_N\mathsf D.
}
\tag{14}
$$

At $k=0$ both sides vanish because $E_N$ annihilates that bottom occupation.

Equations (12) and (14) separate two mechanisms. A first-current commutator with another current supplies $1-h$. A commutator hitting the density supplies a bottom lowering operator and a power of $Q_N$, with no explicit $1-h$. For example, at every degree,

$$
\operatorname{ad}_{B_1}^r(\mathsf D M_1^r)
=
\sum_{s=0}^r\binom rs
\left(\operatorname{ad}_{B_1}^s\mathsf D\right)
\left(\operatorname{ad}_{B_1}^{r-s}M_1^r\right).
\tag{15}
$$

No uniform estimate for the density-hit terms in (15), jointly with all current and trace-closure choices, is claimed here.

## Actual interior edge

Return to the native finite metric, whose ordinary trace has the scalar bath factor $(u^Nh;h)_\infty^{-1}$. Fix an interior row

$$
2\le i\le N-1,
\qquad
F=T_i=b_{i-1}b_i^\dagger,
\qquad
E=F^*=b_{i-1}^\dagger b_i.
\tag{16}
$$

These operators involve only finite gap sites. The bottom $S$ boundary is excluded. Write $Q_a=h^{n_{i-1}}$ and $Q_b=h^{n_i}$, and define the derivation

$$
\partial=\frac{\operatorname{ad}_E}{1-h}.
\tag{17}
$$

The oscillator relations give four exact ordered rules:

$$
\boxed{
\partial F=Q_b-Q_a,\qquad
\partial Q_a=E Q_a,\qquad
\partial Q_b=-Q_bE,\qquad
\partial E=0.
}
\tag{18}
$$

Consequently,

$$
\boxed{
\partial^kF
=(-1)^{k-1}Q_bE^{k-1}-E^{k-1}Q_a,
\qquad k\ge1.
}
\tag{19}
$$

The order in (18)–(19) is retained. No normal ordering or negative powers of $h$ are introduced.

For comparison with occupation blocks, the actual degree-$r$ diagonal word has the exact normalized trace

$$
\frac{\operatorname{Tr}_{\mathrm{fin}}(u^LE^rF^r)}
{\operatorname{Tr}_{\mathrm{fin}}(u^L)}
=
u^{(i-1)r}
\frac{(h;h)_r^2}
{(u^{i-1}h;h)_r(u^ih;h)_r}.
\tag{20}
$$

There are two occupation rows of length $r$ but only $r$ degree-one current factors. The first-mode source factor is $(1-u)^r/(r!(1-h)^{2r})$. This is the actual degree budget, rather than one source unit per occupation cell.

## Ordered trace estimate

A diagonal word in $E,F,Q_a,Q_b$ can be estimated without normal ordering. Change each oscillator to the asymmetric polynomial basis

$$
b^+|n\rangle=|n+1\rangle,
\qquad
b^-|n\rangle=(1-h^n)|n-1\rangle.
\tag{21}
$$

This diagonal change of basis leaves a closed-word diagonal matrix element unchanged. Each $E$ or $F$ contains one annihilation factor. Along an allowed physical path every such factor has the form $1-h^n$ with $n\ge0$, while each $Q$ contributes a monomial with a nonnegative exponent. A path that tries to leave the occupation space vanishes.

Thus a diagonal word containing $t$ letters from $\{E,F\}$ has $h$-coefficient norm at most $2^t$ at every allowed initial occupation. Summing the geometric occupation weights gives

$$
\boxed{
\left\|
\operatorname{Tr}_{\mathrm{fin}}(u^L\,\text{word})
\right\|_{H,U}
\le
\frac{2^t}{(U;U)_N}.
}
\tag{22}
$$

All gap and bottom occupations are included in the single factor $(U;U)_N^{-1}$.

The noncommutative Leibniz rule gives

$$
\partial^n(F^r)
=
n!\!
\sum_{\substack{k_1,\ldots,k_r\ge0\\k_1+\cdots+k_r=n}}
\frac{
(\partial^{k_1}F)\cdots(\partial^{k_r}F)}
{k_1!\cdots k_r!}.
\tag{23}
$$

If $q$ slots have $k_j>0$, expansion using (19) has $2^q$ choices, $r-q$ letters $F$, $n-q$ letters $E$, and $q$ letters $Q$. This count will be used with the original cycle centralizer.

## All-cycle edge channel

In the [pyramid expansion](ward-hall-pyramid-current.md), the degree-$m$ heap consisting of $m$ copies of the singleton interval $[i,i]$ contributes $F^m$ to $M_{p_m}$ with coefficient one. Define the same-edge Schur channel by selecting this term in every multiplier and the corresponding term $E^m$ in every adjoint:

$$
\boxed{
\mathcal C_{N,\eta}^{(i)}
=
\frac{(-1)^r}{(u^Nh;h)_\infty}
\sum_{\nu\vdash r}
\frac{\chi^{\eta'}(\nu)}{z_\nu}
\prod_{m\in\nu}\frac{1-u^m}{(1-h^m)^2}\,
\operatorname{Tr}_{\mathrm{fin}}(u^LE^rF^r).
}
\tag{24}
$$

Equation (24) is a specified subassembly of the full native expansion. It is not a replacement of the complete $p_m$ current by a single edge.

For $\nu\vdash r$, let $n_m$ be its multiplicities, put $n=n_1$, and let

$$
s=\sum_{m\ge2}n_m,
\qquad
z_\nu=n!\prod_{m\ge2}m^{n_m}n_m!.
\tag{25}
$$

Graded trace cyclicity gives

$$
\left(\prod_{m\in\nu}(1-u^m)\right)
\operatorname{Tr}(u^LE^rF^r)
=
\operatorname{Tr}\!\left(
u^L\prod_{m\in\nu}\operatorname{ad}_{E^m}(F^r)
\right).
\tag{26}
$$

All these adjoint operations commute. Use $(1-h)\partial$ for the $n$ first-mode operations, and retain the two ordered terms of each $\operatorname{ad}_{E^m}$ when $m\ge2$.

After (23), the $s$ higher-mode operations have at most $2^s$ choices and append a total of $r-n$ additional $E$ letters. A term with $q$ differentiated slots therefore has exactly $r-q$ letters $E$ and $r-q$ letters $F$. Equation (22) bounds its trace by $4^{r-q}/(U;U)_N$.

Summing the ordered terms, after the factor $(1-h)^n$ has been removed, gives

$$
\begin{aligned}
\text{trace coefficient norm}
&\le
\frac{2^s n!}{(U;U)_N}
[z^n](2+2e^z)^r
\\
&\le
\frac{2^s n!}{(U;U)_N}
\bigl[2(1+e)\bigr]^r.
\end{aligned}
\tag{27}
$$

The first line follows directly from the weights $4$ for an untouched slot and $2/k!$ for a differentiated slot of order $k\ge1$. The second line evaluates a series with nonnegative coefficients at $z=1$.

For the thermal factors,

$$
\left\|
\frac{(1-h)^n}{\prod_{m\in\nu}(1-h^m)^2}
\right\|_H
\le
\delta^{-(n+2s)}
\le
\delta^{-r},
\tag{28}
$$

because every higher-mode part has size at least two. The $n!$ in (27) cancels the original first-mode factorial in $z_\nu$. Also,

$$
\left\|\frac1{(u^Nh;h)_\infty}\right\|_{H,U}
\le\mathcal Z(H).
\tag{29}
$$

Set $C_0=2(1+e)<8$. Equations (25)–(29) give the cycle bound

$$
\boxed{
\left\|
\frac1{z_\nu(u^Nh;h)_\infty}
\prod_{m\in\nu}\frac{1-u^m}{(1-h^m)^2}
\operatorname{Tr}(u^LE^rF^r)
\right\|_{H,U}
\le
C_0^r\delta^{-r}
\frac{\mathcal Z(H)}{(U;U)_N}
\frac{2^s}{\prod_{m\ge2}m^{n_m}n_m!}.
}
\tag{30}
$$

For the first-mode cycle type $(1^r)$ alone, (30) gives the universal base $C_0<8$ with its actual $1/r!$ normalization.

## Schur sum

The remaining nonnegative cycle weights have generating function

$$
\begin{aligned}
\sum_{r\ge0}a_rx^r
&:=
\sum_{r\ge0}x^r
\sum_{\nu\vdash r}
\frac{2^{\sum_{m\ge2}n_m}}
{\prod_{m\ge2}m^{n_m}n_m!}
\\
&=
\frac1{1-x}
\exp\!\left(2\sum_{m\ge2}\frac{x^m}{m}\right)
=\frac{e^{-2x}}{(1-x)^3}.
\end{aligned}
\tag{31}
$$

They satisfy $a_0=a_1=1$ and

$$
a_{r+1}=a_r+\frac{2}{r+1}a_{r-1},
\qquad r\ge1.
\tag{32}
$$

In particular, $a_r\le2^r$. Using $|\chi^{\eta'}(\nu)|\le f^\eta$ in (24) proves

$$
\boxed{
\begin{aligned}
\|\mathcal C_{N,\eta}^{(i)}\|_{H,U}
&\le
a_r C_0^r f^\eta\,
\delta^{-r}\frac{\mathcal Z(H)}{(U;U)_N}
\\
&\le
\bigl[4(1+e)\bigr]^r f^\eta\,
\delta^{-r}\frac{\mathcal Z(H)}{(U;U)_\infty}
\\
&<
16^r f^\eta\,
\delta^{-r}\frac{\mathcal Z(H)}{(U;U)_\infty}.
\end{aligned}
}
\tag{33}
$$

This holds for all $r\ge1$, every $\eta\vdash r$, every $N\ge3$, every interior edge $2\le i\le N-1$, and all strict radii $0\le H,U<1$.

## Remaining density estimate

Equation (8) is an exact full-source identity. Equation (33) is a complete estimate only for the specified same-edge channel. Products of distinct pyramid currents and the native bottom boundary remain outside that bound.

The stable identity (14) identifies the missing step more precisely. Repeated density hits create ordered bottom lowering operators and occupation powers without an explicit factor $1-h$. A full proof would have to control those terms with the complete density occupation sum, while counting their current attachments and trace closure together and retaining every cycle centralizer. The present derivation does not supply that estimate or a full-source universal exponential bound.
