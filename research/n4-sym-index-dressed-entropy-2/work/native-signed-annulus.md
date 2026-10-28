# Native signed annulus

Date: 2026-10-28. Twelfth analytic batch, baseline `0d46575`. **The first radial Gaussian is now completed with its signs on the actual bounded annulus. This deletes a whole macroscopic gauge sector, evaluates a nonzero radial amplitude on the remaining gauge band, and gives an exact bridge to one original-gauge current with no auxiliary first field.** The final gauge current's signed pressure remains unestimated. A separate completed contact packet is recorded below within its stated rank scope. These new derivations await independent review.

The unit entry was reread in full, together with the eleventh continuation. This route uses the exact [first-field current](first-field-annulus.md), [complete radial contour](first-field-radial-current.md), and [native source bound](first-field-native-bath.md). The Markdown style skill remains in use. No unchanged result was independently reviewed, no parameter scan was performed, and no report or commit was changed.

## Physical current

This record concerns the physical marker \(\lambda=1\), for both prescribed values \(t\in\{1/4,2/9\}\):
\[
x=ir,\quad r=e^{-\delta_N},\quad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,
\qquad \delta_N=\frac1{\log(N+e)}.
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\quad
g_m=(1-x^m)h_m,\quad f_m=x^m+g_m,
\qquad g=g_1.
\tag{1}
\]
The entire scalar sequence and every regular source mode stay in these definitions.

Put
\[
K_N=\frac{(x;x)_N}{Z_1},\qquad
Z_1=\prod_m(1-h_m)^{-1},\qquad
P_m=\operatorname{Tr}U^m,\quad T=|P_1|,
\]
\[
\mathcal B_N(U)=
\exp\left[xT^2+\sum_{m\ge2}\frac{f_m}{m}|P_m|^2\right].
\tag{2}
\]
For a bounded common-phase-invariant original-gauge mask \(\sigma_N(U)\), independent of the radial variable, the exact native contribution is
\[
\mathcal H_N^\sigma[L,R]
=K_N\int_{U(N)}\sigma_N(U)\mathcal B_N(U)
\int_L^R2s e^{-s^2}I_0(2\sqrt g\,sT)\,ds\,dU.
\tag{3}
\]
Every Gaussian mode \(m\ge2\) has been integrated with its original sign before (3). The first Gaussian precision is one. The scalar gauge contour stays unitary.

The normalized observable and its unmarked singlet are
\[
H_N=\frac{e^GD_N I_N}{Z_1},\qquad
G=\sum_m\frac{g_m}{m},\qquad
D_N=\prod_{j=2}^N(1-x^j).
\tag{4}
\]
Set
\[
L_N=N\sqrt{\delta_N},\qquad R_N=\frac{25}{16}N,
\qquad J=\left\lfloor\frac{N\delta_N}{40}\right\rfloor.
\tag{5}
\]
The actual higher-return annulus differs from \(\mathcal H_N^1[L_N,R_N]\) by only the finitely many canonically projected orders \(0\le n\le J\). Their total logarithmic cost is \(o(N^2)\). This exact finite subtraction is retained when transferring pressure; no gauge mask is inserted into an uncontrolled Fredholm series.

## Signed deletion of a gauge sector

The [radial-cancellation companion](native-radial-cancellation.md) proves the exact identity
\[
\int_0^\infty2s e^{-s^2}I_0(2\sqrt g\,sT)\,ds=e^{gT^2}
\tag{6}
\]
before its gauge integration. If \(b=\sqrt g\) is chosen with \(a=\operatorname{Re}b>0\), the signed source coefficient is \(\operatorname{Re}g\), whereas the radial modulus permits \(a^2\). On the prescribed physical family,
\[
a^2-\operatorname{Re}g=(\operatorname{Im}b)^2>\frac16.
\tag{7}
\]
This strict cancellation, rather than an improved radial norm, is the new mechanism.

Keep the entire higher bath through the positive character bound
\[
\int_{U(N)}
\exp\left[vT^2+\sum_{m\ge3}
\frac{[\operatorname{Re}f_m]_+}{m}|P_m|^2\right]dU
\le\frac{e^{\pi^2/(3\delta_N)}}{1-v},
\qquad0\le v<1.
\tag{8}
\]
The exact physical second mode satisfies \(\operatorname{Re}f_2\le-7/6\). Moreover
\[
\frac{|P_2|}{N}\ge(2(T/N)^2-1)_+.
\tag{9}
\]
After (6), equations (8)–(9) control the full signed radial current by the energy
\[
D_t(w)=(\operatorname{Re}g-1)w^2
-\frac7{12}(2w^2-1)_+^2,
\qquad w=T/N.
\tag{10}
\]
Using \(\operatorname{Re}g<51/40\) for \(t=1/4\), and the sharper \(\operatorname{Re}g<21/20\) for \(t=2/9\), the companion establishes
\[
D_{1/4}(w)\le-\frac{89}{60000}
\quad(w\ge9/10),
\qquad
D_{2/9}(w)\le-\frac{103}{7500}
\quad(w\ge4/5).
\tag{11}
\]
The inner field interval \(0\le s\le L_N\) and the complete exterior \(s>R_N\) are separately exponentially small on these same gauge sectors. Subtracting them from the signed full-radial current gives the actual bounded-annulus theorem:
\[
\boxed{
\sup_{\substack{|\sigma_N|\le1\\
\operatorname{supp}\sigma_N\subset\{T\ge9N/10\}}}
|\mathcal H_N^\sigma[L_N,R_N]|
\le e^{-N^2/1000}\qquad(t=1/4),
}
\]
\[
\boxed{
\sup_{\substack{|\sigma_N|\le1\\
\operatorname{supp}\sigma_N\subset\{T\ge4N/5\}}}
|\mathcal H_N^\sigma[L_N,R_N]|
\le e^{-N^2/100}\qquad(t=2/9).
}
\tag{12}
\]
The first-field interval in (12) still contains the full original range (5). All other fields remain unrestricted. These statements are false consequences of the radial modulus estimate alone: replacing \(\operatorname{Re}g\) by \(a^2\) in (10) leaves positive comparison energy on part of the deleted sector.

The mask in (12) is independent of \(s\). An extra radial mask would remove the completed cancellation and is not covered. In particular, (12) is not being asserted separately inside the earlier positive-energy radial lens; its previously completed zero-rate complement is first reassembled through the exact native identity.

## Nonzero radial amplitude on the whole remaining band

Define
\[
\beta_N=\delta_N^{1/4},\qquad
c_t=\begin{cases}9/10,&t=1/4,\\4/5,&t=2/9,\end{cases}
\qquad
\mathcal M_N=\{U:\beta_NN\le T<c_tN\}.
\tag{13}
\]
The complete bounded radial integral on this entire band has a nonzero signed asymptotic. Write
\[
F_N(T)=\int_{L_N}^{R_N}2s e^{-s^2}I_0(2bsT)\,ds.
\]
Then
\[
\boxed{
F_N(T)=e^{gT^2}
\left[1+O\!\left(e^{-N^2\sqrt{\delta_N}/4}\right)\right]
\qquad(\beta_NN\le T<c_tN).
}
\tag{14}
\]
The constants are uniform for the two physical values of \(t\), and the original regulated \(g\) remains in the exponential.

Here is a direct proof, with no conditional gauge saddle. For \(t=1/4\), the root-limit formula
\[
\operatorname{Re}g(1)=\frac{186-16\sqrt2}{321-136\sqrt2}
\]
is greater than \(63/50\). This follows after cross-multiplication from \(7768\sqrt2>10923\), using \(\sqrt2>141/100\). The inherited \(|\partial_rg|<3\) then gives \(\operatorname{Re}g>5/4\) for \(r\ge999/1000\). For \(t=2/9\), the companion already proves \(\operatorname{Re}g>1\). Also \(a<49/40\) in both cases.

The inner radial integral, divided by \(|e^{gT^2}|\), is at most
\[
N^2\delta_N
\exp\left[-T^2+2aN\sqrt{\delta_N}T\right]
\le\exp[-N^2\sqrt{\delta_N}/3]
\tag{15}
\]
eventually, uniformly for \(T\ge\beta_NN\). Here the first inequality only uses \(\operatorname{Re}g>1\), and \(\sqrt{\delta_N}/\beta_N\to0\).

The completed radial endpoint bound gives
\[
\left|\int_{R_N}^\infty2s e^{-s^2}I_0(2bsT)\,ds\right|
\le C_t e^{-R_N^2+2aR_NT},
\tag{16}
\]
because \(R_N-aT\) is uniformly bounded below by a positive multiple of \(N\). For \(t=1/4\) and \(T/N\le9/10\), the signed-saddle exponent exceeds this endpoint exponent by at least
\[
\frac54\left(\frac9{10}\right)^2
-2\frac{49}{40}\frac{25}{16}\frac9{10}
+\left(\frac{25}{16}\right)^2
=\frac{11}{1280}.
\tag{17}
\]
The corresponding quadratic is decreasing on the whole stated interval, so the upper endpoint gives its minimum. For \(t=2/9\), the same argument at \(T/N=4/5\), using \(\operatorname{Re}g>1\), gives \(121/6400\). Subtract (15) and (16) from (6) to obtain (14).

The radial total variation also has a complete asymptotic:
\[
\boxed{
\int_{L_N}^{R_N}2s e^{-s^2}|I_0(2bsT)|\,ds
=\sqrt{\frac a{|b|}}\,e^{a^2T^2}
\left[1+O(T^{-2})
+O\!\left(e^{-cN^2\sqrt{\delta_N}}\right)\right].
}
\tag{18}
\]
To see this, the angular integral for \(I_0\) has its unique dominant real maximum at angle zero. Since \(b\) stays in a fixed compact part of \(\operatorname{Re}b>0\), its Gaussian expansion is uniform:
\[
I_0(2bsT)=\frac{e^{2bsT}}{\sqrt{4\pi bsT}}
\{1+O((sT)^{-1})\}
\]
near \(s=aT\). Away from that radial saddle, \(|I_0(2bsT)|\le I_0(2asT)\) gives Gaussian tail control. The saddle stays a positive multiple of \(T\) away from both radial endpoints on (13). Completing the remaining real Gaussian at \(s=aT\) yields the prefactor in (18).

Equations (14) and (18) evaluate cancellation in a complete radial integral:
\[
\frac{|F_N(T)|}
{\int_{L_N}^{R_N}2s e^{-s^2}|I_0(2bsT)|ds}
=\sqrt{\frac{|b|}{a}}\,
e^{-(\operatorname{Im}b)^2T^2}\{1+o(1)\}.
\tag{19}
\]
The gap is greater than \(T^2/6\). On any fixed trace band \(u_-\le T/N\le u_+\) inside (13), it is a strictly positive quadratic gap. In particular, \(3/4\le T/N\le4/5\) gives the companion's uniform gap greater than \(3/32\).

The full bath in (2) multiplies (14)–(19) unchanged. They are conditional radial amplitudes, with a proved nonzero leading term, not a relative asymptotic for the signed gauge integral. A pointwise relative error cannot be divided by an unestimated gauge amplitude.

## Complete first-field removal with an absolute error

The remaining radial integration can nevertheless be removed from the pressure carrier using absolute estimates on its two complete complements. This supplies a genuine bridge to an original-gauge mask.

First, the native annulus with \(T\le\beta_NN\) has zero added-one quadratic pressure. Complete only its radial modulus, using
\[
\int_0^\infty2s e^{-s^2}I_0(2asT)ds=e^{a^2T^2}.
\]
Then (8), with \(v=1-N^{-2}\), gives
\[
\boxed{
|\mathcal H_N^{\{T\le\beta_NN\}}[L_N,R_N]|
\le C_tN^2
\exp\left[\frac12N^2\sqrt{\delta_N}
+\frac{1+\pi^2/3}{\delta_N}\right].
}
\tag{20}
\]
The same bound holds with any further bounded original-gauge multiplier in this set.

Next, take a bounded multiplier supported on \(\mathcal M_N\). The inner field interval obeys, after inserting the character comparison factor, the energy bound
\[
-\ell^2+2a\ell w-w^2
-\frac7{12}(2w^2-1)_+^2
\le-\frac12\sqrt{\delta_N},
\quad 0\le\ell\le\sqrt{\delta_N},\quad w\ge\beta_N,
\tag{21}
\]
eventually. Its complete radial area and character factors cost only \(e^{O(\delta_N^{-1}+\log N)}\). Therefore
\[
|\mathcal H_N^\sigma[0,L_N]|
\le e^{-N^2\sqrt{\delta_N}/3}.
\tag{22}
\]
The outer native theorem survives the same bounded gauge mask and gives
\[
|\mathcal H_N^\sigma[R_N,\infty]|\le e^{-N^2/60}.
\tag{23}
\]
Unlike the potentially misleading integration of a relative error in (14), (22)–(23) are absolute completed gauge estimates.

Let
\[
\mathcal G_N^{\mathcal M}
=K_N\int_{\mathcal M_N}
\exp\left[\sum_{m\ge1}\frac{f_m}{m}|P_m|^2\right]dU.
\tag{24}
\]
The exact radial partition, (6), and (22)–(23) prove
\[
\boxed{
\mathcal H_N^{\mathcal M}[L_N,R_N]
=\mathcal G_N^{\mathcal M}
+O\!\left(e^{-N^2\sqrt{\delta_N}/3}+e^{-N^2/60}\right).
}
\tag{25}
\]
The same identity holds after multiplying by any further bounded common-phase-invariant original-gauge mask.

Combine (12), (20), (25), and the exact finite canonical subtraction from (5). The actual higher-return annulus, the earlier native positive-energy carrier after reassembling its zero-rate complement, and the full physical slice all have the same lower and upper added-one quadratic pressures as (24). More precisely,
\[
\boxed{
H_N=\mathcal G_N^{\mathcal M}+\mathcal E_N,
\qquad
\log(1+|\mathcal E_N|)=o(N^2).
}
\tag{26}
\]
The analogous statement for the exact higher-return annulus includes only the known finite orders \(0\le n\le J\), whose bound is \(\exp[O(N^2\delta_N+N\delta_N\log(1/\delta_N))]\).

Thus the auxiliary first field is entirely integrated in the remaining carrier. Its remaining first gauge trace is bounded by
\[
\boxed{
\delta_N^{1/4}N<|P_1|<\frac9{10}N\quad(t=1/4),
\qquad
\delta_N^{1/4}N<|P_1|<\frac45N\quad(t=2/9).
}
\tag{27}
\]
This is a completed signed reduction of the actual first-field annulus, not a statement that every previously defined radial or angular submask satisfies (6).

## Legal intersection with the marker wedge

The [signed-boundary theorem](signed-boundary-current.md), equations (18)–(23), is uniform under every bounded marker-independent original-gauge mask. This is now the relevant interface: the carrier (24) is an original-gauge integral, rather than an auxiliary-field or return-angle current.

Retain that theorem's full odd-source action and wedge:
\[
Q_N(U)=\sum_{m\text{ odd}}\frac{g_m}{m}|P_m|^2,
\]
\[
\mathcal W_t=
\left\{X+iY:\ X>0,\quad
\frac{L-1}{\beta_t}X<Y<\frac{1-\alpha_t}{d}X\right\},
\quad L=\frac{11}{10},\quad d=\frac1{20}.
\tag{28}
\]
Here \(\alpha_t=(1-dB_t)/A_t\), \(\beta_t=(LA_t-1)/B_t\), and \(A_t+iB_t=g_1\) at the boundary root, exactly as in the signed-boundary record. Every odd mode remains in \(Q_N\).

Because the complement of this wedge has a zero-pressure bound uniform before any further gauge mask is discarded, (24) may now be split exactly. Define
\[
\boxed{
\mathcal G_N^{\rm retained}
=K_N\int_{\substack{\beta_NN<T<c_tN\\Q_N(U)\in\mathcal W_t}}
\exp\left[\sum_{m\ge1}\frac{f_m}{m}|P_m|^2\right]dU.
}
\tag{29}
\]
Equations (26) and the mask-uniform signed-boundary estimate give
\[
\boxed{
H_N=\mathcal G_N^{\rm retained}+\widetilde{\mathcal E}_N,
\qquad
\log(1+|\widetilde{\mathcal E}_N|)=o(N^2).
}
\tag{30}
\]
Its fixed two-segment Cauchy current has the same pressures by that theorem's exact physical-residue bridge. The \(SU(N)\) normalization in (4) has subquadratic logarithmic cost in both directions, so (30) also preserves the original physical slice's pressures.

This intersection uses the completed first-field identity (25). It does not identify a Gaussian-field mask with a gauge mask, or splice a Fredholm return-angle selection into an original gauge integral. The signed rate of (29) is unknown.

## Non-clock gauge direction

A distinct attempted next step is the original gauge graph
\[
z(\theta;\varepsilon)=e^{i\theta+\varepsilon\sin\theta},
\qquad0\le\varepsilon\le\varepsilon_0,
\tag{31}
\]
with fixed small \(\varepsilon_0\). It is applied only to the complete native conditional cycle before any hard gauge mask. It has an actual first-order descent on the earlier retained test density
\[
d\rho_b=(1+2b\cos\theta)\,d\theta/(2\pi),
\qquad0<b<1/2.
\]
At first-field size \(s=N\rho\), the full conditional leading action has derivative
\[
\left.\frac{d}{d\varepsilon}\operatorname{Re}S\right|_0
=-rb-\operatorname{Im}\sqrt g\,\rho<0.
\tag{32}
\]
All higher source moments vanish on this particular density at first order; they have not been dropped from the model. For a general density, the complete scalar derivative is
\[
i\sum_{m\ge1}x^m(A_{m-1}-A_m),
\qquad A_m=\operatorname{Re}(p_m\overline{p_{m+1}}),
\quad A_0=\operatorname{Re}p_1,
\tag{33}
\]
with the analogous complete regular contribution and the first linear slot. These terms have no established global sign on (29).

Unlike the old quarter-periodic graph, (31) crosses genuine scalar contacts. For a forward pair with parent angle \(\theta\), the first crossing time is
\[
\varepsilon_*=
\frac{\delta_N}{\sin\theta-\cos\theta},
\qquad \sin\theta-\cos\theta>0.
\tag{34}
\]
The constructive route is deriving its complete original-current incidence, including the crossing domains and every endpoint. No scalar contact is omitted from the intended identity, and no global signed debit is inferred from (32) alone. This is kept separate from the completed radial results above.

## Completed higher-return boundary cancellation

The radial companion also completes one boundary cancellation for the actual ordered higher-return functional, without any native gauge mask. Let \(q_N(y)\) be the entire radial density of the full fixed-rank current in (3), and let \(p_{N,J}(y)\) be the sum of the canonically extracted radial densities for the finitely many orders \(0\le n\le J\). Their entire difference \(r_{N,J}(y)=q_N(y)-p_{N,J}(y)\) integrates on the positive axis to the exact original higher return.

Set \(A_N=9N^2/4\), and retain the complete short boundary arc
\[
\mathscr A_N^{>}
=\int_0^{1/10}iA_Ne^{i\varphi}
r_{N,J}(A_Ne^{i\varphi})\,d\varphi.
\tag{34a}
\]
The finite rotation of the entire radial density crosses no pole. Its full rotated exterior, including the original factor \(e^{-y}\), has negative quadratic rate by the complete native bath estimate. Every finite low-return term on both the arc and rotated ray is separately at most \(e^{-N^2/10}\). Consequently
\[
\boxed{
\left|
\mathscr R_{N,J}^{\{3N/2<|Z_1|\le25N/16\}}(1)
-\mathscr A_N^{>}
\right|\le2e^{-N^2/125}.
}
\tag{34b}
\]
Both physical values of \(t\) and every sufficiently large rank are included. This is an exponentially accurate signed cancellation between the actual higher-return shell and one explicit endpoint current. Its leading effect is not the zero return. The individual shell and arc rates remain unknown, and this identity is not intersected with the gauge carrier (29).

## Evaluated complete quartet packet

A different exact decomposition also gives a signed amplitude inside the original first-field annulus. The [conditional-contact companion](native-conditional-saddle.md) completes the assigned maximal quartet packet of the existing two-stage scalar incidence. This statement uses \(N=4K\); no extension to the other rank classes is inferred.

Put
\[
X=x^4=r^4,\qquad
S_4(z)=1+z+z^2+z^3,\qquad
\widehat h_m=h_mS_4(x^{-m}),\qquad
A_K=\frac{(2K)!(K!)^2}{(4K)!}.
\tag{35}
\]
The exact scalar matching factor and the single original singlet give the nonzero prefactor
\[
\mathcal P_K=
A_K(1-x)e^{-G}
\frac{r^{-6K^2}}{(X;X)_\infty}
\prod_{m\ge2}(1-\widehat h_m)^{-1}.
\tag{36}
\]
The rank phase cancels because \((-1)^Kx^{-6K^2}=r^{-6K^2}\). There is no new \(SU(K)\) subtraction. This prefactor belongs to the original-index contact current, rather than the normalization \(H_N\) in (4).

With the explicit fixed \(a_0=2^{-20}\), the companion proves the complete conditional amplitude
\[
\boxed{
\mathfrak Q_{4K}(s)
=\mathcal P_K e^{\widehat h_1s^2}
\{1+O(e^{-cN\delta_N})\},
\qquad0\le s\le a_0N.
}
\tag{37}
\]
Every higher Gaussian field is unrestricted. The proof retains the canonical coefficient and all positive-base thermal levels, including the Hardy negative-level remainder. Its new estimate uses \(X>0\): for a small analytic source of size \(O(K)\), conjugation by the \(\ell\)-th thermal flow costs \(O(\ell\delta_NK)\), which is absorbed by its wall damping. The whole higher-field exterior is then completed through the original positive-scalar gauge integral with the source cost \(45\delta_Ns^2\) retained. The complex first-field precision is never replaced without its factor.

The amplitude (37) is eventually nonzero, and its next exponential scale is evaluated:
\[
\boxed{
\lim_{\substack{N\to\infty\\4\mid N}}
\frac{\log|\mathfrak Q_N(aN)|}{N^2\delta_N}
=\frac38-2a^2\operatorname{Re}g_1^{(0)},
\qquad0\le a\le a_0.
}
\tag{38}
\]
Here \(\widehat h_1/\delta_N\to-2g_1^{(0)}\); the remaining products and matching coefficient cost only \(O(\delta_N^{-1}+N)\). Its ordinary quadratic rate is zero.

For any fixed \(0<a_-<a_+\le a_0\), the actual assigned radial contact packet, with the original Gaussian measure, has the complete signed asymptotic
\[
\boxed{
\begin{split}
\int_{a_-N}^{a_+N}2s e^{-s^2}\mathfrak Q_{4K}(s)ds
={}&\frac{\mathcal P_K}{1-\widehat h_1}
\left[e^{-(1-\widehat h_1)a_-^2N^2}
-e^{-(1-\widehat h_1)a_+^2N^2}\right]\\
&\times\{1+O(e^{-cN\delta_N})\}.
\end{split}
}
\tag{39}
\]
Since \(\sqrt{\delta_N}<a_-\) eventually, this is a nonempty fixed macroscopic part of the actual original first-field annulus. Its full signed rate is
\[
\boxed{
\lim_{\substack{N\to\infty\\4\mid N}}
\frac1{N^2}\log\left|
\int_{a_-N}^{a_+N}2s e^{-s^2}\mathfrak Q_N(s)ds
\right|=-a_-^2.
}
\tag{40}
\]
This evaluates the amplitude, including the radial endpoint cancellation, rather than supplying only a negative upper cap.

The exact contact complement contains every other partial matching, scalar contact, and deformed bulk. Its signed rate remains unknown. The packet is not identified with the non-clock graph (31), nor intersected with the hard original-gauge mask in (29). These are distinct exact decompositions, with their own complete complements.

## Remaining task

The results (12), (14)–(19), and (25) are completed signed statements: a whole native gauge sector is negligible, the remaining first radial amplitude is nonzero with an explicit cancellation gap, and its two complete complements give an absolute bridge to the original gauge current. The remaining current is (29), with all original physical modes, scalar poles, and singlet normalization present.

The full signed gauge pressure or amplitude of (29) is not evaluated. The genuine quartet amplitude (37)–(40) completes one assigned contact packet only. A formal unfused full-support conditional saddle would have action \(h_1s^2\), but the nonresonant thermal flow and the soft fourth modes prevent promoting that expression to a relative theorem here. The ordinary one-mode Gross–Witten–Wadia model is not substituted. No original four-charge coefficient-window rate or conclusion about the universal entropy equality follows.
