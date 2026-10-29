# Native correlated rank

Date: 2026-10-28. Fourteenth analytic batch, baseline 937bbcf. **The original single-rank observable has a complete upper bound in terms of the positive canonical trace norm of the actual weighted four-step contact operator, with zero added quadratic cost.** This bound includes every canonical state and the full common Gaussian field; it does not take a fourth root of an averaged determinant. An independent exact Bargmann reflection expresses the original single-rank wall through Laguerre multipliers. Its full physical weighted series converges, but the reflected wall is unbounded at every fixed rank. Thus a contractive dual Gaussian kernel does not by itself control the original wall. The required positive contact norm, and the original signed pressure, remain unestimated at zero rate.

The unit entry was reread in full, together with the fourteenth coordination record. The complete [native four-step identity](native-gauge-loop.md) is used with its weighted Hardy operator intact. No field cutoff, rank cutoff, parameter scan, or new quartet reference is introduced.

## Original rank and exact four-step operator

Retain
\[
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,
\qquad t\in\{1/4,2/9\},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]
With the original independent standard complex Gaussians, let
\[
V_Z(z)=\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
\left(Z_mz^m+\overline Z_mz^{-m}\right),
\qquad
K_Z=D_xT(e^{V_Z}),\quad D_xe_j=x^je_j.
\tag{2}
\]
The same square root appears on both legs. Put
\[
E_N=\frac{N(N-1)}2,\qquad X=x^4=r^4.
\]
The exact original rank coefficient and its singlet are
\[
\boxed{
I_N=(1-x)e^{-G}x^{-E_N}
\int e_N(K_Z)\,d\gamma(Z).
}
\tag{3}
\]
The coefficient \(e_N\) is taken before the Gaussian integral.

Use the existing ordered contact operator
\[
\mathcal C_4=
T(e^{V_3})T(e^{V_2})T(e^{V_1})T(e^{V_0})
T(e^W)^{-1},
\]
\[
V_j(z)=V_Z(x^{-j}z),\qquad
W=\sum_{j=0}^3V_j.
\]
Then
\[
\boxed{K_Z^4=D_X\mathcal C_4T(e^W).}
\tag{4}
\]
Every Hardy contact remains in \(\mathcal C_4\). The positive canonical quantity needed below is
\[
\boxed{
\mathfrak T_N=
(X;X)_N X^{-E_N}
\int
\left\|\bigwedge\nolimits^N
\left(D_X\mathcal C_4T(e^W)\right)\right\|_1
\,d\gamma(Z).
}
\tag{5}
\]
This is the trace norm of the actual rank-\(N\) exterior power, with the same Gaussian fields inside all four steps. It is not the modulus of the corresponding signed canonical trace.

## Complete single-rank bound

Define the full source norm
\[
B(Z)=2\sum_{m\ge1}\sqrt{\frac{|g_m|}{m}}\,|Z_m|.
\tag{6}
\]
For \(0<\vartheta<1\), put
\[
\alpha_\vartheta=\frac{1-\vartheta}{4-\vartheta},
\qquad
\beta_\vartheta=\frac3{4-\vartheta},
\qquad \alpha_\vartheta+\beta_\vartheta=1,
\]
\[
M(\lambda)=\int e^{\lambda B(Z)}d\gamma(Z).
\tag{7}
\]
The following finite-rank inequality holds with every Gaussian mode included:
\[
\boxed{
|I_N|\le
\mathcal P_N(\vartheta)\,
\mathfrak T_N^{\alpha_\vartheta},
}
\tag{8}
\]
\[
\begin{split}
\mathcal P_N(\vartheta)
={}&|1-x|e^{-\Re G}\,
r^{-\beta_\vartheta\vartheta E_N/2}\\
&\times
(r^{\vartheta/2};r^{\vartheta/2})_N^{-\beta_\vartheta}
(X;X)_N^{-\alpha_\vartheta}
M(\vartheta N)^{\beta_\vartheta}.
\end{split}
\tag{9}
\]
All scalar and singlet factors are displayed.

At the prescribed slow radius, choose
\[
\delta_N=\frac1{\log(N+e)},\qquad
\vartheta_N=\sqrt{\delta_N}.
\tag{10}
\]
Then
\[
\log\mathcal P_N(\vartheta_N)
=O_t\!\left(
\delta_NN^2+N\sqrt{\delta_N}+\delta_N^{-3/2}
\right)=o(N^2),
\tag{11}
\]
and therefore
\[
\boxed{
\limsup_N\frac1{N^2}\log(1+|I_N|)
\le\frac14
\limsup_N\frac1{N^2}\log(1+\mathfrak T_N).
}
\tag{12}
\]
In particular, a zero quadratic upper rate for the actual positive current (5) would prove zero added-one pressure for the complete original slice, through all integer ranks. The signed current
\[
(X;X)_N X^{-E_N}\int e_N(K_Z^4)d\gamma
\]
does not suffice for (12).

## Proof without a state cutoff

The Toeplitz norm obeys \(\|T(e^{V_Z})\|\le e^{B(Z)}\). Thus, with singular values indexed from zero,
\[
s_j(K_Z)\le e^{B(Z)}r^j.
\tag{13}
\]
Order the eigenvalues by decreasing modulus, with algebraic multiplicity. The multiplicative Weyl inequality gives
\[
|\lambda_j(K_Z)|^{j+1}
\le\prod_{\ell=0}^j|\lambda_\ell(K_Z)|
\le e^{(j+1)B(Z)}r^{j(j+1)/2},
\]
and hence
\[
|\lambda_j(K_Z)|\le e^{B(Z)}r^{j/2}.
\tag{14}
\]

For each \(N\)-element set \(J\) of eigenvalue indices, let
\(a_J=\prod_{j\in J}|\lambda_j(K_Z)|\). Hölder's inequality gives the exact canonical interpolation
\[
\sum_Ja_J
\le
\left(\sum_Ja_J^\vartheta\right)^{\beta_\vartheta}
\left(\sum_Ja_J^4\right)^{\alpha_\vartheta}.
\tag{15}
\]
The two sums include every canonical state. Equation (14) implies
\[
\sum_Ja_J^\vartheta
\le e^{\vartheta NB(Z)}
e_N(D_{r^{\vartheta/2}}).
\tag{16}
\]
The eigenvalues of \(\bigwedge^N(K_Z^4)\) are the fourth powers of the canonical eigenvalue products. Absolute eigenvalue summation is bounded by trace norm, so
\[
\sum_Ja_J^4
\le\left\|\bigwedge\nolimits^N(K_Z^4)\right\|_1.
\tag{17}
\]
Since \(|e_N(K_Z)|\le\sum_Ja_J\), Gaussian Hölder with the same exponents yields
\[
\boxed{
\int|e_N(K_Z)|\,d\gamma
\le
\left[
e_N(D_{r^{\vartheta/2}})M(\vartheta N)
\right]^{\beta_\vartheta}
\left[
\int\left\|\bigwedge\nolimits^N(K_Z^4)\right\|_1d\gamma
\right]^{\alpha_\vartheta}.
}
\tag{18}
\]
Using \(e_N(D_y)=y^{E_N}/(y;y)_N\), equations (3), (5), and (18) give (8)–(9). The residual scalar power is exactly
\[
-E_N+\frac{\beta_\vartheta\vartheta E_N}{2}
+4\alpha_\vartheta E_N
=-\frac{\beta_\vartheta\vartheta E_N}{2}.
\]
No artificial energy, level, or field cutoff is used.

All quantities in (18) are integrable. Write
\[
b_m=2\sqrt{|g_m|/m},\quad
S_1=\sum_mb_m,\quad S_2=\sum_mb_m^2.
\]
The complete physical envelope \(|g_m|\le16t^m\) gives
\[
S_1\le8,\qquad S_2\le\frac{64}{3}.
\tag{19}
\]
For a standard complex Gaussian, direct radial integration gives
\[
\mathbb E e^{u|Z|}
\le e^{\sqrt\pi u+u^2/4}\qquad(u\ge0).
\]
Independence therefore proves the complete-mode bound
\[
\boxed{
M(\lambda)\le
\exp\left[\sqrt\pi S_1\lambda+\frac{S_2}{4}\lambda^2\right].
}
\tag{20}
\]
For the other factor, put \(A=\bigwedge^NK_Z\). Schatten Hölder gives
\[
\|A^4\|_1\le\|A\|_4^4
=e_N(\{s_j(K_Z)^4\}_j)
\le e^{4NB(Z)}\,\frac{X^{E_N}}{(X;X)_N}.
\]
Consequently
\[
0\le\mathfrak T_N\le M(4N)<\infty.
\tag{21}
\]
This bound establishes full integrability; it is not a competitive zero-pressure estimate.

Finally,
\[
-\log(e^{-a};e^{-a})_\infty\le\frac{\pi^2}{6a}
\]
and (20) imply (11). Thus the bridge (12) has a genuinely subquadratic cost after the full source average, not only at a fixed field.

## Exact correlated projection

Let \(\Xi_Z(s)=\det(1+sK_Z)\). At a fixed field,
\[
\prod_{j=0}^3\Xi_Z(i^js)=\det(1-s^4K_Z^4).
\tag{22}
\]
Its complete degree-\(4n\) identity is
\[
\sum_{n_0+n_1+n_2+n_3=4n}
i^{n_1+2n_2+3n_3}
\prod_{j=0}^3e_{n_j}(K_Z)
=(-1)^n e_n(K_Z^4).
\tag{23}
\]
Every rank tuple is present, and its factors share the same field. Gaussian completion of this finite coefficient retains those correlations.

The original single rank instead has the exact independent-fugacity projection
\[
e_N(K_Z)=
[z_0^Nz_1^0z_2^0z_3^0]
\prod_{j=0}^3\Xi_Z(i^jz_j).
\tag{24}
\]
The coefficient in (24) precedes Gaussian integration. A grand-rank Gaussian average of the entire determinants is not asserted to converge. Restricting the four fugacities to their common diagonal produces (23), not (24).

Equivalently, if \(A_N=\bigwedge^NK_Z\) and \(\mathsf S\) cyclically permutes four copies of its canonical Hilbert space, then
\[
\operatorname{Tr}\{\mathsf S(A_N\otimes A_N\otimes A_N\otimes A_N)\}
=\operatorname{Tr}A_N^4=e_N(K_Z^4).
\tag{25}
\]
The original boundary functional is \(\operatorname{Tr}A_N\). Equation (18) is a controlled comparison of these canonical data using the positive trace norm; it does not identify the two boundary functionals or independently average the replicas.

## Exact single-rank wall reflection

There is a separate exact description of the wall that appears when a stable dual Gaussian parameter is introduced. It retains the original single rank and every scalar mode.

Define the scalar-normalized original integral
\[
R_N=(x;x)_N
\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{x^m}{m}|P_m|^2\right]
\exp\left[\sum_{m\ge1}\frac{(1-x^m)h_m}{m}|P_m|^2\right]dU,
\]
\[
I_N=e^{-G}D_N^{-1}R_N,\qquad
D_N=\prod_{j=2}^N(1-x^j).
\tag{26}
\]
Set
\[
b_m=4h_m,\qquad
\zeta_m=\frac{b_m}{b_m-1}
=-\frac{4h_m}{1-4h_m},\qquad
C_m(U)=\frac{1-x^m}{4m}|P_m|^2.
\tag{27}
\]
Let \(L_k\) be the ordinary Laguerre polynomial,
\[
L_k(C)=\sum_{j=0}^k(-1)^j\binom{k}{j}\frac{C^j}{j!}.
\]
For a finitely supported occupation vector \(\mathbf k\), define the exact reflected rank multiplier
\[
\boxed{
D_{N,\mathbf k}(x)=
(x;x)_N\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{x^m}{m}|P_m|^2\right]
\prod_{m\ge1}L_{k_m}(C_m(U))\,dU.
}
\tag{28}
\]
It contains the original rank wall and complete scalar measure.

The full original integral is
\[
\boxed{
R_N=
\prod_{m\ge1}(1-4h_m)^{-1}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
D_{N,\mathbf k}(x).
}
\tag{29}
\]
This follows from the exact generating identity
\[
\sum_{k\ge0}\zeta^kL_k(C)
=\frac1{1-\zeta}
\exp\left[-\frac{C\zeta}{1-\zeta}\right],
\]
\[
e^{bC}=(1-b)^{-1}
\sum_{k\ge0}\left(\frac b{b-1}\right)^kL_k(C).
\tag{30}
\]
Thus the reflection changes the canonical multiplier, rather than preserving an orthogonal wall.

The same formula represents the actual renormalized residual with its complete stable subtraction. Define
\[
A=e^{-G}\prod_{m\ge1}(1-h_m)^{-1},
\qquad U_N=I_N-\frac{A}{D_N},
\qquad |\mathbf k|=\sum_mk_m.
\]
Since
\[
\prod_m(1-4h_m)^{-1}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
\left(\frac34\right)^{|\mathbf k|}
=\prod_m(1-h_m)^{-1},
\]
one obtains the exact all-mode residual identity
\[
\boxed{
U_N=
\frac{e^{-G}}{D_N}
\prod_{m\ge1}(1-4h_m)^{-1}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
\left[
D_{N,\mathbf k}(x)-\left(\frac34\right)^{|\mathbf k|}
\right].
}
\tag{30a}
\]
The constant occupation cancels exactly. The complete convergence bound below applies to (30a) after adding the bounded stable geometric sum. At each fixed original transverse grade, this is also a finite formal identity: \(h_m\), and hence \(\zeta_m\), starts at transverse grade at least \(m\). No source-degree tail is discarded.

For each fixed occupation \(\mathbf k\), the bracket in (30a) tends to zero on the prescribed slow radius:
\[
D_{N,\mathbf k}(ie^{-\delta_N})
\longrightarrow(3/4)^{|\mathbf k|},
\qquad \delta_N=1/\log(N+e).
\tag{30b}
\]
One precise finite-degree justification is to expand (28) into the usual scalar-normalized power-sum moments \(c_{N,\boldsymbol\nu}(x)\):
\[
D_{N,\mathbf k}
=\sum_{\boldsymbol\nu\le\mathbf k}
(-1)^{|\boldsymbol\nu|}
\binom{\mathbf k}{\boldsymbol\nu}
4^{-|\boldsymbol\nu|}c_{N,\boldsymbol\nu}(x).
\tag{30c}
\]
Here
\[
c_{N,\boldsymbol\nu}(x)
=(x;x)_N\int_{U(N)}
e^{\sum_mx^m|P_m|^2/m}
\prod_m\frac1{\nu_m!}
\left(\frac{1-x^m}{m}|P_m|^2\right)^{\nu_m}dU,
\qquad
|\boldsymbol\nu|_{\rm wt}=\sum_m m\nu_m.
\]
On each fixed total symmetric-function degree, the exact Hall–Littlewood rank operator has eigenvalues
\((x;x)_N/(x;x)_{N-\ell}\), with \(\ell\) bounded by that degree. Their difference from one is \(O(r^{N-\ell})\). The finite change of basis is rational in \(x\), with only a fixed finite pole order as \(x\to i\); therefore
\[
c_{N,\boldsymbol\nu}(ie^{-\delta})
=1+O_{\boldsymbol\nu}
\left(\delta^{-C_{\boldsymbol\nu}}e^{-(N-|\boldsymbol\nu|_{\rm wt})\delta}\right).
\]
The error vanishes on (10), where \(N\delta_N\) dominates every fixed multiple of \(\log(1/\delta_N)\). Equation (30b) follows by the finite binomial sum. This assertion is not uniform over the occupations retained in (30a), and is not transferred to a regulator of order \(N^{-2}\), where the scalar powers \(x^N\) are not damped.

The dual parameters are uniformly inside the unit disk on the two physical slow-radius families:
\[
\sup_m|\zeta_m|<1,\qquad
\sum_m|\zeta_m|<\infty,
\tag{31}
\]
with a uniform strict margin for sufficiently large rank. Indeed,
\[
|1-4h_m|^2-16|h_m|^2=1-8\Re h_m.
\]
At the root, \(\Re h_1<1/10\) and \(|h_1|<5/4\) for both \(t\), so the first dual modulus squared is at most \(125/126\). These strict bounds persist inward. The second mode has \(\Re h_2<0\). For \(m\ge3\), the complete envelope \(|h_m|\le(352/75)t^m\) gives
\[
|\zeta_m|\le\frac{1408}{53}t^m,\qquad
\frac{1408}{53}\left(\frac14\right)^3
=\frac{22}{53}<1.
\tag{32}
\]

## Complete convergence and its cost

Equation (29) is an actual full physical-source equality, not merely a formal source expansion. Put \(\rho_m=\sqrt{|\zeta_m|}\), with zero modes interpreted by continuity. Cauchy's bound on (30), at \(|z|=\rho_m\), gives
\[
\sum_{k\ge0}|\zeta_m|^k|L_k(C)|
\le(1-\rho_m)^{-2}
\exp\left[\frac{\rho_m}{1-\rho_m}|C|\right].
\tag{33}
\]
Consequently, with
\[
\Lambda_t(r)=
\sum_{m\ge1}
\frac{|1-x^m|}{4m}\frac{\rho_m}{1-\rho_m},
\tag{34}
\]
the complete absolute reflected sum obeys
\[
\boxed{
\sum_{\mathbf k}|\boldsymbol\zeta^{\mathbf k}D_{N,\mathbf k}|
\le
\frac{|(x;x)_N|}{(r;r)_N}
\prod_{m\ge1}(1-\rho_m)^{-2}
e^{N^2\Lambda_t(r)}.
}
\tag{35}
\]
Both the infinite product and \(\Lambda_t(r)\) are uniformly finite near the physical root, by (31)–(32). The scalar ratio has logarithm \(O(1/\delta)\). To obtain (35), use \(|P_m|\le N\), take the modulus of the full scalar measure only after the source estimate, and integrate its positive reference at \(r\):
\[
\int_{U(N)}e^{\sum_mr^m|P_m|^2/m}dU=(r;r)_N^{-1}.
\]
Every physical mode and every reflected occupation are included.

Thus the dual thermal operator with eigenvalues \(\boldsymbol\zeta^{\mathbf k}\) is trace class, and its product with the reflected multiplier has a well-defined absolutely convergent trace. Bound (35), however, permits a quadratic wall cost. It does not turn (29) into a zero-pressure theorem and is not competitive with the existing physical upper caps.

## The reflected wall is unbounded

The lost contractivity is not hypothetical. For each fixed \(N\ge2\) and each strict native \(x=ir\), the diagonal multiplier in (28) is unbounded already on the first-mode occupation line:
\[
\boxed{\sup_{k\ge0}|D_{N,(k,0,\ldots)}(x)|=\infty.}
\tag{36}
\]
This concerns the actual reflected single-rank wall, not a replacement of the full physical source by a one-mode index.
Subtracting the bounded sequence \((3/4)^k\) leaves the same unboundedness for the actual residual multiplier in (30a).

To prove it, set \(c=(1-x)/4\) and define the entire fixed-rank test
\[
F_N(b)=(x;x)_N\int_{U(N)}
e^{\sum_mx^m|P_m|^2/m}\,
e^{bc|P_1|^2}\,dU.
\tag{37}
\]
The generating function of the first-mode multipliers is exactly
\[
\sum_{k\ge0}D_{N,(k,0,\ldots)}\zeta^k
=\frac1{1-\zeta}
F_N\left(\frac{\zeta}{\zeta-1}\right),
\qquad |\zeta|<1.
\tag{38}
\]
Choose \(a>1/r\), \(b_T=T(-1+ia)\), and
\(\zeta_T=b_T/(b_T-1)\). Then \(|\zeta_T|<1\),
\(1-|\zeta_T|\asymp T^{-1}\), and
\[
\Re(b_Tc)=\frac{ar-1}{4}T>0.
\]
For fixed \(N\), ordinary complex Laplace expansion around the full central set \(U=e^{i\theta}I\) gives
\[
F_N(b_T)=
\mathcal C_N(x)(b_Tc)^{-(N^2-1)/2}
e^{b_TcN^2}\{1+O(T^{-1})\},
\qquad \mathcal C_N(x)\ne0.
\tag{39}
\]
This expansion has no source truncation. The scalar factor at the maximum is \((1-x)^{-N^2}\ne0\), and its complete series is analytic there at every strict \(r<1\). In transverse eigenangle coordinates,
\[
|\operatorname{Tr}U|^2
=N^2-N\sum_j(\theta_j-\overline\theta)^2
+O(|\theta-\overline\theta|^4).
\]
The Haar Vandermonde gives the nonzero Gaussian integral and the power \((N^2-1)/2\) in (39). Away from this central set, the real part of the exponent is strictly smaller. The argument uses fixed rank only; it is not a large-rank saddle claim.

If the coefficients in (38) were bounded by a fixed \(M_N\), its modulus at \(\zeta_T\) would be at most \(M_N/(1-|\zeta_T|)=O(M_NT)\). Equations (38)–(39) instead grow as a nonzero polynomial factor times \(e^{(ar-1)TN^2/4}\). This proves (36).

At rank one, the same fact is visible directly from
\(D_{1,(k)}=L_k((1-x)/4)\). The fixed-rank argument above includes every physical rank \(N\ge2\).

## What the dual coherent contraction proves

The contact determinant has the exact activity
\[
A_m=h_m(3-x^{-m}-x^{-2m}-x^{-3m}),
\qquad
\det\mathcal C_4=e^{\sum_mA_m|Z_m|^2},
\]
and \(\Re(1-A_m)>2/5\) on the established physical domain. For the proposed four-slot dual covariance, put
\[
a_m=(1,x^{-m},x^{-2m},x^{-3m}),\qquad
b_m=(1,x^m,x^{2m},x^{3m}),
\]
\[
M_m=\frac{h_m}{1-A_m}\,a_mb_m^{\mathsf T}.
\tag{40}
\]
Normalized complex Gaussian integration of the four-slot coherent kernel is exactly
\[
(1-A_m)\int_{\mathbb C}\frac{d^2z}{\pi}
e^{-(1-A_m)|z|^2}
e^{\sqrt{h_m}z\,a_m\cdot\overline u
+\sqrt{h_m}\overline z\,b_m\cdot v}
=e^{\overline u\cdot M_mv}.
\tag{41}
\]
As an operator on ordinary four-mode Bargmann Fock space, this is the second quantization \(\Gamma(M_m)\). Its one nonzero singular value is
\[
q_m=\frac{|h_m|}{|1-A_m|}\|a_m\|\,\|b_m\|,
\]
and
\[
\|\Gamma(M_m)\|_1=(1-q_m)^{-1}\qquad(q_m<1).
\tag{42}
\]
The physical source gives a uniform strict \(q_m<1\) for sufficiently small \(\delta\), with a geometric envelope in \(m\). At the root, the first-mode estimate is again \(q_1^2\le125/126\). The second mode has a fixed margin from \(\Re h_2<0\). For \(m\ge3\), the established \(|1-A_m|>11/20\) and \(tr^{-3}<251/1000\) give
\[
q_m\le\frac{28160}{825}\left(\frac{251}{1000}\right)^m,
\]
whose largest value is below \(3/5\). Consequently
\[
\boxed{
\left\|\bigotimes_{m\ge1}\Gamma(M_m)\right\|_1
=\prod_{m\ge1}(1-q_m)^{-1}\le C_t.
}
\tag{43}
\]
This is a completed full-source coherent-operator norm. It permits arbitrary bounded contractions after the operator in (43) has actually been obtained.

It does not identify the original rank wall with such a contraction. The [actual four-wall completion](native-hardy-resolvent.md), equations (11)–(14), retains four Schur walls on one cyclic trace and gives the exact four-gauge Gaussian completion. Its one-mode transfer matrix is
\[
B_m=x^mS+g_mJ,
\tag{44}
\]
where \(S\) is the cyclic four-slot permutation and \(J\) is the all-ones matrix. Its common-slot eigenvalue is \(x^m+4g_m\). For \(m=1\), its real part is \(4\Re g_1>4\) on the physical family. Thus its unmodified second quantization is not trace class. Equations (40)–(43) require an actual transformed wall or content multiplier before they can represent (44). The explicit unbounded reflected wall (28), (36) shows why contractivity cannot simply be carried through a Gaussian reflection.

## Remaining operator

The actual weighted four-step operator in (4) is the common interface with the contact-resolvent route. Its signed canonical trace and evaluated determinant reference are insufficient for the positive norm (5). The exact single-rank bound (8)–(12) now states precisely what a trace-norm completion of that same operator would imply for the original observable.

The alternative reflection (30a) retains the actual residual \(U_N=I_N-A/D_N\), the original rank, and its entire stable subtraction in one complete physical source series. It leaves the unbounded Laguerre wall multiplier rather than an orthogonal projection. Its fixed dual Gaussian margin is therefore not a proof of a bounded original wall. Neither the correlated norm in (5) nor the reflected residual contribution in (30a) has a zero quadratic bound. No original slice rate, coefficient-window theorem, or entropy conclusion follows from the present bridges alone.
