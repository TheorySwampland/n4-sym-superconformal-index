# Signed dual-wall evolution and a physical transfer obstruction

Date: 2026-10-28. Eleventh analytic batch. Status: evaluated complete signed wall difference on a recorded physical amplitude family, with an exact interpolation profile. The small-radius unstable quarter-root wall difference remains unresolved.

The complete width-minus-row current can have strictly positive quadratic pressure even when the ordinary dual reference has zero pressure. This follows on an actual \(q=rp\) physical family from the already recorded pointwise full-index amplitude. Both walls, their multipliers, all diagram tails, the accumulating endpoint, and the determinant return are retained.

For the exact affine interpolation from the dual reference to the original index, a coefficient of size \(e^{-cN^2}\) in front of the full wall difference has evaluated added-one pressure \(\max\{\mathscr P_s-c,0\}\). Thus a radius-uniform subquadratic wall-removal or relative evolution estimate is false. This is a complete signed-current obstruction, not an operator-norm or selected-residue lower bound.

The witness uses the inherited sufficiently-large-even-\(s\) regime, at a fixed transverse radius \(t_s\) that can be close to one. It gives no bound or obstruction at \(t=1/4\) or \(2/9\), and no new microcanonical equality density.

## Complete difference and source

The [unit entry](../ENTRY.md) and [tenth continuation](../output/tenth-continuation.md) were reread in full. Keep the physical involution and both completed traces from [baxter-return-contour.md](baxter-return-contour.md):

\[
(x^{\mathrm d},u^{\mathrm d},v^{\mathrm d},p^{\mathrm d},q^{\mathrm d})
=(p,xu/p,xv/p,x,q),
\qquad q=xuv/p.
\tag{1}
\]

On the one dual Macdonald space with parameters \((x,p)\), let

\[
J_m=(x/p)^m
\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\]

The width and row insertions are

\[
\begin{aligned}
\mathscr W_NP_\mu
&=\mathbf1_{\{\mu_1\le N\}}\,
d_{x^{-N},\mu}(x,p)P_\mu,\\
\mathscr R_NP_\mu
&=\mathbf1_{\{\ell(\mu)\le N\}}\,
d_{p^N,\mu}(x,p)P_\mu.
\end{aligned}
\tag{2}
\]

Their complete signed difference is

\[
\boxed{
\mathcal D_N=
\operatorname{Tr}^{\mathrm{comp}}
\bigl((\mathscr W_N-\mathscr R_N)\Gamma_J\bigr).}
\tag{3}
\]

The completion is the difference of the two already convergent finite-wall traces. No unrestricted stable trace is inserted. With the exact original and dual SU/reference prefactors,

\[
\boxed{
I_N^{\mathrm o}=E_N+B_N,\qquad
E_N=\frac{F_N^{\mathrm o}}{F_N^{\mathrm d}}I_N^{\mathrm d},
\qquad
B_N=F_N^{\mathrm o}\mathcal D_N.}
\tag{4}
\]

Here \(B_N\) is a scalar completed current; it is not the earlier difference operator \(\mathscr B_N\).

Equation (3) retains the full finite-square difference and both infinite tails. In particular, the finite-square complement still uses the stable source diagonal \(a_{\mu^c}\), and hence its determinant-return correction. The endpoint and ordered corner representation is another exact representation of the same whole current, not a separate summand estimated below.

## Both source returns remain in an evolution

For clarity, there is an exact source-composition relation on each finite homogeneous degree for either wall. Let \(P_{\mathrm w}\) and \(P_{\mathrm r}\) be the width and row projections on the common dual Macdonald space, and write

\[
S_\epsilon(h)=P_\epsilon\Gamma_hP_\epsilon
\quad\text{on }\operatorname{im}P_\epsilon,
\qquad \epsilon\in\{\mathrm w,\mathrm r\}.
\]

Then

\[
S_\epsilon(hj)=S_\epsilon(h)S_\epsilon(j)
+\mathcal C_\epsilon(h,j),
\]
\[
\mathcal C_\epsilon(h,j)
=P_\epsilon\Gamma_h(1-P_\epsilon)\Gamma_jP_\epsilon.
\tag{5}
\]

If \(M_{\mathrm w}\) and \(M_{\mathrm r}\) denote the respective multipliers within the two wall spaces, the complete evolved difference is

\[
\begin{aligned}
\mathcal D_N(hj)={}&
\operatorname{Tr}\{M_{\mathrm w}S_{\mathrm w}(h)S_{\mathrm w}(j)
-M_{\mathrm r}S_{\mathrm r}(h)S_{\mathrm r}(j)\}\\
&+\operatorname{Tr}\{M_{\mathrm w}\mathcal C_{\mathrm w}(h,j)
-M_{\mathrm r}\mathcal C_{\mathrm r}(h,j)\}.
\end{aligned}
\tag{6}
\]

The two returns need not cancel: the projections and multipliers are different. Formula (6) is degreewise finite; an analytic source evolution must keep the physical completions of both sides. It is not a scalar closed differential estimate for \(\mathcal D_N\). The evaluated obstruction below concerns the full current (3), so it does not rely on bounding any of these terms separately.

## Ordinary dual estimate at any fixed radius

The ordinary dual estimate used in the tenth batch extends to every fixed \(0<t<1\) on

\[
x=r e^{2i\phi},\quad
u=p_0e^{-i\phi+i\psi},\quad
v=p_0e^{-i\phi-i\psi},\quad
p=p_0,\quad q=rp_0,\quad |p_0|=t.
\tag{7}
\]

Indeed, the coercivity inequality in the companion is independent of \(t\). Its complete positive-real budget is still

\[
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m^{\mathrm d}-1)]_+}{m}
\le C_t\delta,\qquad
C_t=\frac{t^2}{(1-t)^2(1-t^2)},\quad \delta=-\log r,
\tag{8}
\]

and its full mode tail and SU subtraction cost \(O_t(\delta^{-1})\). These constants are finite for every fixed \(t<1\). The same Haar regularization therefore gives

\[
\log|I_N^{\mathrm d}|
\le C_t\delta N^2
+O_t\!\left(N\log(N/\delta)+\delta^{-1}\right).
\tag{9}
\]

No limit uniform in \(t\uparrow1\) is asserted. Fixing \(t\) before the rank limit and choosing

\[
\delta_N=\frac1{\log(N+e)}
\tag{10}
\]

proves zero added-one pressure for the complete ordinary dual index. The two prefactors in (4) have two-sided logarithmic bounds \(O_t(1+\delta_N^{-1})\), by the same complete product estimates. Hence

\[
1+|E_N|\le e^{o(N^2)}
\tag{11}
\]

on every fixed member of (7).

## Physical full-wall witness

Use exactly the recorded amplitude family from [finite-density-signed-current.md, equations (11)–(16)](finite-density-signed-current.md). Choose one fixed sufficiently large even integer \(s\) in the inherited pointwise theorem's range, and put

\[
d=3s-1,\qquad
\beta_s=\frac{\pi}{\sqrt{(s+1)(3s-1)}},\qquad
k=\frac{3s-2}{2},
\]
\[
\zeta=\exp\left[-\frac{2\pi i(s-1)}d\right],\qquad
p_s=e^{-\beta_s+i\pi/d},\qquad
t_s=|p_s|<1.
\tag{12}
\]

The actual physical family is

\[
\boxed{
x_N=\zeta e^{-\delta_N},\qquad
u=v=\zeta^kp_s,\qquad p=p_s,\qquad
q=e^{-\delta_N}p_s.}
\tag{13}
\]

Since \(2k+1=d\), this satisfies \(pq=xuv\). It also lies in (7): choose \(\psi=0\) and \(e^{-i\phi_s}=\zeta^k\), for which \(e^{2i\phi_s}=\zeta\).

The inherited input is a complete pointwise complex-amplitude theorem for the original SU index, used at its recorded evidence status. It is not a selected saddle or a coefficient lower bound. With \(s\) fixed sufficiently large, it gives

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|I_N^{\mathrm o}|
=\mathscr P_s,\qquad
\mathscr P_s=
\frac{\pi(s-1)^2(s+1)}
{2\sqrt{(s+1)(3s-1)}}>0.}
\tag{14}
\]

The cited record checks that the slow scalar regulator (10) satisfies the theorem's rank condition. That old proof is not rerun here, and no claim is made at smaller even \(s\) outside its stated onset.

The complete ordinary dual term on (13) obeys (11), by the fixed-\(t_s\) extension above. Subtracting it in the exact identity (4) yields the quantitative full-current result

\[
\boxed{
\frac{F_N^{\mathrm o}\mathcal D_N}{I_N^{\mathrm o}}
=1+O\!\left(e^{-(\mathscr P_s-o(1))N^2}\right),
\qquad
\lim_{N\to\infty}\frac1{N^2}\log|\mathcal D_N|
=\mathscr P_s.}
\tag{15}
\]

To see this, (14) gives
\(|I_N^{\mathrm o}|=e^{\mathscr P_sN^2+o(N^2)}\), whereas (11) gives
\(|E_N|\le e^{o(N^2)}\). Thus \(E_N/I_N^{\mathrm o}\) has the displayed exponential upper bound. The prefactor \(F_N^{\mathrm o}\) has only \(o(N^2)\) logarithmic size in either direction. In particular, the whole signed wall difference is nonzero for every sufficiently large rank.

Equation (15) evaluates the complete difference, including both tails and the return. It does not assign its positive rate to either individual wall tail, one corner, or one finite-square term.

## Exact affine wall evolution

Define the entire auxiliary family

\[
\boxed{
\mathcal J_N(\lambda)
=F_N^{\mathrm o}
\operatorname{Tr}^{\mathrm{comp}}
\left[\{\mathscr R_N+\lambda(\mathscr W_N-\mathscr R_N)\}
\Gamma_J\right]
=E_N+\lambda B_N.}
\tag{16}
\]

Its endpoints are the complete dual reference term at \(\lambda=0\) and the original index at \(\lambda=1\). This is an interpolation of the two complete wall insertions, not a new physical fugacity path or an Adams marker. Both completed traces make (16) well defined for every complex \(\lambda\).

For any fixed \(c\ge0\) and any sequence of phases \(\theta_N\), choose

\[
\lambda_N=e^{-cN^2+i\theta_N}.
\]

Then (11), (14), and (15) prove

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\bigl(1+|\mathcal J_N(\lambda_N)|\bigr)
=\max\{\mathscr P_s-c,0\},}
\tag{17}
\]

uniformly in \(\theta_N\).

If \(c<\mathscr P_s\), the term \(\lambda_NB_N\) has rate \(\mathscr P_s-c>0\), while \(E_N\) has upper rate zero. Their ratio has exponentially small modulus uniformly in the phase of \(\lambda_N\), so the two terms cannot cancel at the leading rate. If \(c\ge\mathscr P_s\), both terms have upper rate at most zero and the added one gives the matching lower bound zero. This includes the transition value \(c=\mathscr P_s\), without a nonvanishing assumption on the reference term.

Every fixed nonzero interpolation value consequently has pressure \(\mathscr P_s\), although the exact reference endpoint has zero pressure. The transition in added-one quadratic pressure occurs on a scale exponentially small in \(N^2\); no location of an actual zero of \(\mathcal J_N\) is asserted.

## Failed uniform transfer and remaining small-radius problem

The witness excludes a subquadratic comparison

\[
1+|\mathcal J_N(1)|
\le e^{o(N^2)}(1+|\mathcal J_N(0)|)
\tag{18}
\]

valid throughout the fixed-radius physical family (7). It also excludes an evolution estimate of the form

\[
|\partial_\lambda\mathcal J_N(\lambda)|
\le e^{o(N^2)}(1+|\mathcal J_N(\lambda)|)
\tag{19}
\]

uniformly on an interval containing \(\lambda=0\): there the derivative is \(B_N\), with rate \(\mathscr P_s>0\), while the right side has rate zero. A proposed cancellation-preserving evolution must therefore retain a quantitatively nontrivial full-wall forcing; a radius-independent claim that the return is always harmless cannot close the problem.

This obstruction is distinct from the companion's small-radius source-marker disk theorem. Here the source remains physical and unchanged, the complete original amplitude is the input, and only the full wall insertion is interpolated. The fixed radius is \(t_s\), subject to the inherited large-even-\(s\) restriction.

At \(t=1/4\) and \(2/9\), including the unstable quarter-root point, no quantitative signed bound for the full difference (3) is established here. The ordinary dual zero-pressure estimate, the exact two-wall source evolution (6), and the preceding small two-step kernel factor do not supply that bound. The periodic high-return problem and the fifth-root normal factor remain with their respective routes.

No positive trace norm, new row or width cutoff, numerical rank scan, independent review, report edit, or commit was used. The universal coefficient-window entropy proposition remains unresolved.
