# Native gauge loop

Date: 2026-10-28. Thirteenth analytic batch, baseline `5ef911a`. **The full four-step Hardy contact determinant and a complete canonically extracted reference have nonzero evaluated amplitudes with the full physical Gaussian source. The remaining contact operator does not collapse to its determinant.** An exact native conditional coefficient exhibits the missing canonical hole term. The original single-rank signed pressure remains unresolved. This record does not assign particles to quartets, truncate the scalar source, or apply a positive-base theorem directly to the unfused scalar \(x=ir\). New derivations await independent review.

The unit entry was reread in full, together with the twelfth continuation. The [conditional periodic source](cylindric-periodic-source.md), [four-step sewing interface](higher-return-functional.md), and [native gauge carrier](native-signed-annulus.md) fix the original observable and remaining current. The Markdown style skill is applied. No report, commit, parameter scan, or unchanged-proof review was performed.

## Exact conditional four-step operator

Retain the physical source
\[
x=ir,\quad r=e^{-\delta},\quad u=v=it,\quad
p=te^{-i\pi/4},\quad q=rp,\qquad t\in\{1/4,2/9\},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
g_m=(1-x^m)h_m,
\qquad f_m=x^m+g_m.
\tag{1}
\]
With independent standard complex Gaussians \(Z_m\), write the original conditional one-body source as
\[
V(z)=\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
\left(Z_m z^m+\overline Z_m z^{-m}\right).
\tag{2}
\]
The same square root occurs on both legs. Almost surely, \(V\) is analytic in a fixed annulus around the unit circle, also after the three small radial shifts below. Let \(T\) be the Hardy Toeplitz operator and
\[
D_xe_k=x^ke_k,\qquad K_Z=D_xT(e^V),\qquad X=x^4=r^4>0.
\tag{3}
\]
The canonical identity inherited from the scalar Cauchy determinant is
\[
x^{-N(N-1)/2}e_N(K_Z)
=\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{x^m}{m}|P_m|^2
+\sum_{m\ne0}V_mP_m\right]dU.
\tag{4}
\]
The original Gaussian average and singlet factor recover the original index. They are not removed by the four-step construction.

Set
\[
V_j(z)=V(x^{-j}z),\quad j=0,1,2,3,\qquad
W=V_3+V_2+V_1+V_0,
\]
\[
\mathcal C_4
=T(e^{V_3})T(e^{V_2})T(e^{V_1})T(e^{V_0})T(e^W)^{-1}.
\tag{5}
\]
Every Toeplitz operator inverted here has an analytic scalar logarithm and an invertible triangular Wiener–Hopf factorization. Its index is zero. The product \(\mathcal C_4-I\) is trace class. Moving \(D_x\) through the four Toeplitz factors gives the exact operator identity
\[
\boxed{
K_Z^4=D_X\mathcal C_4T(e^W).
}
\tag{6}
\]
The order in (5) is essential. Formula (6) retains the lower Hardy boundary. Replacing its right-hand side by \(D_XT(e^W)\) discards that boundary operator.

The four-step bulk source has the exact effective activity
\[
\boxed{
H_m=h_m\left(1+x^{-m}+x^{-2m}+x^{-3m}\right),
}
\tag{7}
\]
because
\[
mW_mW_{-m}
=g_m|Z_m|^2
\left(\sum_{j=0}^3x^{-jm}\right)
\left(\sum_{j=0}^3x^{jm}\right)
=(1-X^m)H_m|Z_m|^2.
\tag{8}
\]
The two geometric sums in (8) are different at the strict radius. Neither is replaced by its unit-root limit. At \(r=1\), \(H_m=0\) for \(4\nmid m\), while \(H_m=4h_m\) for \(4\mid m\).

## Complete Hardy contact determinant

For analytic scalar logarithms \(A,B\) with zero constant terms,
\[
\det\{T(e^A)T(e^B)T(e^{A+B})^{-1}\}
=\exp\left[-\sum_{m\ge1}mA_mB_{-m}\right].
\tag{9}
\]
Here and below, the determinant is the Fredholm determinant of an identity plus a trace-class operator. One direct proof writes
\(T(e^A)=e^{T(A_-)}e^{T(A_+)}\), and likewise for \(B\). The ratio in (9) is a bounded conjugate of the multiplicative commutator
\(e^{T(A_+)}e^{T(B_-)}e^{-T(A_+)}e^{-T(B_-)}\).
Its determinant equals the exponential of the trace of the additive commutator. This follows by differentiating the Fredholm determinant along the first exponential and integrating the trace-class commutator; conjugation preserves its trace. Finally,
\(\operatorname{Tr}[S^m,(S^*)^n]=-m\mathbf1_{m=n}\), which proves (9).

Apply (9) successively in the ordered product (5). The entire contact determinant is
\[
\boxed{
\det\mathcal C_4
=\exp\left[\sum_{m\ge1}A_m|Z_m|^2\right],
\qquad
A_m=h_m\left(3-x^{-m}-x^{-2m}-x^{-3m}\right).
}
\tag{10}
\]
Indeed, the ordered pair sum is
\(3x^{-m}+2x^{-2m}+x^{-3m}\), and
\[
-(1-x^m)(3x^{-m}+2x^{-2m}+x^{-3m})
=3-x^{-m}-x^{-2m}-x^{-3m}.
\]
Thus (10) includes every lower-Hardy contact in this four-step product, rather than only its first commutator. A useful exact identity is
\[
\boxed{A_m+H_m=4h_m.}
\tag{11}
\]

## Physical Gaussian amplitude

The entire original Gaussian average of (10) converges on the native physical family. The required bounds are uniform for \(r\ge999/1000\):
\[
\boxed{
\operatorname{Re}A_1<\frac35,\qquad
\operatorname{Re}A_2\le0,\qquad
|A_m|<\frac9{20}\quad(m\ge3).
}
\tag{12}
\]
Here is a complete source estimate. Write \(g=g_1\). The inherited physical bounds
\[
0<\operatorname{Re}g<\frac{51}{40},\qquad
1<\operatorname{Im}g<\frac98
\]
and \(h_1=g/(1-ir)\) imply
\(\operatorname{Re}h_1<7/50\) and \(\operatorname{Im}h_1<5/4\).
For the first mode, the factor in (10) is
\[
3+r^{-2}+i(r^{-1}-r^{-3}).
\]
Its real part is below \(401/100\), and the absolute value of its imaginary part is below \(1/100\). Hence
\[
\operatorname{Re}A_1
<\frac{401}{100}\frac7{50}
+\frac1{100}\frac54
=\frac{5739}{10000}<\frac35.
\]
For \(m=2\), the factor is the positive real number
\(3+r^{-2}-r^{-4}+r^{-6}\). The inherited \(\operatorname{Re}f_2\le-7/6\) implies \(\operatorname{Re}h_2<0\), proving the second inequality.

For all \(m\ge3\), retain the complete geometric source envelope
\[
|h_m|\le\frac{352}{75}t^m,
\qquad tr^{-3}<\frac{251}{1000}.
\]
It gives
\[
|A_m|\le\frac{704}{25}
\left(\frac{251}{1000}\right)^m,
\qquad
\frac{704}{25}\left(\frac{251}{1000}\right)^3
=\frac{173945761}{390625000}<\frac9{20}.
\tag{13}
\]
Thus \(\operatorname{Re}(1-A_m)>2/5\) for every mode, and the sum of \(|A_m|\) is uniformly finite. Modewise Gaussian integration now proves the complete nonzero amplitude
\[
\boxed{
\int\det\mathcal C_4\,d\gamma(Z)
=\prod_{m\ge1}(1-A_m)^{-1}.
}
\tag{14}
\]
The infinite product and its inverse are uniformly bounded. For example the preceding envelopes give \(\sum_m|A_m|<11\), and integration of the logarithm along \(1-sA_m\), \(0\le s\le1\), gives the coarse bounds \(e^{-30}<|(14)|<e^{30}\).

Let \(h_m^*=h_m|_{r=1}\). Uniform convergence of the differentiated geometric envelopes gives
\[
\boxed{
\int\det\mathcal C_4\,d\gamma
=\prod_{4\nmid m}(1-4h_m^*)^{-1}
\{1+O_t(\delta)\}.
}
\tag{15}
\]
This is an evaluated full-source boundary determinant amplitude. It is not yet the canonical amplitude of (6).

## Complete canonical reference

There is also a canonically extracted reference that can be evaluated after the whole physical Gaussian average. Define
\[
\mathfrak B_n
=(X;X)_nX^{-n(n-1)/2}
\int \det\mathcal C_4\,
e_n\!\left(D_XT(e^W)\right)d\gamma(Z).
\tag{16}
\]
The determinant in the integrand remains correlated with the same fields as the canonical coefficient. It is not replaced by its separate Gaussian average.

The exact Gaussian completion of (16), using (8), produces the positive-scalar native family with activity
\[
\widetilde h_m=\frac{H_m}{1-A_m}.
\tag{17}
\]
More explicitly, (16) is
\[
\prod_m(1-A_m)^{-1}\,(X;X)_n
\int_{U(n)}
\exp\left[
\sum_{m\ge1}\frac{X^m+(1-X^m)\widetilde h_m}{m}
|P_m|^2\right]dU.
\tag{18}
\]
All source modes and the canonical rank are present in (18). Only the scalar reference in this auxiliary expression is \(X>0\); the original operator remains (6).

The activities have a uniform strict trace-class bound:
\[
\boxed{
|\widetilde h_m|\left(\frac65\right)^m<\frac{15}{16}
\quad\text{for every }m,
}
\tag{19}
\]
with a geometric envelope in \(m\). To see this, (7) gives \(|H_1|<1/25\), because both \(|1-r^{-2}|\) and \(|r^{-3}-r^{-1}|\) are below \(1/100\) and \(|h_1|\le2\). Hence the weighted first activity is below \(3/25\). The second geometric sum is \((1-r^{-2})(1+r^{-4})\); together with \(|h_2|\le22/75\) and \(\operatorname{Re}A_2\le0\), it also gives a much smaller bound than (19). For \(m\ge3\),
\[
|H_m|\le\frac{1408}{75}
\left(\frac{251}{1000}\right)^m,
\qquad |1-A_m|>\frac{11}{20}.
\]
The largest weighted bound is at \(m=3\), where it is
\[
\frac{20}{11}\frac{1408}{75}
\left(\frac65\frac{251}{1000}\right)^3
=\frac{1138554072}{1220703125}<\frac{15}{16}.
\tag{20}
\]

For clarity, the full positive-base rank estimate can be proved without dropping a source. The [positive Hall–Littlewood evaluation operator](extensive-trace.md) at \(X\in(0,1)\) has eigenvalue
\[
c_{n,\ell}(X)=\prod_{j=n-\ell+1}^n(1-X^j)
\quad(\ell\le n),
\qquad c_{n,\ell}=0\quad(\ell>n),
\]
and satisfies \(0\le C_n(X)\le I\). The substitution \(p_m\mapsto\widetilde h_mp_m\) is diagonal and trace class in the positive power-sum Hilbert basis. On total degree \(D\le n/2\),
\[
\|C_n-I\|\le\frac{X^{n/2}}{1-X}
\le C\delta^{-1}e^{-2n\delta}.
\]
On \(D>n/2\), the complete trace tail is at most
\[
\left(\frac65\right)^{-n/2}
\prod_m\left(1-\left(\frac65\right)^m
|\widetilde h_m|\right)^{-1}.
\]
The product is uniformly finite by (19) and its geometric envelope. This proves, through every rank,
\[
\boxed{
\mathfrak B_n
=\prod_{m\ge1}(1-4h_m)^{-1}
+O_t\left(\delta^{-1}e^{-2n\delta}
+e^{-c n}\right),
\qquad c=\frac12\log\frac65.
}
\tag{21}
\]
Equation (11) was used to combine the two stable products after the exact Gaussian completion. The limit in (21) is nonzero and uniformly bounded with a bounded inverse on the physical family. In particular, at \(\delta_N=1/\log(N+e)\) and \(n\) proportional to \(N\), (21) is a complete nonzero zero-pressure canonical reference amplitude. It is not an assigned quartet contribution to the original gauge cycle.

## Exact remaining contact operator

The corresponding complete fourth-power canonical current is
\[
\mathfrak A_n^{(4)}
=(X;X)_nX^{-n(n-1)/2}
\int e_n\!\left(D_X\mathcal C_4T(e^W)\right)d\gamma.
\tag{22}
\]
Its exact difference from the evaluated reference is
\[
\boxed{
\begin{split}
\mathfrak E_n={}&(X;X)_nX^{-n(n-1)/2}\int
\Big[
e_n(D_X\mathcal C_4T(e^W))\\
&\hspace{35mm}-\det\mathcal C_4\,
e_n(D_XT(e^W))
\Big]d\gamma,
\qquad
\mathfrak A_n^{(4)}=\mathfrak B_n+\mathfrak E_n.
\end{split}
}
\tag{23}
\]
The canonical integral in (22) is interpreted through its finite-rank original Cauchy formula before Gaussian completion. No estimate of \(\mathfrak E_n\) at the required quadratic scale is proved here. In particular, a bound on \(\det\mathcal C_4\) does not bound (23).

There is an actual native conditional counterterm to exact determinant closure. Keep the physical first-mode coefficient \(g_1\), set the higher conditional fields to zero, and mark the first conditional activity by \(\epsilon\). Thus \(V=u z+v z^{-1}\) with \(uv=\epsilon g_1|Z_1|^2\). This is a test within the original conditional field family, not a replacement for its full Gaussian integral. Put
\[
S_-(x)=3x^{-1}+2x^{-2}+x^{-3}.
\]
To first order in \(uv\), the full contact operator is
\[
\mathcal C_4=I-uvS_-(x)\,|e_0\rangle\langle e_0|+O((u,v)^3).
\tag{24}
\]
The canonical occupation of level zero under \(D_X\) is exactly \(1-X^n\):
\[
\frac{e_{n-1}(X,X^2,\ldots)}{e_n(1,X,X^2,\ldots)}=1-X^n.
\tag{25}
\]
Consequently
\[
\boxed{
\begin{split}
&(X;X)_nX^{-n(n-1)/2}
\bigl[e_n(D_X\mathcal C_4T(e^W))
-\det\mathcal C_4\,e_n(D_XT(e^W))\bigr]\\
&\hspace{25mm}=uvS_-(x)X^n+O((u,v)^3).
\end{split}
}
\tag{26}
\]
The displayed coefficient is nonzero for the strict native \(x=ir\). After averaging this marked first field, its coefficient of \(\epsilon\) is \(-A_1X^n\), where \(A_1=-g_1S_-(x)\). Thus even the exact full contact determinant cannot replace the canonically weighted boundary operator. The missing term is a thermal hole at the lower Hardy boundary. At fixed order it becomes small when \(n\delta\to\infty\); that does not control the complete source series at macroscopic fields.

There is a second, independent canonical issue. If
\(\Xi_Z(s)=\det(1+sK_Z)\), then the exact identity is
\[
\boxed{
\prod_{j=0}^3\Xi_Z(i^j s)
=\det(1-s^4K_Z^4).
}
\tag{27}
\]
Its coefficient of \(s^{4n}\) mixes all four ranks whose sum is \(4n\). It is not the original single coefficient \(e_n(K_Z)\), and averaging the product uses the same fields in all four factors. Equations (21) and (23) cannot be transferred to the physical single-rank index by taking a fourth root or multiplying separately averaged factors.

## Native loop equation

The ordinary Schwinger–Dyson equation confirms the same nonclosure without a Gaussian representation. Let \(\langle F\rangle_f\) denote the unnormalized full \(U(N)\) integral with insertion \(F\) and every \(f_m\) in (1). Integration of the exact periodic derivative with vector field \(z_i^n\), inserted against \(P_{-n}\), gives
\[
\begin{split}
nN\langle1\rangle_f
={}&N(1-f_n)\langle P_nP_{-n}\rangle_f
+\sum_{k=1}^{n-1}\langle P_kP_{n-k}P_{-n}\rangle_f\\
&+f_n\langle P_{2n}P_{-n}^2\rangle_f\\
&+\sum_{m\ne n}f_m
\langle P_{n+m}P_{-m}P_{-n}
-P_{n-m}P_mP_{-n}\rangle_f.
\end{split}
\tag{28}
\]
All sums converge at the strict radius. The factor \(1-f_n=(1-x^n)(1-h_n)\) supplies the scalar four-sheet difference, but the cubic loops in (28) are independent connected data. A common quarter rotation leaves each complete neutral insertion unchanged and does not cancel them. Inserting the hard trace band or odd-source wedge additionally creates its full boundary flux; the unmasked identity is not asserted for such a restriction without that flux.

## Remaining limit

The new completed quantities are the full contact determinant amplitude (14)–(15) and the entire canonical reference (21). The precise missing operator is (23), and the genuine canonical hole coefficient (26) disproves an exact scalar closure. The quartic identity (27) imposes a further correlated-rank assembly before any statement about the original \(SU(N)\) index can follow.

A successful continuation needs a complete estimate of the canonically weighted contact operator, including its inverse minors or thermal hole expansion, followed by the original one-rank extraction and original Gaussian average. The positive-base reference alone supplies none of those steps. No full native signed amplitude, original slice pressure, coefficient-window theorem, or entropy counterexample is obtained here.
