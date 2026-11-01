# Fully contracted caloron channel

## Result

The three-contraction term of the cubic $SU(3)$ probe has an explicit expression in the actual Harrington–Shepard scalar Green function. The color algebra reduces to five scalar functions at zero external spatial separation. All twenty-four fermionic coordinates are saturated by the quartic action, using the coefficients already obtained in [caloron-lifting.md](caloron-lifting.md) and [caloron-orientation.md](caloron-orientation.md).

The thermal normalization subtraction is explicit in equation (5) below. In the physical Euclidean region its color bracket is nonpositive, and the first small-size correction is strictly nonzero away from the insertion cores. The center integral of this isolated correction is infrared divergent. The other three Wick/profile terms, infrared completion, nonzero-mode measure, and the prescribed complex continuation are still required. No nonzero complete correlator correction or polynomial bounce bound is claimed.

The subsequent [complete Wick-pole calculation](caloron-wick-pole.md) resolves the highest pole of the full leading insertion on the paired axis: the no-contraction term contributes a nonzero $\Pi^{-10}$ coefficient, above the maximal orders of the other channels. Thus the contracted channel's divisor is not the highest pole of that full insertion. The integrated cycle and screened correlator remain unevaluated.

## Color reduction

Use $T^a=\lambda^a/2$ with the standard Gell-Mann matrices and $\operatorname{tr}(T^aT^b)=\delta^{ab}/2$. The embedding in the upper $2\times2$ block decomposes the adjoint scalar kernel into a triplet $A$, a real four-dimensional doublet block, and a singlet $C$. The singlet is the commutant direction $T^8$ and has the free periodic kernel.

Write the fundamental doublet kernel as $B=b_0\mathbf1+i b_j\sigma_j$ and define its algebraic quaternion reverse $\widetilde B=b_0\mathbf1-i b_j\sigma_j$. The real doublet block in the ordered generators $4,5,6,7$ is

\[
D(B)=
\begin{pmatrix}
b_0&b_3&b_2&b_1\\
-b_3&b_0&-b_1&b_2\\
-b_2&b_1&b_0&-b_3\\
-b_1&-b_2&b_3&b_0
\end{pmatrix}.
\]

Put $q^2=b_0^2+b_1^2+b_2^2+b_3^2$ and $R_{ij}(B)=\frac12\operatorname{tr}(\sigma_iB\sigma_j\widetilde B)$. Direct contraction of the symmetric $SU(3)$ tensor gives

\[
\boxed{
\mathcal C_3(A,B,C)
=d^{abc}d^{def}\Delta_{ad}\Delta_{be}\Delta_{cf}
=\frac{C^3}{3}+C\operatorname{tr}(AA^T)+Cq^2
+3\sum_{ij}A_{ij}R_{ij}(B).
}
\tag{1}
\]

The four terms arise respectively from the singlet triple, two triplets and one singlet, two doublets and one singlet, and one triplet and two doublets. For example $d_{ij8}=\delta_{ij}/\sqrt3$, $d_{\alpha\beta8}=-\delta_{\alpha\beta}/(2\sqrt3)$, and $d_{888}=-1/\sqrt3$. The accompanying script verifies (1) using all fifty-eight nonzero entries of $d^{abc}=2\operatorname{tr}(\{T^a,T^b\}T^c)$.

At equal external spatial position, rotate the common displacement from the caloron center to $r e_3$. The kernels then have the form

\[
A=\begin{pmatrix}u&v&0\\-v&u&0\\0&0&w\end{pmatrix},
\qquad B=b_0\mathbf1+i b_3\sigma_3,
\]

and (1) becomes

\[
\begin{aligned}
\mathcal C_3={}&\frac{C^3}{3}
+C\left[2(u^2+v^2)+w^2+b_0^2+b_3^2\right]\\
&+6u(b_0^2-b_3^2)+12v b_0b_3
+3w(b_0^2+b_3^2).
\end{aligned}
\tag{2}
\]

The free value is $\mathcal C_3(C\mathbf1,C\mathbf1,C)=40C^3/3$, consistent with $d^{abc}d^{abc}=40/3$. Transposes and quaternion reversal in these formulas are algebraic operations. They must not be replaced by complex conjugation of the continued insertion time.

## Fermion saturation and subtraction

Let $O_+=\kappa_3d^{abc}Z^aZ^bZ^c$, $O_-=\kappa_3d^{abc}(Z^\dagger)^a(Z^\dagger)^b(Z^\dagger)^c$ in the field convention where scalar components have covariance $\delta^{ab}\Delta$. Thus $\kappa_3=\nu_3/4$ when $Z=Z^aT^a$ and the same field convention is used in the problem's operator.

With $S_4=a_c\mathcal K+a_\nu\mathcal E$ as in the orientation note, the complete fermion integral with no external scalar profiles is

\[
\mathcal W_F=
\left(1\,474\,560\,a_c^4\right)
\left(12a_\nu^2\right)
=17\,694\,720\,a_c^4a_\nu^2.
\tag{3}
\]

The chosen Berezin orientation is the one used in those notes; collective-coordinate Jacobians are separate. The three scalar contractions give the factor $3!=6$, so their numerator is

\[
\mathscr I_3(x,y)=6\kappa_3^2\mathcal W_F\mathcal C_3(A,B,C).
\tag{4}
\]

At the same leading Gaussian accuracy, $G_{+-,0}=6\kappa_3^2(40/3)C^3$. Assigning the partition-function subtraction to this channel gives the explicit normalized bracket

\[
\boxed{
\mathscr I_{3,\mathrm{sub}}(x,y)
=6\kappa_3^2\mathcal W_F
\left[\mathcal C_3(A,B,C)-\frac{40}{3}C^3\right].
}
\tag{5}
\]

The other three scalar Wick/profile terms are then added without another copy of this subtraction. The Hermitian observable also requires its conjugate charged ordering and the anti-caloron sector. In unrescaled conventions with scalar propagator $g_{\rm YM}^2\Delta$, (4)–(5) carry an additional factor $g_{\rm YM}^6$, with the operator normalization converted consistently.

## Exact periodic kernel

The required scalar propagators on the HS background, followed by periodic thermalization, are given in [Korthals Altes–Sastre, 1406.6911v2, equations (12) and (25)–(33)](https://arxiv.org/pdf/1406.6911). The following reduction evaluates their numerators and the regular triplet term in the equal-spatial-position geometry. It is not an image approximation to an isolated BPST instanton.

Let $t_x,t_y$ be the two Euclidean times relative to the center, $\tau=t_x-t_y$, and

\[
\begin{aligned}
s_t&=\frac{\pi\sinh(2\pi r/\beta)}
{\beta r[\cosh(2\pi r/\beta)-\cos(2\pi t/\beta)]},\\
p_t&=\frac{\pi\sin(2\pi t/\beta)}
{\beta[\cosh(2\pi r/\beta)-\cos(2\pi t/\beta)]},\\
\Pi_t&=1+\rho^2s_t,\qquad
S=s_x+s_y,\qquad P=p_x-p_y,\qquad
\delta_k=\tau-k\beta.
\end{aligned}
\tag{6}
\]

The quaternion numerator for the $k$th image is $a_k+i b_k\sigma_3$, where

\[
a_k=1+\rho^2\frac{2r^2S-\delta_kP}{\delta_k^2+4r^2},
\qquad
b_k=\rho^2r\frac{\delta_kS+2P}{\delta_k^2+4r^2}.
\tag{7}
\]

The five functions entering (2) are

\[
(b_0,b_3)=\frac1{4\pi^2\sqrt{\Pi_x\Pi_y}}
\sum_{k\in\mathbb Z}\frac{(a_k,b_k)}{\delta_k^2},
\tag{8}
\]

\[
\begin{aligned}
u&=\frac1{4\pi^2\Pi_x\Pi_y}
\sum_k\frac{a_k^2-b_k^2}{\delta_k^2},\\
v&=\frac1{4\pi^2\Pi_x\Pi_y}
\sum_k\frac{2a_kb_k}{\delta_k^2},\\
w&=\frac1{4\pi^2\Pi_x\Pi_y}
\left[\sum_k\frac{a_k^2+b_k^2}{\delta_k^2}+\mathscr R\right],\\
C&=\frac1{4\pi^2}\sum_k\frac1{\delta_k^2}
=\frac1{4\beta^2\sin^2(\pi\tau/\beta)}.
\end{aligned}
\tag{9}
\]

All image sums are completed separately before applying the cubic expression (2). A single image sum of a cubic product would omit cross-image contractions.

The regular longitudinal contribution is

\[
\begin{aligned}
\mathscr R
&=8\rho^4r^2s_xs_y
\sum_{d\ne0}\frac1{(d^2\beta^2+4r^2)^2}\\
&=\rho^4s_xs_y
\left[
\frac\pi{2\beta r}\coth\frac{2\pi r}{\beta}
+\frac{\pi^2}{\beta^2}\operatorname{csch}^2\frac{2\pi r}{\beta}
-\frac1{2r^2}
\right].
\end{aligned}
\tag{10}
\]

For this reduction the chain convolution at time $t$ is $2s_t/(d^2\beta^2+4r^2)$. The part of the inverse scalar ADHM operator involving the source's additional $h$-kernel vanishes after periodic thermalization: its remaining sequence is odd and absolutely summable, hence has zero row sum. This justifies retaining only (10), which affects the longitudinal triplet component. Continuous limits are used at $r=0$; apparent negative powers of $r$ in the closed expression cancel.

## Physical Euclidean sign

For real separated Euclidean insertions, $C>0$. The covariant heat kernel has a Brownian-bridge representation as the free heat kernel times an average of unitary parallel transports. Taking the operator norm and then integrating proper time gives

\[
\|A\|_{\rm op}\leq C,\qquad
\|B\|_{\rm op}\leq C.
\tag{11}
\]

This is the usual domination of a connection Laplacian by the scalar Laplacian; a general treatment is [Güneysu, arXiv:1801.01335](https://arxiv.org/abs/1801.01335). Here the representation applies directly to the unitary fundamental and adjoint connections on the complete cylinder. It concerns the scalar Gaussian kernel, not the full interacting Gibbs state.

Since $B\widetilde B=q^2\mathbf1$ and $R(B)R(B)^T=q^4\mathbf1$, equation (1) implies

\[
\begin{aligned}
\mathcal C_3
&\leq \frac{C^3}{3}+3C^3+Cq^2+9Cq^2\\
&\leq\frac{40}{3}C^3.
\end{aligned}
\tag{12}
\]

Thus the color bracket in (5) is nonpositive on the real Euclidean segment. It is strictly negative wherever the fundamental kernel is a strict contraction; the small-size calculation below establishes a nonzero defect directly on compact sets away from the core. None of these inequalities continues as a positive-norm bound to the specified second sheet.

## Small-size coefficient and infrared limit

Put $G_\beta(v)=s_v/(4\pi^2)$ for the free periodic scalar kernel from a center to an insertion. Expanding (7)–(9) at fixed separated configurations away from insertion cores gives

\[
\delta b_0=-\frac{\rho^2s_xs_y}{8\pi^2}+O(\rho^4),
\qquad
\operatorname{tr}\delta A=6\delta b_0+O(\rho^4),
\tag{13}
\]

while the regular term (10) begins at $\rho^4$. The linearization of the exact $SU(3)$ color identity is $\delta\mathcal C_3=5C^2\operatorname{tr}_{\rm adj}\delta\Delta$, and $\operatorname{tr}_{\rm adj}\delta\Delta=10\delta b_0$. Therefore

\[
\boxed{
\mathcal C_3-\frac{40}{3}C^3
=-100\pi^2\rho^2C^2
G_\beta(x-a)G_\beta(y-a)+O(\rho^4).
}
\tag{14}
\]

The estimate is not uniform through neighborhoods of size $\rho$ around the insertions. Its coefficient is negative and nonzero at real separated configurations. This agrees with the general color linearization $3C^2(N^2-4)\operatorname{tr}_{\rm adj}\delta\Delta/N$ and the embedded-triplet/doublet trace coefficient $-4\pi^2\rho^2(2N-1)G_\beta(x-a)G_\beta(y-a)$.

At large spatial center distance, $G_\beta(v)\sim1/(4\pi\beta r)$. Hence the coefficient in (14) behaves as $r^{-2}$, whose spatial integral grows linearly with an infrared cutoff. This rules out treating the displayed small-size coefficient as an already integrable correction. The remaining Wick/profile terms or an infrared resummation must be incorporated before assigning a finite integrated answer. The actual thermal kernel formulas retain the chosen time dependence; replacing their integrated continuation by a KMS image would still change the branch prescription.

The symbolic color reduction and a numerical evaluation of the exact image formulas are provided in [caloron-contracted.py](caloron-contracted.py). The latter uses analytically summed free tails and truncated convergent corrections; it checks the new formula and coefficient, rather than proving an integrated or rank-uniform estimate.

## Spatial-axis divisor

The exact kernels also identify a surviving divisor of this actual contracted numerator. Put the spatial center on the insertion axis, $r=0$, and place its temporal coordinate halfway between the two insertions. With the second insertion at zero, this means $a_0=\tau/2$ and $t_x=-t_y=\tau/2$. Define

\[
a=\frac{\pi\tau}{2\beta},\qquad
c=\cos(2a),\qquad
\chi=\frac{\pi\rho}{\beta},\qquad
\Pi=1+\chi^2\csc^2a,\qquad
q=-2\chi^2\cot a.
\tag{15}
\]

The regular term (10) vanishes in this limit. Each fundamental numerator becomes $a_k=1+(\beta q/\pi)/\delta_k$, while $b_k=0$. The sums obey

\[
\frac{\sum_k\delta_k^{-3}}{\sum_k\delta_k^{-2}}
=\frac\pi\beta\cot(2a),\qquad
\frac{\sum_k\delta_k^{-4}}{\sum_k\delta_k^{-2}}
=\frac{\pi^2}{\beta^2}\left[\cot^2(2a)+\frac13\right].
\]

Therefore $B=B_s\mathbf1_2$ and $A=A_s\mathbf1_3$ exactly, with

\[
B_s=\frac{C[1+q\cot(2a)]}{\Pi},
\qquad
A_s=\frac{C\{[1+q\cot(2a)]^2+q^2/3\}}{\Pi^2}.
\tag{16}
\]

These are continued algebraically. No conjugation of complex $\tau$ enters their derivation or the color contraction.

On the paired profile divisor $\Pi=0$,

\[
\chi^2=-\sin^2a=\frac{c-1}{2},\qquad q=\sin(2a),
\]

so the leading coefficients are

\[
B_s=\frac{C(1+c)}{\Pi}+O(1),\qquad
A_s=\frac{2C(1+c)(2+c)}{3\Pi^2}+O(\Pi^{-1}).
\tag{17}
\]

Using $\mathcal C_3=C^3/3+3CA_s^2+CB_s^2+9A_sB_s^2$ gives

\[
\boxed{
\mathcal C_3-\frac{40}{3}C^3
=\frac{2C^3}{3\Pi^4}
(1+c)^2(2+c)(13+11c)+O(\Pi^{-3}).
}
\tag{18}
\]

Thus the partition subtraction does not remove this pole. At the prescribed endpoint $\tau_b=\beta(-1+i)/2$,

\[
c=i\sinh(\pi/2),\qquad
C=\frac1{4\beta^2\cosh^2(\pi/2)},
\]

and every factor in the displayed coefficient is nonzero. The Grassmann factor (3) is also nonzero on this divisor there: $\chi^2=(c-1)/2\ne0$ and $a_\nu=\pi^4c/[g_{\rm YM}^2\beta^2(c-1)]\ne0$. Hence the pole survives both the complete fermion saturation of this channel and its normalization subtraction.

This is a statement about an explicit complexified collective-coordinate slice of the fully contracted channel. At complex $\tau$, its midpoint center is complex as well. The spatial-axis slice has zero measure by itself, and the local divisor coefficient does not compute a contour residue or an integrated amplitude. The other Wick/profile terms, the full measure, and the inherited multidimensional integration cycle can still change or cancel the contribution. Equation (18) connects the actual numerator to the candidate divisor discussed in [caloron-insertion.md](caloron-insertion.md); it does not establish a singularity of the finite-rank correlator or an endpoint growth estimate.
