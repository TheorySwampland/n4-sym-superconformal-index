# Extensive source trace away from the unit scalar phase

Date: 2026-10-28. Status: new analytic reduction; the original entropy equality remains unresolved. The derivation has not received independent review.

The complete original coefficient array admits an entropy-preserving limit in which the retained source order is extensive and its Cauchy integral omits a fixed, nonzero arc around the scalar phase \(x=1\). The arc is chosen after the source fraction and before the rank limit. This removes an actual part of the signed coefficient integral; it is different from subtracting the principal part of a scalar pole. A second result identifies the real-scalar Hall–Littlewood rank weights as a positive bounded operator and gives an exact occupation representation for the fully assembled trace. On the antipodal regulator \(x=-e^{-\tau/N^2}\), it proves subquadratic signed pressure on an explicit open set of three independent complex transverse variables, and exponentially suppresses every retained extensive source tail there. These results do not supply the missing coefficient lower bound or control a scalar phase arc around the antipodal point.

## Source and convention

The authoritative problem is [the original four-charge statement](../input/81-n4-sym-index-dressed-entropy.md). Write its independent variables as \((x,u,v,p)\), with \(q=xuv/p\), and put

\[
 f_m=x^m+g_m,
 \qquad g_m=(1-x^m)h_m,
 \qquad
 h_m=\frac{u^m+v^m-(uv)^m-p^m-q^m+(pq)^m}
 {(1-p^m)(1-q^m)}.
 \tag{1}
\]

Let \(n=N^2\). The insertion marker is attached once per regular-source occurrence, without an Adams substitution:

\[
 I_N(w)=(1-x)\int_{U(N)}
 \exp\left(\sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2\right)
 \exp\left(w\sum_{m\ge1}\frac{g_m}{m}
 (|\operatorname{Tr}U^m|^2-1)\right)dU.
 \tag{2}
\]

Thus \(I_N(1)\) is the specified \(SU(N)\) index. Put \(I_{N,r}=[w^r]I_N(w)\) and \(I_N^{\ge R}=\sum_{r\ge R}I_{N,r}\).

The imported insertion-removal theorem is [source-insertion-entropy.md](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/source-insertion-entropy.md), as linked by the pinned attempt entry. Its joint rank extension is [joint-rank-source-reduction.md](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/joint-rank-source-reduction.md). Both were read at commit `3849a09` and are used with their recorded evidence status. The new estimates below do not use the earlier numerical modulus certificates.

The physical transverse grading is \(H=b+c+d\) for a monomial \(x^a u^b v^c p^d\). The source support lies in

\[
 a\ge0,\qquad b,c,b+d,c+d\ge0.
 \tag{3}
\]

A fixed intensive-charge window is contained in \(0\le a,H\le C_0n\) for some finite \(C_0\). These prefixes have polynomially many lattice points: \(b,c\le H\) and \(d=H-b-c\), so at most \(O(n^4)\) points occur.

## Full-source bound on a scalar arc

Fix \(0<t<1\), \(\tau>0\), and use the original physical Cauchy torus

\[
 |x|=r_N=e^{-\tau/n},\qquad |u|=|v|=|p|=t,
 \qquad |q|=r_Nt.
 \tag{4}
\]

All four phases remain independent. Define the finite constant

\[
 C(t)=6\sum_{m\ge1}\frac{t^m}{(1-t^m)^2}
 \le\frac{6t}{(1-t)^3}.
 \tag{5}
\]

For every point of (4),

\[
 |h_m|\le\frac{6t^m}{(1-t^m)^2},
 \qquad
 \sum_{m\ge1}\frac{|g_m|}{m}\le C(t)|1-x|.
 \tag{6}
\]

The second inequality follows from \(|1-x^m|\le m|1-x|\). It keeps the complete physical source, including every Adams mode and the balance relation.

At each unitary matrix, \(\bigl||\operatorname{Tr}U^m|^2-1\bigr|\le n\). Taking the modulus of the scalar exponential costs only the scalar reference at \(r_N\). Its integral is exactly \((r_N;r_N)_N^{-1}\). Consequently

\[
 |I_{N,r}(x,u,v,p)|
 \le\frac{|1-x|}{(r_N;r_N)_N}
 \frac{[nC(t)|1-x|]^r}{r!}.
 \tag{7}
\]

There is no positivity assertion about the physical source. Positivity is used solely for the real scalar reference after taking its modulus.

The scalar cost is subquadratic. In fact \(1-e^{-y}\ge ye^{-y}\) gives

\[
 (r_N;r_N)_N^{-1}
 \le\frac{(n/\tau)^N}{N!}
 \exp\!\left(\frac{\tau N(N+1)}{2n}\right),
 \qquad
 \log (r_N;r_N)_N^{-1}=O_\tau(N\log(N+1)).
 \tag{8}
\]

For \(R=\lceil\varepsilon n\rceil\), \(a<R+1\), the elementary factorial-tail bound is

\[
 \sum_{r\ge R}\frac{a^r}{r!}
 \le\frac{(ea/R)^R}{1-a/(R+1)}.
 \tag{9}
\]

Take \(x=r_Ne^{i\theta}\) and restrict \(|\theta|\le\delta\), where \(C(t)\delta<\varepsilon/2\). Since \(|1-x|\le\delta+\tau/n\), (7)–(9) prove

\[
 \limsup_{N\to\infty}\frac1n
 \log\sup_{\substack{|\theta|\le\delta\\
             \arg u,\arg v,\arg p\in\mathbb T}}
 |I_N^{\ge\lceil\varepsilon n\rceil}|
 \le\varepsilon\log\frac{eC(t)\delta}{\varepsilon}.
 \tag{10}
\]

The supremum includes all three remaining phases. The estimate is uniform along all integer ranks. The source tail is an ordinary absolutely convergent exponential tail on each strict torus, so its summation and the Cauchy integrals commute.

## Original coefficient transfer

For a charge \(a_\bullet=(a,b,c,d)\), let \(d^{\mathrm{arc}}_{N,\varepsilon,\delta}(a_\bullet)\) be its Cauchy integral for \(I_N^{\ge\lceil\varepsilon n\rceil}\), with the scalar angular integral restricted to \(|\theta|\le\delta\). Let \(d^{\mathrm{ext}}_{N,\varepsilon,\delta}\) be the complementary integral. These arrays can be complex and need not be integer. Their sum is the exact coefficient array of the retained source tail.

Put \(\beta=-\log t>0\). On the prefix \(0\le a,H\le C_0n\), the inverse monomial weight satisfies

\[
 r_N^{-a}t^{-H}\le e^{\tau C_0}e^{\beta C_0n}.
 \tag{11}
\]

There are only polynomially many prefix charges. Equation (10) therefore proves the complete coefficient estimate

\[
 \limsup_N\frac1n\log
 \|d^{\mathrm{arc}}_{N,\varepsilon,\delta}\|_{C_0n,C_0n}
 \le\beta C_0+
 \varepsilon\log\frac{eC(t)\delta}{\varepsilon}.
 \tag{12}
\]

Here the norm sums absolute values after each restricted Cauchy integral is evaluated. It is not an integral of the original gauge-integrand modulus.

For any prescribed \(L>0\), choose, for example,

\[
 0<\delta\le
 \min\left\{1,\frac{\varepsilon}{4C(t)},
 \frac{\varepsilon}{eC(t)}
 \exp\left[-\frac{\beta C_0+L}{\varepsilon}\right]\right\}.
 \tag{13}
\]

Then the right side of (12) is at most \(-L\). The arc has a nonzero width fixed independently of \(N\). The smallness of that width is explicit and is not hidden in the large-rank limit.

Let \(s_\pm^{\mathrm{ext},\varepsilon}(\alpha)\) be the two original local-window rates with \(c_N\) replaced by \(d^{\mathrm{ext}}_{N,\varepsilon,\delta(\varepsilon)}\), retaining the added one and the original order of rank and window limits. The pinned source theorem gives

\[
 \limsup_N\frac1n\log
 \left(1+\left\|\sum_{r<\lceil\varepsilon n\rceil}I_{N,r}
 \right\|_{C_0n,C_0n}\right)
 \le\psi_{C_0}(\varepsilon),
 \quad
 \psi_{C_0}(\varepsilon)=
 \varepsilon\log\frac{(15e^3/4)(C_0+1)^2}{\varepsilon^3}.
 \tag{14}
\]

Changing the cutoff by one has no effect on this limiting bound. Its only required property is \(\psi_{C_0}(\varepsilon)\to0\).

The exact decomposition is

\[
 c_N=[I_N^{<\lceil\varepsilon n\rceil}]
       +d^{\mathrm{arc}}_{N,\varepsilon,\delta}
       +d^{\mathrm{ext}}_{N,\varepsilon,\delta}.
 \tag{15}
\]

For any two arrays \(A,B\), the added-one logarithmic triangle inequality on a fixed window gives

\[
 \left|\log(1+\|A\|_1)-\log(1+\|B\|_1)\right|
 \le\log(1+\|A-B\|_1).
 \tag{16}
\]

Combining (12)–(16), uniformly on a fixed target neighborhood, proves

\[
 \boxed{
 |s_\pm^{\mathrm{ext},\varepsilon}(\alpha)-s_\pm(\alpha)|
 \le\psi_{C_0}(\varepsilon),
 \qquad
 \lim_{\varepsilon\downarrow0}
 s_\pm^{\mathrm{ext},\varepsilon}(\alpha)=s_\pm(\alpha).}
 \tag{17}
\]

This is an exact entropy-preserving reduction in the last \(\varepsilon\) limit. For each fixed fraction, the entire source tail is integrated outside a fixed scalar arc. The theorem does not assert exact equality at a fixed positive fraction or a fixed positive arc width independent of that fraction. It also does not discard any other root of unity.

## Hall–Littlewood contraction

There is an exact operator organization of the remaining extensive source. For this section alone let \(0<x<1\) be real. Give the symmetric-function ring the Hilbert inner product

\[
 \langle p_\nu,p_\mu\rangle_x
 =\delta_{\nu\mu}z_\nu
       \prod_{m\ge1}(1-x^m)^{-\nu_m},
 \qquad
 z_\nu=\prod_m m^{\nu_m}\nu_m!.
 \tag{18}
\]

Normalized Hall–Littlewood polynomials and normalized power sums give two orthonormal bases. The required finite-rank norm identity is the standard one stated in [Huang, arXiv:2610.18452v1, Section 2.2](https://arxiv.org/html/2610.18452v1#S2.SS2); the finite-rank trace formula is in Section 2.3 and in the pinned joint-reduction note. These algebraic identities are background inputs. The contraction and its consequences here follow from their real positive parameter range.

Define the diagonal operator \(C_N(x)\) in the orthonormal Hall–Littlewood basis by

\[
 C_N(x)e_\lambda=
 \begin{cases}
 \displaystyle\frac{(x;x)_N}{(x;x)_{N-\ell(\lambda)}}e_\lambda,
       &\ell(\lambda)\le N,\\
 0,&\ell(\lambda)>N.
 \end{cases}
 \tag{19}
\]

Its eigenvalues lie in \([0,1]\), increase with \(N\), and converge to one for every fixed partition. Therefore

\[
 0\le C_N(x)\le C_{N+1}(x)\le1.
 \tag{20}
\]

Let \(T_w p_\nu=w^{\ell(\nu)}h_\nu p_\nu\), where \(h_\nu=\prod_m h_m^{\nu_m}\), and \(G=\sum_mg_m/m\). Then the complete scalar-normalized \(SU(N)\) index is

\[
 \boxed{
 D_N(x)I_N(w)=e^{-wG}\operatorname{Tr}(C_N(x)T_w),
 \qquad D_N(x)=\prod_{j=2}^N(1-x^j).}
 \tag{21}
\]

All traces may first be read degree by degree, where they are finite. In the normalized power-sum basis, set

\[
 k_{N,\nu}(x)=\langle e_\nu,C_N(x)e_\nu\rangle_x.
 \tag{22}
\]

The exact assembled occupation expansion is consequently

\[
 D_N(x)I_N(w)=e^{-wG}
       \sum_\nu k_{N,\nu}(x)w^{\ell(\nu)}h_\nu,
 \qquad 0\le k_{N,\nu}\le1.
 \tag{23}
\]

Equivalently, finite-rank scalar orthogonality gives the explicit positive kernel

\[
 k_{N,\nu}(x)=
 \frac{(x;x)_N}{z_\nu}
 \prod_m(1-x^m)^{\nu_m}
 \int_{U(N)}e^{\sum_m x^m|\operatorname{Tr}U^m|^2/m}
                  |p_\nu(U)|^2dU.
 \tag{24}
\]

For \(N\ge|\nu|\), comparison of the eigenvalues in the degree-\(|\nu|\) block gives the useful quantitative bound

\[
 0\le1-k_{N,\nu}(x)
 \le\sum_{j=N-|\nu|+1}^{N}x^j
 \le\frac{x^{N-|\nu|+1}}{1-x}.
 \tag{25}
\]

The same contraction bound holds after any selection of Hall–Littlewood lengths, including a macroscopic rank range, by setting the unwanted eigenvalues in (19) to zero. Thus the real-scalar estimate is compatible with the retained Newton-rank decomposition. It requires no cancellation between selected rank layers.

Since \(T_w\) is diagonal and normal in the power-sum basis, (23) proves, whenever \(|wh_m|<1\) and \(\sum_m|wh_m|<\infty\),

\[
 |I_N(w)|\le D_N(x)^{-1}e^{|wG|}
                \prod_{m\ge1}(1-|wh_m|)^{-1}.
 \tag{26}
\]

At fixed real \(x<1\) the right side is bounded uniformly in \(N\). For a symmetric-function degree cutoff \(K\), no small-activity assumption is needed: if

\[
 \Gamma=\max\left\{0,\sup_{m\ge1}
                     \frac{\log|wh_m|}{m}\right\},
 \tag{27}
\]

then

\[
 \left|\operatorname{Tr}_{|\lambda|\le K}(C_NT_w)\right|
 \le e^{K\Gamma}\sum_{D\le K}p(D)
 =\exp\{K\Gamma+O(\sqrt{K+1})\}.
 \tag{28}
\]

The cutoff in (28) is symmetric-function degree, not an original four-charge window. The full physical functions \(h_m\), the singlet exponential, and scalar Fourier extraction must still be retained before drawing a microcanonical conclusion.

## Four-charge Gaussian corollary

The [four-charge localization theorem](four-charge-localization.md) supplies an equivalent target using

\[
 \|d_N\|_{\kappa,\alpha}^2
 =\sum_{a_\bullet\in\mathbb Z^4}|d_N(a_\bullet)|^2
       e^{-2\kappa|a_\bullet-n\alpha|_2^2/n},
 \qquad
 G_{N,\kappa}(d)=\frac1{2n}\log(1+\|d_N\|_{\kappa,\alpha}^2).
 \tag{29}
\]

The arc bound extends to this full, untruncated norm without assuming scalar support of the restricted Fourier integral. Its Cauchy weight is \(e^{\lambda_N\cdot a_\bullet}\), with

\[
 \lambda_N=(\tau/n,\beta,\beta,\beta).
\]

Completing the square in the full lattice sum and using its \(O_\kappa(n^2)\) Gaussian prefactor gives

\[
 \limsup_N\frac1n\log\|d^{\mathrm{arc}}_{N,\varepsilon,\delta}\|_{\kappa,\alpha}
 \le\varepsilon\log\frac{eC(t)\delta}{\varepsilon}
       +\beta(\alpha_2+\alpha_3+\alpha_4)
       +\frac{3\beta^2}{4\kappa}.
 \tag{30}
\]

Thus the arc norm also has an arbitrarily negative exponential rate by making the fixed arc small enough. In (13), replace \(\beta C_0\) by the positive part of the last two terms in (30).

The low-insertion error tends to zero in normalized added-one Gaussian pressure as \(\varepsilon\downarrow0\). Indeed, for every fixed strict transverse chemical potential \(\eta\), the pinned insertion theorem bounds its scalar-Gaussian norm with rate \(O_\eta(\varepsilon\log(e/\varepsilon))\). The completion-of-the-square inequality in the localization note adds only

\[
 \eta\cdot\alpha_\perp+\frac{|\eta|^2}{4\kappa}.
\]

Take the rank limit first, then \(\varepsilon\downarrow0\), and then let \(\eta\) decrease to zero inside the strict transverse cone. No uniform estimate at \(\eta=0\) is needed. Equations (15)–(16), now for Hilbert norms, prove

\[
 \boxed{
 \lim_{\varepsilon\downarrow0}\liminf_N
 G_{N,\kappa}(d^{\mathrm{ext}}_{\varepsilon})=g^-_\kappa(\alpha),
 \qquad
 \lim_{\varepsilon\downarrow0}\limsup_N
 G_{N,\kappa}(d^{\mathrm{ext}}_{\varepsilon})=g^+_\kappa(\alpha).}
 \tag{31}
\]

Here the arc may depend on \(\kappa,\alpha,\varepsilon\), while remaining fixed as \(N\to\infty\). Sending \(\kappa\to\infty\) afterwards recovers the exact original \(s_\pm\). This combines extensive source retention, removal of an actual scalar phase arc, and localization of all four physical charges in a single signed target. The norm of that target has not been evaluated at the proposed entropy.

## Negative real scalar

The Hilbert space in (18) remains positive for every real \(-1<x<0\): each \(1-x^m\) is strictly positive. Hall–Littlewood coefficients are real there, and the finite-rank orthogonality formula therefore gives the same positive operator (19). Write \(x=-r\), \(0<r<1\). Its nonzero eigenvalues are consecutive products

\[
 d_{N,\ell}(-r)=\prod_{j=N-\ell+1}^{N}(1-(-r)^j).
 \tag{32}
\]

For every even \(j\),

\[
 (1-r^j)(1+r^{j+1})
 =1-(1-r)r^j-r^{2j+1}\le1.
 \tag{33}
\]

Pair each even index with its following odd index inside the product. At most one initial odd factor and one final even factor remain. They are bounded by \(1+r\) and one, respectively. This proves the uniform operator estimate

\[
 \boxed{0\le C_N(-r)\le(1+r)\,\mathbf1<2\,\mathbf1}
 \qquad(0<r<1,\ N\ge1).
 \tag{34}
\]

No monotonicity in \(N\) is claimed on this negative interval. The exact trace and occupation identities (21)–(24) remain valid, with \(0\le k_{N,\nu}(-r)\le1+r\). Any selection of Hall–Littlewood rank layers obeys the same bound.

At \(r=r_N=e^{-\tau/n}\), every adjacent odd/even pair also has the sharper upper bound \(2(1-r_N^N)\le2\tau/N\), irrespective of its order. Thus

\[
 d_{N,\ell}(-r_N)
 \le 2\left(\frac{2\tau}{N}\right)^{\lfloor\ell/2\rfloor}
 \quad(\ell\ge1).
 \tag{35}
\]

This is a length-dependent estimate, not a quadratic-rank pressure gain by itself: for \(\ell=O(N)\) its logarithm has order at most \(N\log N\).

The denominator in (21) is also harmless at quadratic scale. Set \(M_N=\lfloor N/2\rfloor\). Dropping its odd factors, which exceed one, and applying \(1-e^{-y}\ge ye^{-y}\) to the even factors gives

\[
 D_N(-r_N)^{-1}
 \le \prod_{k=1}^{M_N}(1-r_N^{2k})^{-1}
 \le \frac{(n/(2\tau))^{M_N}}{M_N!}
       \exp\left(\frac{\tau M_N(M_N+1)}n\right).
 \tag{36}
\]

In particular its logarithm is \(O_\tau(N\log(N+1))\).

### Independent transverse domain

There is an explicit open transverse domain where the trace estimate applies uniformly up to this antipodal regulator. Fix any \(0<t<1\), set

\[
 T=\frac{1+t}{2},\qquad d=\frac{1-t}{1+t},
\]

and choose an integer \(M\ge1\) such that

\[
 \frac{6T^{M+1}}{(1-T^{M+1})^2}\le\frac12.
\]

Take

\[
 0<\eta\le
 \min\left\{\frac t2,\frac{T-t}{8},
                \frac{d(1-T)^4}{40M}\right\},
 \qquad
 |u-t|,\ |v-t|,\ |p-t|<\eta,
 \qquad q=xuv/p.
 \tag{37}
\]

The three variables \(u,v,p\) vary independently over complex disks. The condition \(p\ne0\) is automatic. Uniformly for every real \(-1<x<0\), all four transverse moduli are at most \(T\): indeed

\[
 |uv/p-t|\le\frac{3t\eta+\eta^2}{t-\eta}\le7\eta.
\]

At the center \(u=v=p=t\), the complete activity is

\[
 h_m^{(0)}(x)=\frac{(1-x^m)t^m}{1-x^m t^m},
 \qquad
 0\le h_m^{(0)}(x)\le\frac{2t}{1+t}=1-d.
 \tag{38}
\]

This follows separately for odd and even \(m\); the odd case is maximized by \(x=-1\), and the even case is at most \(t^m\).

For completeness the neighborhood estimate can be made without an unspecified continuity constant. Use

\[
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]

The two numerator-factor perturbations cost at most \(4mT^{m-1}\eta\), while the denominator perturbation costs at most \(16mT^{m-1}\eta\). Both denominator moduli are at least \((1-T)^2\). For \(m\le M\),

\[
 |h_m-h_m^{(0)}|
 \le\frac{20m\eta}{(1-T)^4}\le\frac d2.
\]

For \(m>M\), the complete source bound in (6), with \(T\) in place of \(t\), instead gives the summable tail. Consequently throughout (37),

\[
 |h_m|\le a_m:=
 \begin{cases}
 1-d/2,&m\le M,\\
 6T^m/(1-T^m)^2,&m>M,
 \end{cases}
 \qquad
 a_*:=\sup_m a_m\le1-d/2<1,\qquad\sum_m a_m<\infty.
 \tag{39}
\]

Choose any fixed \(w_0>1\) with \(w_0a_*<1\), for example \(w_0=1+d/4\). Since \(|g_m|\le2a_m\), equations (21), (34), and the diagonal trace bound imply, uniformly for \(|w|\le w_0\),

\[
 |D_N(x) I_N(w)|
 \le 2\exp\left(2w_0\sum_m\frac{a_m}{m}\right)
         \prod_m(1-w_0a_m)^{-1}
 =:B_{t,\eta,w_0}<\infty.
 \tag{40}
\]

The same estimate holds after any selection of complete Newton-rank layers, because its operator is obtained from \(C_N\) by setting unwanted eigenvalues to zero. The singlet exponential is retained in this estimate.

Combining (36) and (40) proves the actual signed-integral statement

\[
 \boxed{
 \sup_{(u,v,p)\ \mathrm{in}\ (37)}
 \frac1{N^2}\log\left(1+
 |I_N(-e^{-\tau/N^2},u,v,p)|\right)\longrightarrow0.}
 \tag{41}
\]

Equation (41) is explicitly an added-one pressure. For the raw logarithm on the complex transverse neighborhood the conclusion is only \(\limsup_N N^{-2}\log|I_N|\le0\); zeros are not excluded. At the positive-activity center \(u=v=p=t\), all \(h_m\ge0\), and the empty occupation in (23) gives \(D_N I_N\ge e^{-G}>0\), with \(G\) uniformly bounded. Together with (36) and (40), this does prove the raw limit zero at that center. No such lower bound is asserted at neighboring complex points.

Cauchy's formula in the auxiliary marker \(w\), followed by geometric summation, gives the stronger extensive-order conclusion

\[
 \sup_{(u,v,p)\ \mathrm{in}\ (37)}
 |I_N^{\ge\lceil\varepsilon n\rceil}
       (-e^{-\tau/n},u,v,p)|
 \le
 \frac{B_{t,\eta,w_0}}{D_N(-r_N)(1-w_0^{-1})}
       w_0^{-\lceil\varepsilon n\rceil}.
 \tag{42}
\]

Its limiting upper logarithmic rate is at most \(-\varepsilon\log w_0<0\). This bound also holds with an arbitrary macroscopic Newton-rank selection retained. Thus neither macroscopic rank selection nor extensive source retention creates positive signed pressure on this whole transverse domain at the exact antipodal regulator.

The center of (37) does lie on a known Schur specialization: setting \(u=p\) cancels one physical letter factor and yields

\[
 f_m=\frac{x^m+v^m-2(xv)^m}{1-(xv)^m},
 \qquad q=xv.
\]

This is the flavored Schur letter, up to permutation of the electric variables; see [Huang, Section 3.1](https://arxiv.org/html/2610.18452v1#S3.SS1). The estimate (40) holds on the open set (37), including independent perturbations with \(u\ne p\), so it uses more than that exact specialization. It remains a statement at a negative real scalar. It gives no uniform bound on a scalar phase neighborhood, and a slice of zero angular measure cannot be discarded from a four-phase Cauchy integral on the strength of (41) alone.

## Remaining obstruction

Equations (17), (23), and (34) keep the signed source sum and the full \(SU(N)\) normalization. The first reduces the unit scalar phase to a controlled discarded contribution in a precise limiting procedure. The latter two supply bounded rank kernels on both real scalar intervals. At the antipodal regulator, (41)–(42) control the complete signed integral on an explicit independent transverse domain.

There is still no resulting upper or lower rate for the original coefficient window. The positive Hilbert structure in (18) is unavailable at general complex \(x\); replacing it silently by the same contraction would be incorrect. Even on the real slice, complex \(h_m\) and the singlet factor can cancel, so a single occupation or macroscopic rank contribution is not a lower bound for the full trace. The most useful next target is signed control of this full occupation sum on scalar phase arcs of positive width, with the original coefficient extraction and all competing contributions retained.

No numerical optimization, finite-rank sampling, or independent review was performed for this note. The original universal dressed-entropy proposition is neither proved nor refuted.
