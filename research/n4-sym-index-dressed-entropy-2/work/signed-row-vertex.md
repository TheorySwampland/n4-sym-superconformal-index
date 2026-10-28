# Signed vertex packet and the finite-rank inverse

Date: 2026-10-28. Eighth analytic batch. Status: exact evaluated unweighted packet, with a quantitative limitation of factorwise thermal summation. The complete physical signed pressure remains unresolved.

Moving the angular radius to $|p|=4/5$ while keeping $|u|=|v|=1/4$ gives an exact, uniformly bounded sum of the unweighted Macdonald-at-infinity packet. Its value is an elementary thermal product. This keeps the physical source and sums all symmetric degrees; it is a genuine cancellation across the packet decomposition.

The finite-rank operator is a ratio of the same spectral family and includes an inverse at $y=x^N$. That inverse has not been estimated. Two facts delimit the new identity: two separately expanded unweighted packets already have a divergent absolute thermal trace on an allowed physical family, and the ordinary nested-contour realization of repeated vertex insertions stops at six insertions at these radii. Neither fact proves positive pressure for the original index.

## Physical source and reference

The [unit entry](../ENTRY.md) was reread in full. Use the original independent fugacities $(x,u,v,p)$, with $q=xuv/p$, and the actual-$p$ Macdonald reference from [scalar-uniform-projection.md](scalar-uniform-projection.md):

\[
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
G=\sum_{m\ge1}\frac{A_mH_m}{m}.
\tag{1}
\]

The original SU index is

\[
I_N=\frac{R_N(p,x)e^{-G}}{D_N(x)}
\operatorname{Tr}^{\rm comp}(C_NT_H),
\qquad
T_Hp_\nu=H_\nu p_\nu.
\tag{2}
\]

Here $D_N(x)=\prod_{j=2}^N(1-x^j)$, $R_N=(px;p)_\infty/(px^N;p)_\infty$, and the exact rank multiplier is

\[
d_{N,\lambda}=
\prod_{(i,j)\in\lambda}
\frac{1-p^{j-1}x^{N-i+1}}{1-p^jx^{N-i}}
\quad(\ell(\lambda)\le N),
\tag{3}
\]

with multiplier zero on longer partitions. The [seventh-batch shape theorem](multirow-signed-pressure.md) supplies absolute convergence of this finite-rank physical shape trace. It does not supply absolute convergence after removing the rank cutoff or expanding an inverse operator.

Take

\[
|u|=|v|=a=\frac14,\qquad |p|=P=\frac45,
\qquad |x|=r<1,\qquad |q|=\frac{5r}{64}.
\tag{4}
\]

The [angular-radius comparison](angular-radius-convexity.md) proves that an upper bound on this full four-phase torus would control the equal-radius torus and the same zero-spin charge test. It also proves

\[
|H_m|\le\eta^m,\qquad
\eta=\frac{41}{59}<P,\qquad
\sigma=\frac\eta P=\frac{205}{236}<1.
\tag{5}
\]

All four phases remain independent in (4). The fixed angular radius has no Cauchy cost at a target with fourth coordinate zero. The reference and SU prefactors in (2) retain their subquadratic logarithmic cost on either the usual scalar radius $e^{-\tau/N^2}$ or the slow radius $e^{-1/\log(N+1)}$.

## An evaluated complete packet

Let $E$ denote symmetric degree. Write $\mathcal A(s)$ for the Macdonald-at-infinity operator with eigenvalue

\[
\mathcal A_\lambda(s)=
\prod_{i\ge1}
\frac{p^{-\lambda_i}-s x^{1-i}}{1-sx^{1-i}}.
\tag{6}
\]

Only the rows with $\lambda_i>0$ contribute nontrivial factors. The convention and expansion are those of [Nazarov–Sklyanin, equations (1.25)–(1.26)](https://arxiv.org/pdf/1212.2960#page=8), with their $(q,t)$ replaced by $(p,x)$:

\[
\mathcal A(s)=1+\sum_{k\ge1}
\frac{\mathcal A^{(k)}}{(s;x^{-1})_k},
\qquad
\mathcal A^{(k)}=
\sum_{\ell(\lambda)=k}p^{-|\lambda|}
Q_\lambda(\,\cdot\,;x)P_\lambda(\,\cdot\,;x)^*.
\tag{7}
\]

The functions in the last sum are Hall–Littlewood functions with parameter $x$, and $*$ is the adjoint for the Macdonald bilinear pairing with parameters $(p,x)$. Thus

\[
p_m^*=m\frac{1-p^m}{1-x^m}\frac{\partial}{\partial p_m}.
\tag{8}
\]

These are algebraic bilinear adjoints, not adjoints in a common positive metric. On degree $D$, every $k>D$ term vanishes. Evaluation of (6) at zero therefore gives the exact finite identity on each degree,

\[
\boxed{
1+\sum_{k=1}^{D}\mathcal A^{(k)}=p^{-E}.
}
\tag{9}
\]

After this complete packet is assembled, its physical thermal trace is diagonal in the power-sum basis. Equation (5) proves absolute convergence of that trace:

\[
\begin{aligned}
\left|\operatorname{Tr}\bigl(\mathcal A(0)T_H\bigr)\right|
&=\left|\prod_{m\ge1}
\frac1{1-H_m/p^m}\right|\\
&\le\prod_{m\ge1}\frac1{1-\sigma^m}
\le\exp\!\left(\frac{\sigma}{(1-\sigma)^2}\right)
=\exp\!\left(\frac{48380}{961}\right).
\end{aligned}
\tag{10}
\]

The middle bound follows from
$-\log(1-\sigma^m)\le\sigma^m/(1-\sigma)$ and a geometric sum. More explicitly, the trace has the convergent completion

\[
\boxed{
\sum_{D\ge0}\operatorname{Tr}_{\Lambda_D}
\left[\left(1+\sum_{k=1}^{D}\mathcal A^{(k)}\right)T_H\right]
=\prod_{m\ge1}(1-H_m/p^m)^{-1}.}
\tag{11}
\]

This is an evaluated all-degree, all-packet identity with the exact physical source. Equation (11) does not authorize exchanging the two displayed sums before their degreewise cancellation. It also does not identify $\mathcal A(0)$ with $C_N$.

For comparison, the source-only trace is

\[
Z_H=\operatorname{Tr}T_H
=\prod_{m\ge1}\frac1{1-H_m}
=\prod_{m\ge1}\frac{1-q^m}{(1-u^m)(1-v^m)}.
\tag{12}
\]

The final equality follows directly from the physical formula (1), and keeps every Adams mode.

## Thermal symbol after source assembly

Define

\[
\Theta_m=\frac{H_m}{1-H_m}
=\frac{u^m+v^m-(uv)^m-q^m}
{(1-u^m)(1-v^m)}.
\tag{13}
\]

For one oscillator, $h^{p\partial_p}$ has trace $(1-h)^{-1}$, and

\[
\operatorname{Tr}\left(h^{p\partial_p}e^{Ap}e^{B\partial_p}\right)
=\frac1{1-h}\exp\!\left(AB\frac h{1-h}\right).
\tag{14}
\]

This follows by expanding the two exponentials and summing
$\sum_{j\ge\ell}\binom j\ell h^j=h^\ell/(1-h)^{\ell+1}$.
Products of oscillators give the corresponding formal normal-symbol trace, with analytic convergence whenever the displayed exponential sums converge absolutely.

Applying (14) and (8) to an individual homogeneous summand of (7) gives

\[
\frac{p^{-|\lambda|}}{Z_H}
\operatorname{Tr}\bigl(Q_\lambda P_\lambda^*T_H\bigr)
=\langle Q_\lambda,T_WP_\lambda\rangle_{{\rm HL},x},
\qquad
W_m=(p^{-m}-1)\Theta_m.
\tag{15}
\]

The Hall–Littlewood pairing is
$\langle p_\nu,p_\mu\rangle_{{\rm HL},x}
=\delta_{\nu\mu}z_\nu\prod_m(1-x^m)^{-\nu_m}$.
Equation (15) is an algebraic thermal-symbol identity, initially with an extra source-degree marker near zero. It does not assert a common positive metric or an absolutely summable all-$k$ expansion at the physical marker value.

The activity relevant after normal ordering is $W$, rather than $H/p$. The inequality $|H_m|<P^m$ therefore does not by itself give a small positive bound for every separately normal-ordered packet. For example, at the boundary family $x=1$, $u=v=1/4$, $p=-4/5$, $q=-5/64$, one has $W_1=-33/16$. Nearby strict-chamber points keep $|W_1|>1$. The convergent complete expression (11) uses cancellations among those normal symbols.

## First vertex and its complete correlation

Use abstract power-sum generators $\mathsf p_m$ to distinguish them from the physical angular nome $p$. Define the Nazarov–Sklyanin vertex

\[
\xi(z)=
\exp\left(\sum_{m\ge1}\frac{1-x^m}{m}\mathsf p_mz^m\right)
\exp\left(\sum_{m\ge1}(p^{-m}-1)
z^{-m}\partial_{\mathsf p_m}\right).
\tag{16}
\]

Their first-operator formula is
$\mathcal A^{(1)}=([z^0]\xi(z)-1)/(1-x)$.
Put

\[
c_m=(1-x^m)(p^{-m}-1),\qquad
\mathscr L(w)=\exp\left(\sum_{m\ge1}\frac{c_mw^m}{m}\right)
=\frac{(1-w)(1-xw/p)}{(1-w/p)(1-xw)}.
\tag{17}
\]

The commutator of the annihilation part of an earlier vertex with the creation part of a later vertex gives $\mathscr L(z_j/z_i)$. Applying (14) after this normal ordering proves

\[
\boxed{
\frac{\operatorname{Tr}(\xi(z_1)\cdots\xi(z_k)T_H)}{Z_H}
=\prod_{i<j}\mathscr L(z_j/z_i)
\exp\left[
\sum_{m\ge1}\frac{c_m\Theta_m}{m}
\left(\sum_i z_i^m\right)
\left(\sum_j z_j^{-m}\right)\right].}
\tag{18}
\]

Equation (18) is first an equality in the common convergence annulus described below; it then supplies a meromorphic continuation where that continuation is defined. The products of vertices are building blocks, not an assertion that $\mathcal A^{(k)}$ equals an unweighted $k$th power of the first vertex.

For one vertex,

\[
\frac{\operatorname{Tr}(\xi(z)T_H)}{Z_H}
=\exp\left(\sum_{m\ge1}\frac{c_m\Theta_m}{m}\right),
\tag{19}
\]

independently of $z$. The series is uniformly bounded on (4): from (13),
$|\Theta_m|\le4a^m/(1-a)^2$, while
$|c_m|\le2(P^{-m}+1)$ and $a/P<1$.
The apparent division by $1-x$ in the first-operator trace is removable at $x=1$, because

\[
\left|\frac{1-x^m}{1-x}\right|\le m
\qquad(|x|\le1).
\tag{20}
\]

Consequently the complete trace of $\mathcal A^{(1)}T_H$ also has a rank-independent bound. No mode or insertion order is omitted in this statement.

## Why the direct packet estimate stops

The formal commutator expansion in (17) converges for $|w|<P$. A radially ordered implementation of (18) consequently uses

\[
|z_{i+1}|<P|z_i|.
\tag{21}
\]

The thermal series in (18) is absolutely controlled by the physical source bound if every ratio of vertex radii is smaller than $P/a$. For $k$ radially ordered vertices, the two conditions require

\[
P^{-(k-1)}<\frac Pa,
\qquad\text{hence}\qquad P^k>a.
\tag{22}
\]

At (4), this sufficient common annulus exists up to six vertices, since $(4/5)^6>1/4$ and $(4/5)^7<1/4$. It cannot implement a packet whose size grows with rank. This is a limitation of the direct simultaneous expansion, not a divergence theorem for every analytically continued or symmetrized packet.

The thermal radius used here is attained within the allowed family: for $x=r>0$, $u=v=a$, and $p=P$, one has $c_m\Theta_m>0$ and $\lim_{m\to\infty}(c_m\Theta_m)^{1/m}=a/P$. Thus a larger common absolute-convergence annulus cannot be claimed uniformly merely by sharpening the triangle constants.

Deforming the nested circles to common radii crosses the pole $z_j=pz_i$. Its scalar residue is

\[
\operatorname*{Res}_{w=p}\mathscr L(w)
=-\frac{p(1-p)(1-x)}{1-px},
\tag{23}
\]

which is generically nonzero. The thermal factor is regular at the first such contact at the present radii. Thus the first contact is already an actual term of a contour deformation; it cannot be dropped because the one-vertex trace is bounded. A complete growing-packet construction must retain the appropriate contact terms and the operator's symmetrization.

A second limitation is visible without any contour. Since $\mathcal A(0)=p^{-E}$,

\[
\mathcal A(0)^2T_H=p^{-2E}T_H.
\tag{24}
\]

On the actual family

\[
x=r,\qquad u=v=-\frac14,\qquad
p=\frac45,\qquad q=\frac{5r}{64},
\tag{25}
\]

the first source eigenvalue is

\[
H_1=-\frac{36+5r}{64-5r}.
\]

For every $r>124/205$, $|H_1|>P^2$. The diagonal terms on the vectors $\mathsf p_1^D$ in (24) therefore have modulus $(|H_1|/P^2)^D$ and do not tend to zero. The absolute thermal trace diverges, with limiting ratio

\[
\frac{|H_1|}{P^2}\longrightarrow\frac{1025}{944}>1.
\tag{26}
\]

The product can still have an algebraic or meromorphic continuation; (26) says that the convergent trace estimate (10) cannot be applied independently twice. Ratios and inverse factors may cancel these degree weights, so this is not an obstruction to estimating the assembled Baxter operator.

## Exact location of the finite-rank inverse

Introduce the finite-shape rational function

\[
d_{y,\lambda}
=\prod_{(i,j)\in\lambda}
\frac{1-y p^{j-1}x^{1-i}}{1-y p^jx^{-i}}.
\tag{27}
\]

For each fixed partition and away from its poles, the following convergent product is an elementary identity:

\[
\boxed{
d_{y,\lambda}
=\prod_{j\ge0}
\frac{\mathcal A_\lambda(yp^{j+1}/x)}
{\mathcal A_\lambda(yp^j)}.}
\tag{28}
\]

To verify it, multiply (6) by $p^{|\lambda|}$ and telescope the $p$-Pochhammer products row by row. The contribution of row $i$ becomes

\[
\frac{(yx^{1-i};p)_{\lambda_i}}
{(ypx^{-i};p)_{\lambda_i}},
\]

which is exactly (27). The factors $p^{|\lambda|}$ cancel in every ratio in (28).

At $y=x^N$, (27) agrees with (3) on $\ell(\lambda)\le N$. On a longer partition the cell $(N+1,1)$ supplies a zero numerator; the resulting rational specialization is identically zero, and extends as zero across removable exceptional parameter values. Thus (28), with its inverse and this exact specialization retained, encodes the correct rank cutoff.

It cannot presently be replaced by the unweighted packet (11). In particular, the denominator $\mathcal A_\lambda(x^N)$ has a pole when $\ell(\lambda)>N$, and its reciprocal is part of the mechanism imposing the cutoff. Estimating numerator and inverse separately would lose that mechanism.

Nor is a Taylor expansion in $y$ automatically interchangeable with the physical shape sum. For the column $\lambda=(1^L)$, (27) has a generic pole at

\[
y_L=\frac{x^L}{p},\qquad |y_L|=\frac{r^L}{P}\longrightarrow0.
\tag{29}
\]

There is no nonzero Taylor disk common to all shapes. At the physical $y=x^N$, sufficiently long columns lie outside their individual Taylor disks. The already proved finite-rank absolute convergence applies after the specialization and cutoff; it does not remove this lack of a common expansion disk. Possible cancellations of poles in a completed traced expression would require a separate theorem.

## Remaining signed estimate

The new evaluated result is (11), together with the exact thermal correlation (18). The anisotropic condition $\eta<P$ permits a bounded complete unweighted packet at the physical source. Equations (22), (26), and (29) identify three distinct steps that this fact alone does not justify: an arbitrarily large direct nested packet, factorwise repeated thermal summation, and an interchange of the all-shape sum with a Taylor series for the rank operator.

What remains is a bound on the complete ratio (28), at $y=x^N$, inside the source trace of (2), keeping its inverse, cutoff, and any contour contacts assembled. No such bound below $27/1000$, or below the smaller alternative-radius allowance, has been established here. The original SU prefactor and all four charge extractions remain in (2); none of the auxiliary thermal identities is substituted for that observable.

No finite-rank experiment, independent review, shared-report edit, or commit was performed. The universal entropy proposition remains unresolved.
