# Physical row through successive nome layers

Date: 2026-10-20. The full physical row admits an exact theta reduction at every primitive nome wall \(t^\ell=p^{-A}q^{-B}\). At a pure \(p\)- or \(q\)-wall, the highest pole at deficit \(D=k(\ell-1)\) is exactly the contribution of \(k\) minimal rows. Its exceptional theta count is \(O(D^2)\) at a fixed exterior scalar radius. Theta quasi-periodicity also cancels an apparent cubic growth in the shift action: the internal exponent is quadratic in row length, and a row-pair exponent is quadratic in their combined size.

These statements do not establish summability of the continued physical current. The theta denominators retain moving anchor poles, higher Laurent coefficients are needed for a scalar residue, and mixed \(p,q\)-walls have additional reciprocal-gamma poles. The actual central filter grows very rapidly on a far row alphabet; pairing it with the diffuse filter on the same current removes that growth exactly, as proved in [nome filter recombination](double-scalar-nome-filter-recombination.md).

The starting normalization is [physical row at the first nome wall](double-scalar-first-nome-row.md), and the general Young activity is [full kernel character](double-scalar-fused-hook-character.md). All formulas below retain the complete physical alphabet, the original collective statistic, and the original-root Fourier marks. The regular exponential source is already included in the full elliptic kernel.

## Nome shift

Fix generic multiplicatively independent nomes \(0<|p|,|q|<1\), and put

$$
\Gamma(z)=\Gamma_e(z;p,q),\qquad
\beta_p=-\log|p|,\qquad
\beta_q=-\log|q|.
\tag{1}
$$

For \(A,B\ge0\), not both zero, define

$$
P=p^Aq^B,\qquad
T_{A,B}(z)=\frac{\Gamma(Pz)}{\Gamma(z)}.
\tag{2}
$$

The gamma functional equations give the exact finite product

$$
\boxed{
T_{A,B}(z)
=
\prod_{i=0}^{A-1}\theta(p^iz;q)
\prod_{h=0}^{B-1}\theta(q^hp^Az;p).
}
\tag{3}
$$

Empty products are one. Formula (3) contains \(A+B\) theta factors and is valid as an identity of meromorphic functions.

Choose a wall and a branch

$$
t_0^\ell=P^{-1},\qquad
\delta=\log|t_0|>0,\qquad
\ell\delta=A\beta_p+B\beta_q.
\tag{4}
$$

Call the wall primitive if no \(0<j<\ell\) satisfies \(t_0^j=p^{-a}q^{-b}\) for integers \(a,b\ge0\). Assume \(\ell\ge2\). Under the generic nome assumption, all subsequent pure-\(t\) resonances occur at multiples of \(\ell\). A nonprimitive presentation must first be reduced to its minimal resonant length; otherwise the simple-row residue below is not the appropriate formula.

Write \(T=T_{A,B}\). The complete internal activity of the minimal \(\ell\)-slot row is

$$
\mathfrak A_\ell(t,u)
=\varkappa
\frac{
\prod_{j=1}^{\ell}\Gamma(t^j)
\prod_{j=0}^{\ell-1}\Gamma(ut^{-j})
}{
\prod_{j=1}^{\ell-1}\Gamma(t^{-j})
\prod_{j=1}^{\ell}\Gamma(ut^j)
},
\qquad
\varkappa=(p;p)_\infty(q;q)_\infty.
\tag{5}
$$

At the primitive wall, the only singular pure factor in (5) is \(\Gamma(t^\ell)\). The gamma pole at one and the identities \(t_0^{-j}=Pt_0^{\ell-j}\) give

$$
\Gamma(t^\ell)
\sim
\frac{1}{\varkappa\,T(t_0^\ell)(1-Pt^\ell)},
\tag{6}
$$

$$
\prod_{j=1}^{\ell-1}
\frac{\Gamma(t_0^j)}{\Gamma(t_0^{-j})}
=\prod_{j=1}^{\ell-1}T(t_0^j)^{-1},
\qquad
\frac{\prod_{j=0}^{\ell-1}\Gamma(ut_0^{-j})}
{\prod_{j=1}^{\ell}\Gamma(ut_0^j)}
=\prod_{j=1}^{\ell}T(ut_0^j).
\tag{7}
$$

Consequently

$$
\boxed{
\mathfrak A_\ell(t,u)
=\frac{V_{\ell;A,B}(u)}{1-Pt^\ell}+O(1),
\qquad
V_{\ell;A,B}(u)
=\prod_{j=1}^{\ell}\frac{T(ut_0^j)}{T(t_0^j)},
}
\tag{8}
$$

and

$$
\operatorname*{Res}_{t=t_0}
\mathfrak A_\ell(t,u)\frac{dt}{t}
=-\frac{V_{\ell;A,B}(u)}{\ell}.
\tag{9}
$$

The coefficient is generically nonzero. Both pure and mixed nome walls satisfy (8) for the minimal row.

## Spectator and row interaction

For a spectator ratio \(z=v/y\), the full physical telescope is

$$
\mathfrak S_L(z;t,u)
=
\frac{
\Gamma(t^Lz)\Gamma(uz)\Gamma(t/z)\Gamma(ut^{1-L}/z)
}{
\Gamma(z)\Gamma(ut^Lz)\Gamma(t^{1-L}/z)\Gamma(tu/z)
}.
\tag{10}
$$

At the minimal wall it becomes

$$
\boxed{
S(z)
=\mathfrak S_\ell(z;t_0,u)
=\frac{T(uz/P)T(ut_0/z)}
{T(z/P)T(t_0/z)}.
}
\tag{11}
$$

This formula includes all interactions of the far row with that spectator. The spectator remains an original physical slot. No replacement source of a smaller rank has been introduced.

For rows of lengths \(L,H\), with anchor ratio \(z\), the exact cross product before specialization is

$$
\mathfrak R_{L,H}(z;t,u)
=
\prod_{a=0}^{L-1}\prod_{b=0}^{H-1}
\mathfrak K(t^{a-b}z)
=\prod_{b=0}^{H-1}\mathfrak S_L(t^{-b}z;t,u).
\tag{12}
$$

For two minimal rows, use \(t_0^{-\ell}=P\) in (11):

$$
\boxed{
R(z)
=\mathfrak R_{\ell,\ell}(z;t_0,u)
=\prod_{j=1}^{\ell}
\frac{T(uzt_0^j)T(ut_0^j/z)}
{T(zt_0^j)T(t_0^j/z)}.
}
\tag{13}
$$

In particular,

$$
R(1)=V_{\ell;A,B}(u)^2
\tag{14}
$$

at generic parameters. There is no automatic quadratic zero at coincident row anchors after the nome specialization. The center limit and the nome-wall limit need not commute: moving pole factors can cancel the pre-specialization center zero.

The denominator in (13) also retains actual anchor poles. For example, take a first pure-\(p\) wall, real \(p\), and \(t_0=\omega p^{-1/\ell}\) with \(\ell\) divisible by three. The \(j=3\) factor has an anchor pole near \(z=t_0^{-3}\), at distance \(O(1/\ell)\) from the central diagonal. Thus the first-nome spectator neighborhood from the single-row result does not extend unchanged to a pair of long rows.

More generally, if \(L=m\ell\), then (11) holds for that row with \(P\) replaced by \(P^m\) and \(T\) by \(T_{mA,mB}\). Equation (12) then gives its cross interaction with an arbitrary other row. This is a finite theta formula for the cross interaction; its internal activity can have a higher-order pole and still needs its full Laurent expansion.

## Pole order of a Young activity

Let \(\lambda_1\ge\lambda_2\ge\cdots\) be a positive Young diagram, with \(\lambda_j=0\) eventually. At generic \(u\), the exact order of its internal physical activity at the primitive wall is

$$
\boxed{
h_\lambda
=
\sum_{j\ge1}
\left\lfloor\frac{\lambda_j-\lambda_{j+1}}{\ell}\right\rfloor
+\iota
\left\lfloor\frac{\lambda_1-1}{\ell}\right\rfloor,
\qquad
\iota=\mathbf1_{A>0,\ B>0}.
}
\tag{15}
$$

To see this directly from the full hook formula, a numerator gamma factor has a pure \(t\)-argument only at a box of leg zero. In row \(j\), those positive exponents run from one through \(\lambda_j-\lambda_{j+1}\), so their poles give the first sum. In the denominator, a pure inverse content occurs on the first row. Its reciprocal gamma has a pole at \(t_0^{-m\ell}=P^m\) precisely when both nome exponents are positive, because the gamma zeros are \(p^{a+1}q^{b+1}\). This gives the second term. All other factors have a nonzero power of generic \(u\).

For a row of length \(L\), this reads

$$
h_{(L)}
=\left\lfloor\frac L\ell\right\rfloor
+\iota\left\lfloor\frac{L-1}{\ell}\right\rfloor.
\tag{16}
$$

Thus a mixed nome wall has a double pole already for \(L=\ell+1\). At total deficit \(2\ell-2\), the single row of length \(2\ell-1\) and two minimal rows both have order two. At still larger deficits, a single longer row can have an order greater than the number of minimal rows fitting that deficit. Mixed walls therefore do not admit the pure-wall classification below.

Equations (15) and (16) describe the frozen-root density at generic distinct root ratios. A root-contour pinch can add further analytic structure to its pairing. These equations alone do not justify interchanging a Laurent expansion with a moving original-root integral.

## Complete highest pole at a pure wall

Suppose \(AB=0\), and set

$$
D=k(\ell-1),\qquad
r=N-D,\qquad
n=r-k=N-k\ell.
\tag{17}
$$

For every diagram with positive pole order,

$$
h_\lambda\le
\left\lfloor\frac{\lambda_1}{\ell}\right\rfloor,
\qquad
|\lambda|-1\ge h_\lambda\ell-1.
\tag{18}
$$

If the total pole order is \(h\) and there are \(a\) polar diagrams, then \(a\le h\), and their total deficit is at least \(h\ell-a\ge h(\ell-1)\). At the value of \(D\) in (17), order \(k\) is therefore maximal. Equality forces \(a=k\), one unit of pole order per diagram, and exactly \(\ell\) boxes per diagram. Each must have width \(\ell\), hence be a minimal row. Every other diagram is a singleton.

Let

$$
\mathfrak c=\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)}
\tag{19}
$$

and let \(\mathfrak G_{N,r}[B_N](V)\) be the complete positive Young density with the full physical kernel and its unchanged \(N\)-slot insertion. For a \(k\)-element subset \(I\subset\{1,\ldots,r\}\), put

$$
Z_I=
\bigsqcup_{a\in I}\{v_a,t_0v_a,\ldots,t_0^{\ell-1}v_a\}
\sqcup\{v_j:j\notin I\}.
\tag{20}
$$

The exact highest Laurent coefficient is

$$
\boxed{
\begin{aligned}
\lim_{t\to t_0}(1-Pt^\ell)^k
\mathfrak G_{N,r}[B_N](V)
={}&V_{\ell;A,B}(u)^k\mathfrak c(t_0,u)^n\\
&\times
\sum_{\substack{I\subset[r]\\|I|=k}}
\left[\prod_{\substack{i<j\\i,j\notin I}}
\mathfrak K(v_i/v_j;t_0,u)\right]\\
&\times
\left[\prod_{\substack{a\in I\\j\notin I}}S(v_a/v_j)\right]
\left[\prod_{\substack{a<b\\a,b\in I}}R(v_a/v_b)\right]
B_N(Z_I).
\end{aligned}
}
\tag{21}
$$

The retained core rank is \(n=N-k\ell\). There are \(k\) original row anchors, and all \(k\ell\) row slots remain in \(B_N\). Under a common symmetric root pairing, the subset sum and the original \(1/r!\) combine as

$$
\frac1{r!}\binom rk=\frac1{k!\,n!}.
\tag{22}
$$

This is the exact combinatorial factor, with no extra \(\ell^{-k}\). There is only one scalar variable \(t\).

In particular, the highest coefficient is not the full scalar residue when \(k>1\). With

$$
h=1-Pt^\ell,\qquad
F(t)=h^{-k}H(h),
\tag{23}
$$

the logarithmic scalar residue is

$$
\boxed{
\operatorname*{Res}_{t=t_0}F(t)\frac{dt}{t}
=-\frac1\ell
[h^{k-1}]\frac{H(h)}{1-h}.
}
\tag{24}
$$

The lower principal coefficients, including those from Young classes of smaller pole order, contribute to (24). Multiplying independent simple-row residues would discard these terms.

The root Fourier factor \(e^{2\pi i\lambda\sum_{a=1}^r\xi_a}\) can be inserted in every identity. Its \(r\) marks remain the original roots; the complex row offsets do not enter that sum. No common-mean deformation, endpoint prescription, or affine trace has been changed.

## Quadratic theta count

For the highest pure-wall coefficient (21), the row activities contribute \(2k\ell(A+B)\) theta factors, counting numerators and denominators. The row pairs contribute \(4\ell(A+B)\binom{k}{2}\). Thus the total exceptional count is exactly

$$
2\ell(A+B)k^2.
\tag{25}
$$

Each retained core slot carries \(4k(A+B)\) additional spectator theta factors. Put \(M=k\ell\), so \(M\le2D\). At fixed \(\delta\), (4) yields

$$
A+B\le\frac{\ell\delta}{\min(\beta_p,\beta_q)}.
\tag{26}
$$

Hence

$$
2\ell(A+B)k^2
\le\frac{2\delta}{\min(\beta_p,\beta_q)}M^2,
\qquad
4k(A+B)
\le\frac{4\delta}{\min(\beta_p,\beta_q)}M.
\tag{27}
$$

This gives an exact representation by a retained physical core, \(O(D)\) theta flavors per core slot, and \(O(D^2)\) exceptional theta factors. A count of factors is not a norm bound: their denominators and the induced root current still need control.

## Quadratic shift action

The mixed shift in (3) initially appears to contribute a monomial \(u^{-AB\ell}\) to the row activity, which could be cubic at fixed \(\delta\). The other theta shifts cancel its cubic part.

Indeed, theta quasi-periodicity gives

$$
\frac{T_{A,B}(uz)}{T_{A,B}(z)}
=
u^{-AB}
\prod_{i=0}^{A-1}
\frac{\theta(up^iz;q)}{\theta(p^iz;q)}
\prod_{h=0}^{B-1}
\frac{\theta(uq^hz;p)}{\theta(q^hz;p)}.
\tag{28}
$$

For any \(z\ne0\), choose

$$
m_q(z)=\left\lfloor\frac{\log|z|}{\beta_q}\right\rfloor,
\qquad
1\le|q^{m_q(z)}z|<|q|^{-1}.
\tag{29}
$$

Then, exactly,

$$
\frac{\theta(uz;q)}{\theta(z;q)}
=
u^{m_q(z)}
\frac{\theta(uq^{m_q(z)}z;q)}
{\theta(q^{m_q(z)}z;q)}.
\tag{30}
$$

The analogous identity holds for base \(p\). Applying (30) to (28) and then to every factor in \(V_{\ell;A,B}\), the total monomial exponent is

$$
\begin{aligned}
E={}&-AB\ell
+\sum_{i=0}^{A-1}\sum_{j=1}^{\ell}
\left\lfloor\frac{j\delta-i\beta_p}{\beta_q}\right\rfloor\\
&+\sum_{h=0}^{B-1}\sum_{j=1}^{\ell}
\left\lfloor\frac{j\delta-h\beta_q}{\beta_p}\right\rfloor.
\end{aligned}
\tag{31}
$$

Let \(S=A\beta_p+B\beta_q=\ell\delta\). Summing the unfloored quantities explicitly gives

$$
\boxed{
E=
\frac{S^2}{2\beta_p\beta_q}
+\frac{\ell}{2}
\left(\frac{A\beta_p}{\beta_q}
+\frac{B\beta_q}{\beta_p}\right)
+\varepsilon,
\qquad
-\ell(A+B)<\varepsilon\le0.
}
\tag{32}
$$

Thus \(E=O_{p,q,\delta}(\ell^2)\). Every remaining theta argument lies in a fixed compact annulus, and there are \(\ell(A+B)=O(\ell^2)\) ratios. Their numerator magnitudes are uniformly bounded for \(u\) in a fixed compact set. Their denominator magnitudes need not have a uniform positive lower bound.

There is a related cancellation in each spectator factor. The two input radial logs in (11) are

$$
x_1=\log|z|+S,\qquad x_2=\delta-\log|z|,
\tag{33}
$$

whose sum is \(S+\delta\). The combined exponent after folding satisfies

$$
\boxed{
E_S=
\frac{A\beta_p}{\beta_q}
+\frac{B\beta_q}{\beta_p}
+\delta\left(\frac A{\beta_q}+\frac B{\beta_p}\right)
+\varepsilon_S,
\qquad
-2(A+B)<\varepsilon_S\le0.
}
\tag{34}
$$

In particular, \(E_S=O_{p,q,\delta}(\ell)\), uniformly in the anchor radial log. Summing over a second row of length \(H\) gives a shift exponent \(O(\ell H)\). The same argument with \(A,B\) replaced by \(mA,mB\) gives \(O(LH)\) for a resonant row of length \(L=m\ell\).

Equations (32) and (34) eliminate a cubic shift-action obstruction. They do not remove the remaining theta contact problem. Treating every denominator separately with a polynomially small gap could still cost \(O(D^2\log N)\), rather than the desired \(O(D^2+D\log N)\).

## Actual filter on a far alphabet

For a collection of rows and an unchanged retained alphabet \(Y\), the exact moments are

$$
p_{\pm1}(Z)
=p_{\pm1}(Y)
+\sum_a v_a^{\pm1}
\frac{1-t^{\pm L_a}}{1-t^{\pm1}}.
\tag{35}
$$

For \(k\) minimal rows at the wall, this becomes

$$
p_1(Z)=p_1(Y)+\frac{1-P^{-1}}{1-t_0}\sum_{a=1}^k v_a,
\qquad
p_{-1}(Z)=p_{-1}(Y)+\frac{1-P}{1-t_0^{-1}}\sum_{a=1}^k v_a^{-1}.
\tag{36}
$$

Assume the original roots lie in a sufficiently small central chart, \(k\ell\le\kappa N\) with fixed small \(\kappa\), and the scalar phase stays a fixed distance from one. If \(k|P|^{-1}\gg N\), the row contribution dominates \(p_1\), while the retained core dominates \(p_{-1}\). Consequently

$$
|Q_N(Z)|
=\left|1-\frac{p_1(Z)p_{-1}(Z)}{N^2}\right|
\asymp
\frac{k}{N}|P|^{-1}.
\tag{37}
$$

The constants depend on the chart and scalar phase, not on the depth of the row. For one row with \(L\asymp\kappa N\) and fixed positive exterior log \(\delta\),

$$
\log|Q_N(Z)|
=L\delta-\log N+O(1).
\tag{38}
$$

Such arbitrarily deep primitive pure-\(p\) walls exist along a sequence: take prime \(L\), choose \(A\) coprime to \(L\) with \(A\beta_p/L=\delta+O(1/L)\), and choose the \(L\)-th root branch near the desired cubic phase. Generic independent nomes exclude the additional coincidences.

This growth is relevant to the actual central filter, not only to an arbitrary holomorphic test source. Let

$$
J=\lceil K\tau\rceil,\qquad
C_K(q)=1-\sum_{j=J}^K\binom Kj q^j(1-q)^{K-j},
\qquad 0<\tau<1.
\tag{39}
$$

Its leading coefficient and derivative are

$$
b_K=(-1)^{K-J+1}\binom{K-1}{J-1},
\qquad
C_K'(q)
=-K\binom{K-1}{J-1}q^{J-1}(1-q)^{K-J}.
\tag{40}
$$

Integrating the finite expansion of (40) gives the exact polynomial

$$
C_K(q)
=1+b_K
\sum_{h=0}^{K-J}
\frac{K}{K-h}\binom{K-J}{h}(-1)^h q^{K-h}.
\tag{41}
$$

For \(|q|\gg K\),

$$
C_K(q)
=b_Kq^K\left(1+O_\tau(K/|q|)\right).
\tag{42}
$$

For example, the relative contribution of the terms with \(h\ge1\) is bounded by

$$
\frac KJ
\left[\left(1+\frac1{|q|}\right)^{K-J}-1\right].
\tag{43}
$$

The constant term is negligible in the same regime. With the actual filter degree \(K\asymp_\beta N^2\), equations (38) and (42) give

$$
\log|C_K(Q_N(Z))|
=K\bigl(L\delta-\log N+O(1)\bigr)
+\log\binom{K-1}{J-1}
+o(1).
\tag{44}
$$

For \(L\asymp\kappa N\), its leading growth is of order \(N^3\). Therefore the individual central insertion on a far nome alphabet does not satisfy the desired quadratic source-norm allowance.

This is a pointwise statement, not a lower bound for a signed period. More decisively, the actual companion filter obeys

$$
C_K(Q_N)+D_K(Q_N)=1.
\tag{45}
$$

On a common physical nome current, (45) cancels all positive-order filter jets as well as their values. The proof in [nome filter recombination](double-scalar-nome-filter-recombination.md) applies to the higher-order poles in (15) and (24). Thus the growth in (44) obstructs a separate central-source norm estimate, but it does not obstruct the paired unfiltered nome current.

## Remaining continuation problem

The exact algebra now supplies a finite theta description at every primitive nome layer, a complete highest-pole classification at pure walls, a retained signed core of rank \(N-k\ell\), and quadratic exceptional factor and shift-action counts. These are properties of the actual full physical kernel.

Three steps remain before this becomes a fixed-exterior continuation estimate.

* The moving theta poles in the anchor variables must be handled with the actual original-root current, including its endpoints and intersections. The finite formula does not place those poles outside a fixed source tube.
* The full principal part, rather than only (21), must be controlled. Mixed walls include the extra Young classes in (15), and scalar residues at any higher-order wall use the jets in (24).
* After pairing the central and diffuse filters on each common nome stratum, the unfiltered theta current must have a bound that is summable over layers and compatible with the remaining scalar polar contributions.

No such bound or global cancellation is established here. In particular, the quadratic counts do not justify replacing the completed relative current by an arbitrary pole-free product contour.
