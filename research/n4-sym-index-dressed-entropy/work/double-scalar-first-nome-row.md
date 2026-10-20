# Physical row at the first nome wall

Date: 2026-10-20. A long positive scalar row has an explicit, generically nonzero first-nome polar current after the complete physical elliptic source is included. At \(t_0^L=p^{-1}\), its internal residue and every spectator interaction reduce to finite theta products. The row therefore does not disappear when it reaches the first massive source pole. It becomes one theta-dressed original-root anchor coupled to the unchanged remaining physical kernel.

For generic nomes with \(|q|<|p|<1\), this residue has only an exponential-in-\(L\) internal bound. On the central original-root chart, its theta coupling has a fixed holomorphic neighborhood and a bound independent of \(L\) when the scalar phase stays away from the central phase. The actual collective filter remains close to one for a sparse row. A limiting argument also proves that this polar coefficient survives the complete original-root pairing within the fixed-deficit sector. Cancellation with other deficits is not addressed.

The full physical normalization is [fused kernel character](double-scalar-fused-hook-character.md). The spectator telescope is [axis contraction](double-scalar-axis-endpoint-contraction.md), equation (6a). The original-root chart and trace are [common mean](double-scalar-common-mean.md), and the actual filter is [collective core filter](double-scalar-collective-core-filter.md).

## Full physical row

Keep \(p,q\) fixed, enforce balance by \(w=pq/(tu)\), and write

$$
\Gamma(z)=\Gamma_e(z;p,q),\qquad
\theta(z;q)=(z;q)_\infty(q/z;q)_\infty,\qquad
\varkappa=(p;p)_\infty(q;q)_\infty.
\tag{1}
$$

The complete physical pair and Cartan factors are

$$
\mathfrak K(z)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
{\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)},
\qquad
\mathfrak c=\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)}.
\tag{2}
$$

Thus the physical integrand is \(\mathfrak c^N\prod_{i<j}\mathfrak K(z_i/z_j)B_N(Z)\). The regular factor \(e^{R_N}\), including its diagonal terms and balancing dependence, is already contained in (2). It must not be multiplied into these formulas again. The original \(U\)-to-\(SU\) divisor remains outside the complete expression.

For the \(L\)-slot row

$$
\mathcal A_{L,t}(v)=\{v,tv,\ldots,t^{L-1}v\},
\tag{3}
$$

the full internal activity, including its \(L\) Cartan factors and all logarithmic forward residues, is

$$
\boxed{
\mathfrak A_L(t,u)
=\varkappa
\frac{\displaystyle
\prod_{j=1}^{L}\Gamma(t^j)
\prod_{j=0}^{L-1}\Gamma(ut^{-j})}
{\displaystyle
\prod_{j=1}^{L-1}\Gamma(t^{-j})
\prod_{j=1}^{L}\Gamma(ut^j)}.
}
\tag{4}
$$

This is the one-row specialization of the full hook formula. It includes every nonadjacent internal interaction.

For a spectator \(y\), put \(z=v/y\). The entire row–spectator interaction is

$$
\mathfrak S_L(z;t,u)
=\prod_{j=0}^{L-1}\mathfrak K(t^jz)
=
\frac{\Gamma(t^Lz)\Gamma(uz)\Gamma(t/z)\Gamma(ut^{1-L}/z)}
{\Gamma(z)\Gamma(ut^Lz)\Gamma(t^{1-L}/z)\Gamma(tu/z)}.
\tag{5}
$$

All remaining spectator–spectator factors and the insertion \(B_N(\mathcal A_{L,t}(v),Y)\) are untouched. No smaller-rank physical source is substituted.

## Exact first-nome residue

Assume \(L\ge2\), choose a branch \(t_0^L=p^{-1}\), and exclude the other simultaneous nome and scalar resonances. In particular, \(\theta(t_0^j;q)\ne0\) for \(1\le j\le L\). The elementary equations

$$
\Gamma(pz)=\theta(z;q)\Gamma(z),\qquad
\Gamma(z)\sim\frac{1}{\varkappa(1-z)}
\quad(z\to1)
\tag{6}
$$

give

$$
\Gamma(t^L)
\sim
\frac{1}{\varkappa\,\theta(p^{-1};q)(1-pt^L)}.
\tag{7}
$$

At the wall, \(t_0^{-j}=p\,t_0^{L-j}\). Therefore the other pure-\(t\) factors in (4) satisfy

$$
\prod_{j=1}^{L-1}
\frac{\Gamma(t_0^j)}{\Gamma(t_0^{-j})}
=
\prod_{j=1}^{L-1}\frac{1}{\theta(t_0^j;q)},
\tag{8}
$$

while the complete \(u\)-dependent ratio satisfies

$$
\frac{\prod_{j=0}^{L-1}\Gamma(ut_0^{-j})}
{\prod_{j=1}^{L}\Gamma(ut_0^j)}
=\prod_{j=1}^{L}\theta(ut_0^j;q).
\tag{9}
$$

Define

$$
\mathcal V_L(u;t_0)
=\prod_{j=1}^{L}
\frac{\theta(ut_0^j;q)}{\theta(t_0^j;q)}.
\tag{10}
$$

The exact principal part and logarithmic residue are

$$
\boxed{
\mathfrak A_L(t,u)
=\frac{\mathcal V_L(u;t_0)}{1-pt^L}+O(1),
\qquad
\operatorname*{Res}_{t=t_0}
\mathfrak A_L(t,u)\frac{dt}{t}
=-\frac{\mathcal V_L(u;t_0)}{L}.
}
\tag{11}
$$

The coefficient is generically nonzero. Thus the complete physical heavy factor does not cap this row or cancel its first nome pole.

The spectator telescope also collapses:

$$
\boxed{
\mathfrak S_L(z;t_0,u)
=
\mathcal S(z;t_0,u)
:=
\frac{\theta(uz/p;q)\theta(ut_0/z;q)}
{\theta(z/p;q)\theta(t_0/z;q)}.
}
\tag{12}
$$

This follows by applying (6) to the four gamma ratios in (5). It is an identity of canceled meromorphic functions, including at a removable center diagonal. Only \(t_0\), rather than the whole far alphabet, remains in this physical interaction.

## Complete fixed-deficit coefficient

Set

$$
D=L-1,\qquad r=N-L+1,
\qquad
Z_{a,L}=
\{v_i:i\ne a\}\sqcup\mathcal A_{L,t_0}(v_a).
\tag{13}
$$

Let \(\mathfrak G_{N,r}[B_N]\) be the complete positive Young density with the full physical activities and pair factors (2), and with \(B_N\) still evaluated on its complete \(N\)-slot alphabet.

At generic \(u,V,p,q\), only a length-\(L\) row can have the pure divisor \(t^L=p^{-1}\) among diagrams of total deficit \(L-1\). In the hook numerator, a pure factor \(\Gamma(t^L)\) requires a leg-zero box with arm \(L-1\); its diagram already has \(L\) boxes and must be that row. All other diagrams are singletons. The other gamma arguments are regular on this pure divisor at generic parameters. Frozen cross-cluster factors introduce no additional parameter-only pole.

Consequently the principal coefficient of the complete density is exactly

$$
\boxed{
\begin{aligned}
\lim_{t\to t_0}(1-pt^L)\,
\mathfrak G_{N,r}[B_N](V)
={}&
\mathcal V_L(u;t_0)\,\mathfrak c(t_0,u)^{r-1}\\
&\times\sum_{a=1}^{r}
\left[\prod_{\substack{i<j\\i,j\ne a}}
\mathfrak K(v_i/v_j;t_0,u)\right]
\left[\prod_{j\ne a}\mathcal S(v_a/v_j;t_0,u)\right]
B_N(Z_{a,L}).
\end{aligned}
}
\tag{14}
$$

The signed retained rank is \(r-1=N-L\); the row anchor is still the original root \(v_a\). Equation (14) is the complete coefficient, not a selected residue flag.

It also holds with the original-root Fourier factor \(e^{2\pi i\lambda\sum_i\xi_i}\) inserted, for the same real \(\lambda\). The gamma replacements are pointwise and do not move any root or add the complex row offsets to that Fourier sum. The original common-mean chart, affine trace, endpoint faces, and their induced measure therefore remain unchanged.

## Actual collective filter

At the first nome wall every row slot satisfies

$$
1\le |t_0^j|\le |p|^{-1},
\qquad 0\le j<L.
\tag{15}
$$

Write the original roots as \(v_i=z_*e^{2\pi i\xi_i}\), with \(\sum_i\xi_i=0\) and \(|\xi_i|\le L_0\). Retain all \(N\) slots in

$$
Q_N=1-\frac{p_1(Z)p_{-1}(Z)}{N^2}
=-A_+-A_--A_+A_-.
\tag{16}
$$

For the complete alphabet \(Z_{a,L}\), the \(N-L\) unaffected slots and all \(L\) row slots give the elementary bound

$$
|A_\pm|
\le
\epsilon_0+\frac{L}{N}(1+|p|^{-1})
=:d,
\qquad
\epsilon_0=\sup_{|\xi|\le L_0}|e^{2\pi i\xi}-1|.
\tag{17}
$$

Thus \(|Q_N|\le2d+d^2\). For the actual central filter \(B_N=C_K(Q_N)\), the established complex plateau estimate gives

$$
2d+d^2\le\frac{c_0}{2A_0}
\quad\Longrightarrow\quad
|B_N(Z_{a,L})-1|\le e^{-c_0K/2}.
\tag{18}
$$

The constants \(c_0,A_0\) are the original filter constants. This holds uniformly in its degree \(K\). A sufficiently small fixed central width and sparse \(L/N\) meet (18). No row slot is omitted, and the normalization remains \(N^2\).

The first nome pole is therefore compatible with the actual central filter. It is not removed by that filter's analytic central localization.

## Nonzero original-root pairing

There is a direct noncancellation statement within this fixed-deficit current. Work first in a pole-clear nome patch

$$
0<|q|<|p|<1,
\tag{19}
$$

with generic phases, and let \(u\to1\) from \(|u|>1\). For each fixed \(N,L\), choose \(u\) close enough to one that no other massive sheet meets the relevant common root contours. One can, for example, take its positive radial log sufficiently small compared with \(-\log|p|/L^2\).

The coefficient in (14) obeys

$$
\mathcal V_L(u;t_0)\longrightarrow1,\qquad
\mathcal S(z;t_0,u)\longrightarrow1,\qquad
\mathfrak K(z;t_0,u)\longrightarrow1
\tag{20}
$$

for almost every unit root ratio. The first two limits are uniform on the root contours. For the last, the only moving diagonal factor has the canceled local form

$$
\frac{(1-z)(1-z^{-1})}
{(1-uz)(1-u/z)}
\tag{21}
$$

times a bounded analytic factor. It has a uniform bound on \(|z|=1\) as \(u>1\) approaches one radially. Thus dominated convergence is available for fixed rank.

Extraction of the \(t\)-pole before this limit is also compatible with the root pairing. Approach \(pt^L=1\) radially from below. The potentially dangerous row–spectator quotient in (5) is, up to a bounded analytic factor,

$$
\frac{\Gamma(pt^Lz)}{\Gamma(z)}
\sim\frac{1-z}{1-pt^Lz}.
\tag{22}
$$

It is uniformly bounded on the unit circle from that side. Other shapes have no first nome contact after the preceding small choice of \(u-1\). Equation (14) therefore gives the actual pole coefficient of the paired fixed-deficit density. Any subsequent change of contour prescription must retain its induced polar correction.

Let \(\chi_{\rm com}\) be the unchanged symmetric common-root chart indicator, and let

$$
\mathfrak C_{N,L}[B_N]
=\frac1{r!}\int_{\mathbb T^r}
\chi_{\rm com}(V)\,
\mathfrak G_{N,r}[B_N](V)\,d\mu(V).
\tag{23}
$$

The same argument applies to the full root torus by taking \(\chi_{\rm com}=1\). Root permutation symmetry and (20) yield

$$
\boxed{
\begin{aligned}
&\lim_{u\to1^+}
\mathfrak c(t_0,u)^{-(r-1)}
\operatorname*{Res}_{t=t_0}
\mathfrak C_{N,L}[B_N]\frac{dt}{t}\\
&\hspace{2cm}
=-\frac1{L(r-1)!}
\int_{\mathbb T^r}
\chi_{\rm com}(V)\,B_N(Z_{1,L})\,d\mu(V).
\end{aligned}
}
\tag{24}
$$

For \(B_N=1\), the integral is the strictly positive chart volume; on the full root torus it is one. Under (18), the filtered integral differs from the same positive volume by at most its product with \(e^{-c_0K/2}<1\), so it is also nonzero.

This calculation includes the original trace: in the common-mean coordinates, (23) is precisely its coarea integral over \(\sum_i\xi_i=0\), followed by the unit common-mean integral. If the trace is represented first by a real Fourier integral, (14) keeps that phase unchanged and (24) is obtained after restoring it. No complex row coordinate becomes an original-root trace variable.

Nonzero values near \(u=1\) prove that this pole coefficient is not identically zero as a meromorphic function of \(u\). In the pole-clear exterior annulus it is holomorphic, so generic \(u\) near the cubic phase also has a nonzero coefficient. This does not assert a lower bound at every particular physical parameter.

For \(L\ge2\), the original abelian divisor is finite and nonzero at generic points of this wall, so its exact removal does not cancel the pole. The statement concerns the indicated fixed-deficit original-root pairing; a subsequent transverse coefficient extraction or the complete sum over deficits can still involve further cancellation.

## Size of the new insertion

Write \(\beta_p=-\log|p|>0\). Under (19), the theta product gives a positive constant

$$
c_{p,q}=
\prod_{n\ge1}
(1-|q|^n/|p|)(1-|q|^n)>0.
\tag{25}
$$

For \(1\le j\le L\),

$$
|\theta(t_0^j;q)|
\ge c_{p,q}(|t_0|^j-1)
\ge c_{p,q}\frac{j\beta_p}{L}.
\tag{26}
$$

On a fixed compact set of \(u\)'s, the numerator theta factors in (10) have a common upper bound \(M_{p,q,u}\). Hence

$$
\boxed{
|\mathcal V_L(u;t_0)|
\le
\left(\frac{M_{p,q,u}}{c_{p,q}\beta_p}\right)^L
\frac{L^L}{L!}
\le C_{p,q,u}^{\,L}.
}
\tag{27}
$$

There is no \(L^2\log L\) or \(L\log L\) loss in this bound.

On the central original-root chart, assume the phase of \(t_0\) stays a fixed distance from all central root-ratio phases. The denominator \(\theta(z/p;q)\) then has a fixed radial nome gap, and \(\theta(t_0/z;q)\) has an angular gap at its unit-radius zero and fixed gaps to its other nome zeros. Thus \(\mathcal S\) is holomorphic on a fixed complex neighborhood of these root ratios and

$$
\sup|\mathcal S(z;t_0,u)|\le C_{p,q,u}
\tag{28}
$$

uniformly in \(L\). Such branches occur near the cubic phase: when \(3\mid L\), one may take \(t_0=\omega\exp[-\operatorname{Log}(p)/L]\), with \(\omega^3=1\) and \(\omega\ne1\).

The product of \(N-L\) theta couplings therefore has the elementary bound \(C^{N-L}\) on that domain. More substantially, it is an explicit holomorphic one-anchor multiplier of the still-signed physical rank-\(N-L\) core. Applying a particular signed-core theorem requires matching this neighborhood to that theorem's full domain; equation (28) alone is not that application.

## Consequence for fixed exterior radius

The first massive wall has radial location

$$
\log|t_0|=\frac{\beta_p}{L}.
\tag{29}
$$

These walls approach the scalar unit circle as \(L\) grows and occur for sparse deficits \(D=L-1\). They already have nonzero complete physical fixed-deficit coefficients after the original-root pairing. The physical gamma source therefore supplies additional polar currents in a fixed-radius continuation; it does not automatically erase the far-row evaluation.

Equations (11), (12), (14), and (27) give a concrete useful replacement at this first wall: the row's gamma source becomes a linearly bounded theta activity, one theta-dressed original anchor, the unchanged signed spectator kernel, and the actual full-\(N\) collective filter.

This is not yet a broad continuation theorem. Successive \(p\)- and \(q\)-nome layers, coincident nome walls such as \(p=q\), interactions between several long rows, the full relative contour completion, and cancellation across deficits remain to be controlled. In particular, no noncancellation claim for the complete sum over deficits follows from (24).
