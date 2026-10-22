# Two-center antipodal contact

This note evaluates an entire unequal-size family of the positive rational contact integral arising from the even-depth antipodal row collision. The normalization is the original relative-root measure: one root is fixed and every remaining real coordinate carries $dx/(2\pi)$. The result is an exact contact constant; it does not estimate the remaining elliptic multiplier or the complete signed Abel tail.

## Result

For real $x$, define

$$
P_b(y)=\prod_{j<k}\frac{(y_j-y_k)^2}{1+(y_j-y_k)^2},\qquad
w_x(y)=\frac1{(y^2+1/4)((y-x)^2+1/4)},
$$

$$
I_b(x)=\int_{\mathbb R^b}P_b(y)\prod_{j=1}^b w_x(y_j)\frac{dy_j}{2\pi},\qquad I_0(x)=1.
\tag{1}
$$

Then, for every integer $b\ge0$,

$$
\boxed{
I_b(x)=\frac{\binom{2b}{b}}{b!\prod_{j=1}^b(x^2+j^2)}.
}
\tag{2}
$$

Consequently the two-center contact constant is

$$
Z_{2b}=\int_{\mathbb R}\frac{x^2}{1+x^2}I_b(x)\frac{dx}{2\pi}
=\boxed{
\frac{\binom{2b}{b}}{(b!)^3}\,
\frac{b}{b+1}
\left[\frac{3b}{2(2b-1)}-H_{2b-1}+H_{b-1}\right]
},\qquad b\ge1.
\tag{3}
$$

Here $H_0=0$. In particular,

| $b$ | $Z_{2b}$ |
| --- | --- |
| 1 | $1/2$ |
| 2 | $1/12$ |
| 3 | $7/864$ |
| 4 | $41/103680$ |
| 5 | $221/20736000$ |
| 6 | $2263/13063680000$ |

The asymptotic is

$$
\boxed{
Z_{2b}\sim
\left(\frac34-\log2\right)
\frac{4^b}{\sqrt{\pi b}\,(b!)^3}.
}
\tag{4}
$$

More precisely, the multiplier of \(\binom{2b}{b}/(b!)^3\) decreases from \(1/4\) to \(3/4-\log2\). Indeed, it is the positive integral

$$
\kappa_b=\int_{\mathbb R}\frac{x^2}{1+x^2}
\prod_{j=1}^b\left(1+\frac{x^2}{j^2}\right)^{-1}\frac{dx}{2\pi}.
$$

The integrand decreases with \(b\), and the \(b=1\) integrand is integrable. Thus the two constants give a uniform sandwich for every \(b\ge1\). For \(b\ge2\), the upper constant can be sharpened to \(\kappa_2=1/9\).

Thus the agreement of $Z_{11},Z_{12},Z_{22}$ with inverse rectangular hook products does not extend to $Z_{23}$: the latter is $7/864$, whereas that proposed hook formula gives $1/144$.

## Cauchy determinant reduction

The elementary Cauchy determinant gives

$$
P_b(y)=\det_{j,k}\frac1{1+i(y_j-y_k)}.
\tag{5}
$$

Represent each entry by its Laplace integral on $t\ge0$. Applying the determinant integration identity first to the $t$'s and then to the $y$'s gives

$$
I_b(x)=\int_{[0,\infty)^b}
e^{-\sum_jt_j}\det_{j,k}\widehat w_x(t_j-t_k)\,d^bt,
\qquad
\widehat w_x(t)=\int_{\mathbb R}e^{iyt}w_x(y)\frac{dy}{2\pi}.
\tag{6}
$$

The two determinant-integration factorials cancel. Shifting $y\mapsto y+x/2$ removes a phase from the determinant. The resulting real, even covariance is

$$
W_x(t)=\frac{2e^{-|t|/2}}{1+x^2}
\left[\cos\frac{x|t|}{2}+\frac1x\sin\frac{x|t|}{2}\right],
\tag{7}
$$

with its continuous value at $x=0$. On $L^2(0,\infty;dt)$, let

$$
T_x(t,s)=e^{-(t+s)/2}W_x(t-s).
$$

It is positive and trace class: the Fourier representation is a positive Gram representation, and its trace is $W_x(0)\int_0^\infty e^{-t}dt=2/(1+x^2)$. Equation (6) is therefore the Fredholm expansion

$$
D_x(z):=\det(1+zT_x)
=\sum_{b\ge0}\frac{I_b(x)}{b!}z^b.
\tag{8}
$$

## Green operator and boundary determinant

Put $D=d/dt$, $c=(1+x^2)/4$, and

$$
L_x=D^4-\frac{1-x^2}{2}D^2+c^2,\qquad
Q_x(D)=D^2-D+c.
\tag{9}
$$

The centered Fourier weight is the reciprocal of

$$
\big((y+x/2)^2+1/4\big)\big((y-x/2)^2+1/4\big)
=y^4+\frac{1-x^2}{2}y^2+c^2.
$$

It follows directly that $L_xW_x=\delta_0$ on the real line. Restriction to the positive half-line gives the inverse of $L_x$ with the two left boundary conditions

$$
Q_x(D)f(0)=0,\qquad DQ_x(D)f(0)=0,
\tag{10}
$$

and decay at infinity. Indeed, on the negative half-line the continuation is a combination of the two decaying modes with exponents $(1\pm ix)/2$, precisely the roots of $Q_x$. Thus

$$
T_x=e^{-t/2}L_x^{-1}e^{-t/2}.
\tag{11}
$$

For $x\ne0$, put $r_\pm=(-1\pm ix)/2$. Let $\psi_\pm(t,z)$ be the solutions of

$$
(L_x+ze^{-t})\psi=0,\qquad
\psi_\pm(t,z)\sim e^{r_\pm t}\quad(t\to\infty).
\tag{12}
$$

The normalization includes all derivatives, or equivalently the convergent Frobenius series below. Form the two-by-two boundary matrix

$$
E_x(z)=
\begin{pmatrix}
Q_x\psi_+(0,z)&Q_x\psi_-(0,z)\\
DQ_x\psi_+(0,z)&DQ_x\psi_-(0,z)
\end{pmatrix}.
$$

Then

$$
D_x(z)=\frac{\det E_x(z)}{\det E_x(0)},\qquad
\det E_x(0)=-ix(1+x^2).
\tag{13}
$$

Here is a normalization-sensitive justification of (13). First restrict the kernel to $[0,R]$, impose at $R$ the two free right boundary conditions with polynomial $D^2+D+c$, and normalize the right solution basis to the free decaying modes at $R$. Write the fourth-order equation as a companion first-order system, with propagator $\Phi_z(t,s)$, right solution matrix $F_z(t)$, and left boundary matrix $B_L$. The coefficient matrix has derivative $-e^{-t}e_4e_1^{\mathsf T}$. Backward variation from $R$ gives

$$
\partial_z(B_LF_z(0))
=\int_0^R B_L\Phi_z(0,s)e_4\,e^{-s}e_1^{\mathsf T}F_z(s)\,ds.
\tag{14}
$$

Solving the inhomogeneous equation with these two boundary conditions shows that the diagonal Green kernel is

$$
G_z(s,s)=e_1^{\mathsf T}F_z(s)
(B_LF_z(0))^{-1}B_L\Phi_z(0,s)e_4.
\tag{15}
$$

The other, backward-Volterra part of the Green kernel contributes zero on the diagonal because $e_1^{\mathsf T}e_4=0$. Taking the matrix trace in (14) gives

$$
\partial_z\log\det(B_LF_z(0))
=\int_0^R e^{-s}G_z(s,s)\,ds
=\partial_z\log\det(1+zT_{x,R}).
\tag{16}
$$

The last equality is the elementary Fredholm derivative and the resolvent identity for $L_x+ze^{-t}$. The two normalized determinants agree at $z=0$, so they agree near zero and then as entire functions. As $R\to\infty$, the positive kernel compression converges in trace norm; its tail trace is $2e^{-R}/(1+x^2)$. Backward variation with the integrable potential $e^{-t}$ also converges to the normalized solutions in (12). This proves (13), with no unspecified determinant prefactor.

## Exact boundary series

Substitution in (12) gives

$$
\psi_\pm(t,z)=e^{r_\pm t}
\sum_{n\ge0}
\frac{(-ze^{-t})^n}
{n!(2)_n(1\mp ix)_n(2\mp ix)_n}.
\tag{17}
$$

For example, the four factors of $L_x$ evaluated on $e^{(r_+-n)t}$ give $n(n+1)(n-ix)(n+1-ix)$, which proves the recurrence including its sign. The series and its derivatives converge locally uniformly in $z$.

Write $\eta=ix$, $\vartheta=z\partial_z$, and

$$
f_\eta(z)=\sum_{n\ge0}\frac{(-z)^n}{(n!)^2(1-\eta)_n^2}.
$$

Applying the boundary operators to (17) yields

$$
U_+=(1-\eta)f_\eta,\quad
U_-=(1+\eta)f_{-\eta},\qquad
V_\pm=(r_\pm-\vartheta)U_\pm.
\tag{18}
$$

Equations (13) and (18) therefore give

$$
D_x(z)=f_\eta f_{-\eta}
+\frac1\eta\big(f_\eta\vartheta f_{-\eta}
-f_{-\eta}\vartheta f_\eta\big).
\tag{19}
$$

The apparent singularity at $\eta=0$ is removable. For $n\ge0$, its coefficient is

$$
d_n=(-1)^n\sum_{k=0}^n
\frac{1+(n-2k)/\eta}
{(k!)^2((n-k)!)^2(1-\eta)_k^2(1+\eta)_{n-k}^2}.
\tag{20}
$$

The terminating very-well-poised Rogers–Dougall sum is

$$
{}_5F_4\!\left[
\begin{matrix}a,1+a/2,b,c,-n\\
a/2,1+a-b,1+a-c,1+a+n\end{matrix};1\right]
=\frac{(1+a)_n(1+a-b-c)_n}
{(1+a-b)_n(1+a-c)_n}.
\tag{21}
$$

This is the terminating specialization of [DLMF 16.4.9](https://dlmf.nist.gov/16.4#E9). To apply it without a parameter ambiguity, set

$$
a=-n-\eta,\qquad b=a,\qquad c=-n.
$$

After factoring $(-1)^n(1+n/\eta)/[(n!)^2(1+\eta)_n^2]$ out of (20), the remaining summand is exactly

$$
\frac{a+2k}{a}\,
\frac{(-n)_k^2(-n-\eta)_k^2}
{(k!)^2(1-\eta)_k^2}.
$$

Its sum is $(-1)^n(\eta)_n(n+1)_n/[n!(1-\eta)_n]$. Using $(1+n/\eta)(\eta)_n=(1+\eta)_n$ now gives

$$
d_n=\frac{(2n)!}{(n!)^4(1-\eta)_n(1+\eta)_n}.
\tag{22}
$$

The identity holds at exceptional intermediate parameters by continuity. In particular, for every real $x$,

$$
D_x(z)={}_1F_4\!\left[
\begin{matrix}1/2\\1,1,1+ix,1-ix\end{matrix};4z\right].
\tag{23}
$$

Combining (8) and (22) proves (2).

## Relative-center integration

Let $R_b(x)=\prod_{j=1}^b(x^2+j^2)^{-1}$. The beta representation

$$
\frac{\Gamma(1+ix)}{\Gamma(b+1+ix)}
=\frac1{(b-1)!}\int_0^1t^{ix}(1-t)^{b-1}\,dt
$$

and Parseval in the variable $\log t$ give

$$
J_b:=\int_{\mathbb R}R_b(x)\frac{dx}{2\pi}
=\frac1{2b(2b-1)((b-1)!)^2}.
\tag{24}
$$

For the additional factor $1/(1+x^2)$, its Fourier transform is $e^{-|u|}/2$. Thus

$$
K_b:=\int_{\mathbb R}\frac{R_b(x)}{1+x^2}\frac{dx}{2\pi}
=\frac1{((b-1)!)^2}
\int_0^1\frac{(1-s)^{b-1}}s
\left[\int_0^s t(1-t)^{b-1}\,dt\right]ds.
\tag{25}
$$

The inner integral is

$$
\frac1{b(b+1)}-\frac{(1-s)^b}{b}
+\frac{(1-s)^{b+1}}{b+1}.
$$

After setting $v=1-s$, the finite geometric sum gives

$$
K_b=\frac{H_{2b-1}-H_{b-1}-1/2}
{b(b+1)((b-1)!)^2}.
\tag{26}
$$

Finally $Z_{2b}=\binom{2b}{b}(J_b-K_b)/b!$, which is (3). The harmonic difference tends to $\log2$, proving (4). Positivity follows already from the original integral; the harmonic bracket has not been used to infer a cancellation-free physical lower bound.

## Scope

The general contact integral is

$$
Z_{ab}=\int_{\mathbb R^{a+b-1}}P_a(x)P_b(y)
\prod_{i=1}^a\prod_{j=1}^b
\frac1{(x_i-y_j)^2+1/4}
\prod_{i=2}^a\frac{dx_i}{2\pi}\prod_{j=1}^b\frac{dy_j}{2\pi},
\qquad x_1=0.
$$

This note proves the $a=2$ family, and hence $b=2$ by anchor symmetry. It also supplies the full conditional profile (2), which can be paired with a nonconstant function of the relative center. The complete physical coefficient still contains the same-phase and opposite-phase elliptic factors, the original Fourier mark, and any remaining root interaction. Those factors are not replaced by the positive rational model here. No all-$a,b$ formula or bound on the full coupled Abel tail is claimed.

The companion [calculation](two_center_contact.py) retains the finite ordered-time determinant computation and the exact low-size residue checks used to discover and verify the formulas.
