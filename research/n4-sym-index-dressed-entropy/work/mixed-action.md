# Mixed physical action

Date: 2026-10-17. This note restores every mass-dependent scalar when heavy near, heavy far, and light wall outliers occur together. The exact light extraction cancels all rank-enhanced mass terms in both the fixed-FI and trace-projected magnetic contact. The remaining scalar mass cost is \(O(h^2\gamma^2/\beta^2+h^2\gamma/\beta)\), where \(h\) is the total external count and \(\gamma\) is the physical wall width. The magnetic contour retains the separate leading allowance \(O(Nh\gamma^2/\beta^2)\). Combining these with the conditional external polynomial gives the requested positive gap.

The scalar identities below are algebraic. The magnetic estimate concerns the specified continuation for nonnegative magnetic rank. The final corollary combines the completed actual compact theorem in [wall-mixed-boundary.md](wall-mixed-boundary.md) with this action, including overfilled cores and asymmetric endpoints. It proves suppression of every conditional cell satisfying those analytic hypotheses. A global choice of such cells still has to resolve configurations near a heavy/light endpoint.

## Physical cell

Set
\[
\tau=b(-1/\sqrt3+i),\qquad b=\frac{\beta}{2\pi},
\qquad \Delta=\frac{1+2\tau}{3},\qquad
c_*=\frac{3\sqrt3\pi}{8}.
\tag{1}
\]
Let \(h\ge1\) external coordinates be \(t_e\), and let the remaining \(n=N-h\) coordinates be
\[
u_j=c+\xi_j,\qquad \sum_{j=1}^n\xi_j=0.
\tag{2}
\]
Define
\[
D_e=t_e-c,\qquad d_e=|D_e|,\qquad
\sigma_e=\operatorname{sgn}D_e,\qquad
U=\sum_eD_e,\qquad r_e=d_e-\frac13.
\tag{3}
\]
The action depends only on differences, so a common translation and the choice of a trace lift do not change any formula below. Assume
\[
h\le\kappa N,\qquad \kappa\le\frac1{10},
\qquad d_0\le d_e\le\frac59.
\tag{4}
\]
The lower bound is the separation from the conditional core mean, supplied by the global geometric decomposition. It is not inferred merely from being outside an interval.

Partition the external labels into a light set \(W\), a heavy far set \(F\), and a heavy near set. Write
\[
w=|W|,\qquad v=|F|,\qquad
|r_e|\le\gamma\quad(e\in W),\qquad
r_e>0\quad(e\in F).
\tag{5}
\]
Every positive \(r_e\) outside \(W\) belongs to \(F\). The heavy factors are used only in a core strip that does not cross their branch wall. The core may have different left and right widths; the scalar calculation uses only \(\sum_j\xi_j=0\).

After heavy far branch corrections and light extraction, the electric level, complete Bethe degree, and magnetic rank are
\[
M=N-3v,\qquad f=3w,\qquad
K=M-\frac f2,\qquad
H=M-n=h-3v.
\tag{6}
\]
In particular \(K\ge(1-3\kappa)N\), and \(K>|\chi|/2\) for the chirality difference \(\chi\) defined below. The count \(w\) and the magnetic rank \(H\) are independent; substituting one for the other changes the contact polynomial. When \(H<0\), the polynomial identities still hold formally, but no negative-rank magnetic integral is used. Such a cell requires the overfilled-core argument and its completion boundary.

## Conditional external polynomial

The exact trace identity is
\[
\sum_{i<j}(u_i-u_j)^2
=N\sum_{j=1}^n\xi_j^2
+N\sum_{e=1}^h d_e^2-U^2.
\tag{7}
\]
Each heavy far outlier changes the central Gaussian level by \(-3\); its scalar correction is the one in [chamber-action.md, equation (4)](chamber-action.md). Before extracting the light factors, the scalar polynomial relative to the common all-clumped scalar is therefore
\[
E_{\rm mix,pol}
=\frac{\pi i}{\tau^2}\mathcal A_{\rm mix}
-\frac{2\pi in}{\tau}\sum_{e\in F}r_e
+\frac{\pi inv}{6},
\qquad
\mathcal A_{\rm mix}
=N\sum_ed_e^2-U^2-3n\sum_{e\in F}r_e^2.
\tag{8}
\]
All terms linear in a core coordinate cancel in the trace. The remaining core Gaussian, before light extraction, has level \(M\).

For comparison define the all-heavy polynomial, whether or not that branch approximation is used in the light cell,
\[
\mathcal A_{\rm heavy}
=N\sum_ed_e^2-U^2
-3n\sum_e(r_e)_+^2.
\tag{9}
\]
The exact difference is
\[
\mathcal A_{\rm mix}-\mathcal A_{\rm heavy}
=3n\sum_{e\in W}(r_e)_+^2\ge0.
\tag{10}
\]
The elementary inequality
\[
d^2-3(d-1/3)_+^2\ge\frac12d^2
\qquad (0\le d\le5/9)
\tag{11}
\]
and \(U^2\le h\sum_ed_e^2\) imply
\[
\boxed{
\mathcal A_{\rm mix}\ge\mathcal A_{\rm heavy}
\ge\left(\frac12-\frac hN\right)N\sum_ed_e^2
\ge\frac25Nh d_0^2.
}
\tag{12}
\]
Thus treating a label as light does not weaken the starting external quadratic polynomial.

## General contact and light extraction

Let \(w_\pm\) be the number of light labels with orientation \(\pm1\), and put
\[
p=3w_+,\qquad q=3w_-,\qquad
f=p+q=3w,\qquad \chi=p-q.
\tag{13}
\]
Each light family supplies three identical masses
\[
m_e=\frac{2i}{3}-\frac{ir_e}{\tau}
=-a_e+i\left(\frac23+\frac{a_e}{\sqrt3}\right),
\qquad a_e=\frac{3r_e}{4b}.
\tag{14}
\]
Write the positive masses as \(\mu_a\), the negative masses as \(\nu_b\), and set
\[
S_+=\sum_a\mu_a,\quad S_-=\sum_b\nu_b,\quad
T_+=\sum_a\mu_a^2,\quad T_-=\sum_b\nu_b^2,\quad
S=S_++S_-,\quad D=S_+-S_-.
\tag{15}
\]
The exact extraction scalar is
\[
E_{\rm light}
=\pi i\left[
\frac n2(T_++T_-)-niS-\frac{5nf}{12}
\right].
\tag{16}
\]
The orientation-dependent linear core terms have already vanished by (2).

For a rank-\(n\) electric integral at level \(K=n+H-f/2\), the general fixed-FI duality has contact \(e^{\pi iA(L)/2}\), where
\[
\begin{aligned}
A(L)={}&
-\left(K+\frac\chi2\right)T_+
-\left(K-\frac\chi2\right)T_-
+\frac12S^2+(2n-f)iS\\
&-n^2-H^2+fn-\frac{f^2+\chi^2}{4}
+\frac12L^2+L(D-\chi i).
\end{aligned}
\tag{17}
\]
Its remaining factor \(\zeta^{K^2-\chi^2/4+2}\), with \(\zeta=e^{\pi i/12}\), has modulus one. Formula (17) is the arbitrary-rank form of [wall-rank.md, equations (10)–(11)](wall-rank.md), recorded directly for the mixed boundary problem in [wall-mixed-boundary.md](wall-mixed-boundary.md). It retains the term \(-H^2\); the special pure-wall coefficient \(13w^2\) cannot be changed by a substitution \(w\mapsto H\).

Adding (16) gives exactly
\[
\begin{aligned}
E_{\rm light}+\frac{\pi i}{2}A(L)
={}&\pi i\left[
C_H^{(0)}+\frac{L^2}{4}
+\frac L2(D-\chi i)+R_H^{(0)}
\right],\\
C_H^{(0)}={}&
\frac{q-H}{2}T_+
+\frac{p-H}{2}T_-
+\frac14S^2-\frac f2 iS,\\
R_H^{(0)}={}&
-\frac{n^2}{2}-\frac{H^2}{2}
+\frac{nf}{12}-\frac{f^2+\chi^2}{8}\in\mathbb R.
\end{aligned}
\tag{18}
\]
Every coefficient of a mass or a squared mass is now \(O(h)\); none is \(O(N)\).

If the full FI projection is performed on its justified contour, the trace contact is
\[
\begin{aligned}
B={}&
-\frac12\left(K+\frac\chi2\right)T_+
-\frac12\left(K-\frac\chi2\right)T_-
+S_+S_-\\
&+i[(n-q)S_++(n-p)S_-]
-\frac12[n^2-fn+H^2+pq].
\end{aligned}
\tag{19}
\]
Consequently,
\[
\boxed{
E_{\rm light}+\pi iB
=\pi i(C_H+R_H),
\quad
C_H=\frac{q-H}{2}T_+
+\frac{p-H}{2}T_-
+S_+S_--i(qS_++pS_-),
}
\tag{20}
\]
where
\[
R_H=-\frac{n^2}{2}-\frac{H^2}{2}
+\frac{nf}{12}-\frac{pq}{2}\in\mathbb R.
\tag{21}
\]
The relation between the two mass polynomials is
\[
C_H^{(0)}-C_H
=\frac{(D-\chi i)^2+\chi^2}{4}.
\tag{22}
\]
In particular the cancellation is available before trace projection. Applying (18) inside a truncated FI window requires no identification of that window with a completed trace integral.

## Exact physical coefficient

Use sums over light families, without the flavor multiplicity three:
\[
J=\sum_{e\in W}\sigma_e,\quad
u=\sum_{e\in W}r_e,\quad
v_\sigma=\sum_{e\in W}\sigma_er_e,\quad
Q=\sum_{e\in W}r_e^2,\quad
Q_\sigma=\sum_{e\in W}\sigma_er_e^2.
\tag{23}
\]
Then \(S=2iw-3iu/\tau\), \(D=2iJ-3iv_\sigma/\tau\), and \(\chi=3J\). Substitution in (20) gives the exact polynomial
\[
\boxed{
C_H=C_{\rm real}
+\frac{A_W}{\tau^2}-\frac{B_W}{\tau},
\qquad
C_{\rm real}=w^2+\frac23Hw-J^2,
}
\tag{24}
\]
\[
\boxed{
\begin{aligned}
A_W&=\frac{-3(3w-2H)Q+9JQ_\sigma
-9(u^2-v_\sigma^2)}{4},\\
B_W&=\frac{(4H-3w)u+3Jv_\sigma}{2}.
\end{aligned}
}
\tag{25}
\]
For the fixed-FI polynomial,
\[
C_H^{(0)}
=C_{\rm real}+2J^2+\frac{A_W^{(0)}}{\tau^2}
-\frac{B_W^{(0)}}{\tau},
\quad
A_W^{(0)}=A_W-\frac94v_\sigma^2,
\quad
B_W^{(0)}=B_W+\frac32Jv_\sigma.
\tag{26}
\]
These identities include empty light sets. If \(H=w\), they reduce to the pure multiple-wall cancellation.

The real parts on (1) are
\[
\operatorname{Re}\frac{\pi i}{\tau^2}=-\frac{c_*}{b^2},
\qquad
\operatorname{Re}\frac{\pi i}{\tau}=\frac{3\pi}{4b}.
\tag{27}
\]
Hence
\[
\operatorname{Re}(\pi iC_H)
=-\frac{c_*}{b^2}A_W-\frac{3\pi}{4b}B_W,
\tag{28}
\]
with the same formula using superscript \((0)\) before FI projection. Since
\[
|J|\le w,\quad |u|,|v_\sigma|\le w\gamma,
\quad |Q|,|Q_\sigma|\le w\gamma^2,
\]
both versions obey
\[
|A_W|+|A_W^{(0)}|
\le Cw(w+|H|)\gamma^2,\qquad
|B_W|+|B_W^{(0)}|
\le Cw(w+|H|)\gamma.
\tag{29}
\]
For \(0\le H\le h\), this gives
\[
\left|\operatorname{Re}(\pi i C_H)\right|
+\left|\operatorname{Re}(\pi i C_H^{(0)})\right|
\le Ch^2\left(\frac{\gamma^2}{b^2}+\frac{\gamma}{b}\right).
\tag{30}
\]
The linear term is retained; it cannot be bounded by a constant times \(a_{\max}^2\) uniformly as \(a_{\max}\to0\).

The FI factor has an additional exact simplification. On \(L=e^{i\pi/6}\ell\), \(\ell\in\mathbb R\),
\[
\boxed{
\operatorname{Re}\left\{\pi i\left[
\frac{L^2}{4}+\frac L2(D-\chi i)\right]\right\}
=-\frac{\pi\sqrt3}{8}\ell^2
+\frac{\pi\sqrt3}{4}J\ell
=-\frac{\pi\sqrt3}{8}(\ell-J)^2
+\frac{\pi\sqrt3}{8}J^2.
}
\tag{31}
\]
Indeed, the displacement-dependent part of \(D-\chi i\) is parallel to \(1-i/\sqrt3\), whose product with \(e^{i\pi/6}\) is real. Thus the contact itself creates no \(\gamma|\ell|/b\) loss.

## Restored scalar action

Retaining the complete core–external vector gives the scalar
\[
E_{\rm vec}
=\frac{2\pi in}{\tau}\sum_ed_e,
\qquad
\operatorname{Re}E_{\rm vec}
=\frac{3\pi n}{2b}\sum_ed_e.
\tag{32}
\]
The remaining characteristic product is the periodic insertion from [wall-multiple-action.md, equation (13)](wall-multiple-action.md); trace-dependent determinants must be retained when using it before FI projection.

Up to a unit phase, the exact trace-projected scalar is therefore
\[
\boxed{
\begin{aligned}
\operatorname{Re}E_{\rm restored}
={}&-\frac{c_*}{b^2}(\mathcal A_{\rm mix}+A_W)\\
&-\frac{3\pi}{4b}
\left[
2n\sum_{e\in F}r_e+B_W-2n\sum_ed_e
\right].
\end{aligned}
}
\tag{33}
\]
Before FI projection, replace \(A_W,B_W\) by \(A_W^{(0)},B_W^{(0)}\) and add (31). Every quantity in (33) is explicit in the physical external coordinates. The favorable heavy-far linear term remains present.

There is also a useful bound independent of any duality. Directly from (16),
\[
\operatorname{Re}E_{\rm light}
=\frac{9\sqrt3\pi n}{16b^2}\sum_{e\in W}r_e^2
-\frac{3\pi n}{4b}\sum_{e\in W}r_e.
\tag{34}
\]
If the comparison all-heavy scalar includes its favorable linear term, then
\[
\begin{aligned}
\operatorname{Re}(E_{\rm mix,pol}+E_{\rm light}-E_{\rm heavy})
={}&\frac{9\sqrt3\pi n}{16b^2}
\sum_{e\in W}\left[(r_e)_-^2-(r_e)_+^2\right]\\
&+\frac{3\pi n}{4b}\sum_{e\in W}|r_e|.
\end{aligned}
\tag{35}
\]
Only inward light displacements weaken this direct quadratic comparison. This alternative costs \(O(Nw\gamma^2/b^2+Nw\gamma/b)\), still with the light count present; it does not supply an overfilled compact-core bound by itself.

## Remaining magnetic cost

Assume \(0\le H\le h\). The continued trace magnetic density is
\[
\begin{aligned}
\mathcal M_H(y)={}&
e^{\pi i[K\sum_jy_j^2-Y^2]-\pi iDY}
D_H(y)^2\\
&\times\prod_{j,a}\Gamma_h(i-\mu_a-y_j;i,i)
\prod_{j,b}\Gamma_h(i-\nu_b+y_j;i,i),
\qquad Y=\sum_jy_j.
\end{aligned}
\tag{36}
\]
For \(H=0\), its integral is one. For \(H>0\), choose fixed padding \(a_0>0\) and
\[
A=\frac{3\gamma}{4b}+a_0.
\tag{37}
\]
Use the downward segment \(y=x-ix/\sqrt3\), \(|x|\le A\), with outward vertical tails. The pole separation and continuation are those of [wall-multiple-action.md, equations (16)–(25)](wall-multiple-action.md). They depend on the physical mass line (14), and hold for both signs of \(r_e\).

Writing \(y_j=x_j-ix_j/\sqrt3+is_j\), the exact Gaussian estimate is
\[
\begin{aligned}
\operatorname{Re}\{\pi i[K\sum_jy_j^2-Y^2]\}
&\le\frac{2\pi}{\sqrt3}KH A^2
-2\pi A(K-H)\sum_j|s_j|.
\end{aligned}
\tag{38}
\]
There are \(fH\le3h^2\) magnetic gamma factors. Their total constant cost is \(Ch^2(1+A^2)\), and their tail slopes, together with the \(D\) source, are absorbed by (38) for sufficiently small fixed \(\kappa\). The Vandermonde and contour length cost \(Ch^2(1+A)+CH\log(2+A)\). The \(pq\le9w^2/4\) mesons lie on the pole-free line
\[
\mu_a+\nu_b=-v+i(4/3+v/\sqrt3)
\]
and contribute at most \(Cw^2(1+A^2)\) to the logarithm.

Consequently the scalar-normalized magnetic and meson factor has logarithmic upper bound
\[
\boxed{
\frac{c_*}{b^2}KH\gamma^2
+C\frac{h^2}{b^2}
+C\frac{Nh}{b},
\qquad 0<b\le b_0,\quad 0\le\gamma\le\gamma_0.
}
\tag{39}
\]
The constants are independent of \(N,h,b,\gamma\) within these ranges; fixed padding and fixed \(\gamma_0\) may enter them. Expanding (37) shows why the padding contributes only \(O(Nh/b)\). The \(h^2\gamma^2/b^2\) and \(h^2\gamma/b\) costs from (30) are included in the displayed \(h^2/b^2\) allowance. There is no \(N^2\gamma^2/b^2\) term independent of \(h\).

For the actual compact argument, the fixed-FI bridge estimate in [wall-mixed-boundary.md](wall-mixed-boundary.md) retains the same leading term \(c_*KH\gamma^2/b^2\), a Gaussian FI bound, and explicit suppression for every released core coordinate. Formula (18), rather than a presumed full FI projection, supplies its physical normalization. The compact identification and inserted functional estimates are separate inputs to that application.

## Combined gap

The exact external–external factors replace their baseline quadratic pairs through
\[
\mathcal R_{\rm ext}
=\prod_{e<f}
\frac{F_\tau(t_e-t_f)}
{K_\tau e^{\pi i(t_e-t_f)^2/\tau^2}},
\tag{40}
\]
with \(F_\tau,K_\tau\) as in [chamber-action.md](chamber-action.md). The uniform real-pair estimate gives
\[
\log|\mathcal R_{\rm ext}|
\le C\frac{h^2}{b^2}+C\frac{h^2}{b}.
\tag{41}
\]
It includes coincidences and opposite-wall pairs. Core–external vectors, including their characteristic insertion on the specified root annulus, cost \(CNh/b\). Suppose the remaining heavy semilinear insertion and the actual compact completion bound have the controlled additional cost \(CNh\varepsilon_{\beta,\gamma}\), together with their explicit suppressed boundary terms. This is the functional input, not a consequence of scalar algebra.

For every contribution to which that compact input applies, equations (12), (30), (33), and (39)–(41) give
\[
\boxed{
\log|\mathcal C_{\rm mixed}|
\le
-\frac{c_*}{b^2}
\left[\mathcal A_{\rm mix}-KH\gamma^2\right]
+C\frac{h^2}{b^2}
+C\frac{Nh}{b}
+CNh\varepsilon_{\beta,\gamma}.
}
\tag{42}
\]
Here \(\mathcal C_{\rm mixed}\) is normalized by the common all-clumped exponential scalar; the explicit trace and Weyl measure are treated below. Since \(K\le N\) and \(H\le h\),
\[
\boxed{
\log|\mathcal C_{\rm mixed}|
\le
-\frac{2c_*}{5}\frac{Nh d_0^2}{b^2}
+c_*\frac{Nh\gamma^2}{b^2}
+C\frac{h^2}{b^2}
+C\frac{Nh}{b}
+CNh\varepsilon_{\beta,\gamma}.
}
\tag{43}
\]
This is the desired mixed-action separation. A sufficient order of choices is
\[
\gamma^2\le c_1d_0^2,\qquad
\kappa\le c_2d_0^2,\qquad
b\le c_3d_0^2,\qquad
b^2\varepsilon_{\beta,\gamma}\le c_4d_0^2,
\tag{44}
\]
where fixed small \(c_j>0\) absorb the constants in (43). It follows that
\[
|\mathcal C_{\rm mixed}|
\le \exp\left[-c\,\frac{Nh d_0^2}{\beta^2}\right].
\tag{45}
\]
There is no loss proportional to \(N^2\gamma^2/\beta^2\) without the external fraction.

The induced trace measure, the \(1/N!\) normalization, and a sum over the external label choices give the usual factor \(|\tau|^{-h}/h!\) after normalization by the central induced-trace Gaussian, as in [wall-multiple-action.md, equations (50)–(51)](wall-multiple-action.md). Its logarithm and fixed-dimensional external-volume factors are absorbed by a further fraction of (45). Any additional multiplicity from the global decomposition must be retained in that decomposition; it is not silently discarded here.

## Actual compact conditional density

The completed compact theorem in [wall-mixed-boundary.md, “Compact mixed bound”](wall-mixed-boundary.md) supplies the functional input directly, including the case \(H<0\). Its overfilled terms vanish until enough coordinates have been released, and all remaining product-completion boundaries, high-FI terms, and dense exterior terms are included in its bound.

To state the physical corollary, suppose the actual conditional core is the full asymmetric trace cube
\[
\mathcal Q_c=
\left\{\xi\in\mathbb R^n:
\sum_j\xi_j=0,\quad
-\delta_-\le\xi_j\le\delta_+\right\},
\qquad
0<\delta_{\min}\le\delta_{\max},
\qquad
\frac{\delta_{\max}}{\delta_{\min}}\le\Lambda.
\tag{46}
\]
Here \(\delta_{\min}=\min(\delta_-,\delta_+)\), \(\delta_{\max}=\max(\delta_-,\delta_+)\), and \(\Lambda\) is fixed. Require, for a fixed \(0<\eta<1\),
\[
\gamma\le(1-\eta)\delta_{\min}.
\tag{47}
\]
All heavy external factors must be holomorphic in the enlarged core strip without changing their selected branch; all light labels obey (5). The exact finite-\(\tau\) remainder must satisfy the Fourier and mass margins of the compact theorem. These are conditions on the same conditional cube in (46).

The electric variable \(x=i\xi/\tau\) has real endpoint widths
\[
A_\pm=\frac{3\delta_\pm}{4b},\qquad
a_{\max}\le\frac{3\gamma}{4b}.
\tag{48}
\]
Thus (47) is precisely the strict mass-to-endpoint separation used by that theorem. Its asymmetric endpoint ratio is \(\Lambda\). For sufficiently small \(b\), the required large minimum endpoint \(A_{\min}\ge A_0\) holds.

Let \(\mathcal L_n=e^{E_{\rm light}}\), and let \(\mathcal J_{\mathcal S}\) denote the Weyl-normalized induced-trace integral on the actual electric compact segment. Including the external characteristic product as its periodic test, the physical form of the compact theorem is
\[
\boxed{
\left|\mathcal L_n\mathcal J_{\mathcal S}[F]\right|
\le
\exp\left[
C\frac{Nh\gamma^2+h^2\delta_{\max}^2}{b^2}
+C\frac{N(h+1)}b
+CNh\varepsilon_{\rm eff}
\right].
}
\tag{49}
\]
The characteristic test adds only \(CNh/b\), already included in (49). Constants depend on the fixed endpoint ratio, strict margin, and analytic margins, not on \(N,h,b\). In particular, (49) is an absolute bound on the signed integral over the actual cube. It uses no lower bound on a completed core and no enlargement of a signed domain. The internal light scalar is already included in (49); multiplying it a second time would undo the cancellation.

Normalize the full physical integral by its common all-clumped scalar from [clump-contour.md](clump-contour.md), whose modulus is
\[
|\mathcal B_N(\tau)|
=\exp\left[
(N^2-1)\operatorname{Re}\left(-\frac{\pi i\Delta^3}{\tau^2}\right)
\right].
\tag{50}
\]
Let \(\rho_h(t)\,d^ht\) be the resulting complex conditional density after integrating the \(n\) core coordinates and summing the choices of \(h\) external labels, for one specified conditional cell. Its exact trace and Weyl conversion has magnitude
\[
\frac{|\tau|^{-h}}{h!\sqrt n}.
\tag{51}
\]
Indeed, induced trace coarea gives \(\sqrt{N/n}\), the physical SU normalization gives \(1/\sqrt N\), the core Weyl normalization contributes \(n!\), and the external label choice cancels \(n!/N!\) to \(1/h!\). All exterior periodic factors remain in \(F\) or in the exact pair ratio.

Multiply (49) by (8), (32), and the exact external-pair correction (41). Use (12), drop the favorable heavy-far linear term, and use \(h+1\le2h\). This gives
\[
\boxed{
\begin{aligned}
|\rho_h(t)|
\le{}&\frac{|\tau|^{-h}}{h!}
\exp\Bigg[
-\frac{2c_*}{5}\frac{Nh d_0^2}{b^2}
+C\frac{Nh\gamma^2}{b^2}\\
&\hspace{12mm}
+C\frac{h^2(1+\delta_{\max}^2)}{b^2}
+C\frac{Nh}{b}
+CNh\varepsilon_{\rm eff}
\Bigg].
\end{aligned}
}
\tag{52}
\]
The factor \(1/\sqrt n\le1\) was discarded in this upper bound. This corollary allows either sign of \(H=h-3v\).

Choose the fixed scales so that \(\gamma\ll d_0\), (47) holds, and
\(\kappa\ll d_0^2/(1+\delta_{\max}^2)\). Next take \(\beta\) sufficiently small, independently of \(N\), so that the endpoint condition and all source bounds hold and the last two terms of (52) are absorbed. For all sufficiently large \(N\) in the compact theorem's range,
\[
\boxed{
|\rho_h(t)|
\le\frac{|\tau|^{-h}}{h!}
\exp\left[-c\,\frac{Nh d_0^2}{\beta^2}\right],
\qquad 1\le h\le\kappa N.
}
\tag{53}
\]
Fixed powers \(C^h\) from an explicit cell multiplicity can be absorbed by decreasing \(c\). Their inclusion and the external parameter support must still follow the exact global decomposition.

The unresolved global issue is coverage. The geometric decomposition supplies full asymmetric conditional cubes and a positive \(d_0\), but it does not guarantee that every external wall offset is either strictly inside both light endpoint margins or safely beyond a heavy branch margin on that same cube. Offsets near those endpoints can satisfy neither hypothesis. Formula (53) proves the local conditional bound whenever the hypotheses hold; it does not assert that this admissible family already covers every sparse shell.

## Scope

The restored scalar identities (18), (20), (24)–(28), (31), and (33) are exact, and their physical coefficient expansions were checked symbolically. The action inequality (43) keeps the sharper nonnegative-rank magnetic baseline. The actual compact corollary (53) uses the completed mixed-boundary theorem and therefore also includes \(H<0\), asymmetric endpoints, the full semilinear insertion, and all completion boundaries, subject to the explicit strict endpoint and Fourier hypotheses.

This note proves no complete-index lower bound, no coefficient lower bound, and no nonvanishing of a signed conditional integral. Its role is to retain the correct physical normalization and show that the mixed cell has enough leading action gap for the compact estimates.

