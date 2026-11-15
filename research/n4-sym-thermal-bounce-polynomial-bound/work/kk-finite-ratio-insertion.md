# Protected insertion on a finite-ratio turning branch

## Result and scope

The completed probe kernel gives an explicit first-order deformation of the principal radial action when $k/\omega=-is$, $s>0$. Its fixed-temperature horizon residue cancels, and both resulting action integrals are elementary beta moments. Let $\Omega=\omega/r_0$, $r_0=\pi/\beta$, and

\[
C=\int_1^\infty\frac{du}{\sqrt{u^4-1}}
=\frac14B\!\left(\frac14,\frac12\right),
\qquad r_t=\left(\frac{s^2}{1+s^2}\right)^{1/4}.
\tag{1}
\]

On the positive-real turning branch, the first variation of the roundtrip principal action is

\[
\delta S_{\rm principal}
=\gamma\Omega A_2(s)+\gamma\Omega^3A_4(s),
\tag{2}
\]

\[
\boxed{\begin{aligned}
A_2(s)&=-\frac C{77}s^{-9/2}(1+s^2)^{3/4}
\left(24625+31705s^2+7465s^4\right),\\
A_4(s)&=12B\!\left(\frac{11}{4},\frac12\right)
s^{-3/2}(1+s^2)^{9/4}.
\end{aligned}}
\tag{3}
\]

In particular $A_2<0$ and $A_4>0$ for real $s>0$. These signs characterize a derivative of the action, not a finite-coupling damping conclusion.

The distinction between a principal action and the full connection is essential. At fixed nonzero $s$, $A_4$ supplies the leading $\gamma\Omega^3$ phase. The $A_2$ term is the direct two-derivative-symbol contribution at order $\gamma\Omega$. It is not by itself the complete coefficient of that frequency power in the connection: combining the quartic insertion with classical subprincipal and higher WKB terms can also contribute at order $\gamma\Omega$. Nor does (3) determine a Stokes multiplier.

For the core-normalized parameter $\Gamma=\gamma\Omega^4$, the contribution of these phase pieces has no positive frequency cost. If $|\Omega|\geq1$ and $\kappa=s|\Omega|^{2/3}\geq1$ denotes the momentum magnitude on the wall, then

\[
\boxed{
|\Omega^{-3}A_2(s)|\leq C_2\kappa,
\qquad
|\Omega^{-1}A_4(s)|\leq C_4\kappa^3.
}
\tag{4}
\]

The same polynomial type holds after any fixed number of logarithmic frequency derivatives, at fixed scaled momentum or at fixed physical momentum. This supplies an actual polynomial weight for the known phase variation. A bound of this type for the complete inherited connection remains a separate requirement.

## Completed principal symbol and temperature conversion

Use dimensionless radial coordinate $r=R/r_h$, $F=r^2-r^{-2}$, $w=r^{-4}$, and the completed radial coefficients from [kk-radial-normal-form.md](kk-radial-normal-form.md):

\[
\begin{aligned}
a&=-75w-165w^2+501w^3,\\
b&=75w+129w^2+27w^3,\\
c&=1014w^2-1720w^3.
\end{aligned}
\tag{5}
\]

The fourth-spatial-derivative term in that same operator is $-48\gamma w^2k^4/r^4$. Retaining both it and the full two-derivative symbol gives the radial covector

\[
p_r^2=\frac1{F^2}\left\{\widehat\omega^2-\widehat k^2f
+\gamma\left[
\widehat\omega^2(b-a)-\widehat k^2f(c-a)
+48F w^2\frac{\widehat k^4}{r^4}\right]\right\},
\quad f=1-w.
\tag{6}
\]

The mass, radial first-derivative removal, and remaining zeroth-order insertion are subprincipal relative to this symbol. Their omission in (6) is a definition of the principal-action calculation, not a claim that they vanish from the full response.

At fixed physical temperature, $r_h=r_0(1-15\gamma)+O(\gamma^2)$, so $\widehat\omega=\Omega(1+15\gamma)$ and $\widehat k=-is\widehat\omega$. Put

\[
h_s(r)=1+s^2f(r).
\]

Expanding the root of (6), with the branch transported from the exterior, gives

\[
\boxed{\begin{aligned}
p_r={}&\frac{\Omega\sqrt{h_s}}F\\
&+\frac{\gamma\Omega}{2F\sqrt{h_s}}
\left[30h_s+b-a+s^2f(c-a)\right]
+\frac{24\gamma\Omega^3s^4r^{-12}}{\sqrt{h_s}}
+O_{\rm formal}(\gamma^2).
\end{aligned}}
\tag{7}
\]

The classical turning point satisfies $h_s(r_t)=0$. Its first-order displacement does not contribute a boundary term to the action variation because the unperturbed integrand vanishes there. The integrands in the variation have only an integrable inverse-square-root singularity at $r_t$.

The temperature term in (7) must be retained. Its numerator factors exactly as

\[
\boxed{\begin{aligned}
30h_s+b-a+s^2f(c-a)
=(1-w)\big[&30+180w+474w^2\\
&+s^2(30+75w+1179w^2-2221w^3)\big].
\end{aligned}}
\tag{8}
\]

Since $F=r^2(1-w)$, the apparent horizon pole cancels. The quartic contribution has no horizon pole already. Thus there is no first-order horizon-loop residue from either displayed principal-action contribution at fixed temperature. At fixed horizon the cancellation would be lost; that is a different derivative.

## Beta reduction

The roundtrip action is twice the radial integral from the turning point to infinity on the inherited horizon detour. Equations (7)–(8) give

\[
\begin{aligned}
A_2={}&30(1+s^2)J_0+(180+75s^2)J_1\\
&+(474+1179s^2)J_2-2221s^2J_3,
\end{aligned}
\tag{9}
\]

\[
A_4=48s^4\int_{r_t}^\infty\frac{r^{-12}}{\sqrt{h_s(r)}}dr,
\qquad
J_n=\int_{r_t}^\infty\frac{r^{-2-4n}}{\sqrt{h_s(r)}}dr.
\tag{10}
\]

After the cancellation in (8), these integrands are regular at the horizon and may be integrated along the real interval above $r_t$. Since

\[
h_s=(1+s^2)(1-r_t^4/r^4),
\]

rescaling $r=r_tu$ and then setting $v=u^{-4}$ yields

\[
\boxed{
J_n=\frac14 B\!\left(n+\frac14,\frac12\right)
s^{-1/2-2n}(1+s^2)^{n-1/4}.}
\tag{11}
\]

For $n=0,1,2,3$, the beta constants divided by $C$ are $1,1/3,5/21,15/77$. Substituting these in (9) proves the first formula in (3). The power $r^{-12}$ in (10) gives $B(11/4,1/2)/4$ and proves the second. The exact factorization and reduction are reproduced by [kk-finite-ratio-insertion.py](kk-finite-ratio-insertion.py).

The endpoint behaviors are

\[
\begin{aligned}
A_2(s)&\sim-\frac{24625C}{77}s^{-9/2},&s&\downarrow0,\\
A_4(s)&\sim12B(11/4,1/2)s^{-3/2},&s&\downarrow0,\\
A_2(s)&\sim-\frac{7465C}{77}s,&s&\to\infty,\\
A_4(s)&\sim12B(11/4,1/2)s^3,&s&\to\infty.
\end{aligned}
\tag{12}
\]

These powers match the two different sources of the insertion. The large-$s$ quartic term costs three momentum powers. The small-$s$ expressions are large-momentum asymptotic contributions to a core connection and are not valid approximations at fixed small $\kappa$.

## Core-normalized polynomial weight

On the wall write $\rho=|\Omega|$ and $\kappa=s\rho^{2/3}$. The absolute values of the $\Gamma$ derivatives of (2) are controlled by

\[
\begin{aligned}
\rho^{-3}|A_2(s)|
&=\frac C{77}\kappa^{-9/2}(1+s^2)^{3/4}
\left(24625+31705s^2+7465s^4\right),\\
\rho^{-1}|A_4(s)|
&=12B(11/4,1/2)\kappa^{-3/2}(1+s^2)^{9/4}.
\end{aligned}
\tag{13}
\]

For $\rho\geq1$, one has $s\leq\kappa$. Bounding each bracket by a constant times its highest power of $1+s^2$ proves (4) for $\kappa\geq1$. At small $s$ the two expressions approach fixed multiples of $\kappa^{-9/2}$ and $\kappa^{-3/2}$, respectively. Their apparent positive powers of $\Omega$ before dividing by $\Gamma$ therefore do not obstruct the momentum tail.

The logarithmic derivative at fixed $\kappa$ acts on $s$ as $\rho\partial_\rho s=-2s/3$, and at fixed physical momentum as $\rho\partial_\rho s=-s$. Applying $s\partial_s$ repeatedly to (3) changes only bounded rational factors built from $s^2/(1+s^2)$ and a finite polynomial. Hence every fixed number of these derivatives has the same bounds, with different constants. The statement is an estimate of these explicit phase functions; it is not the wall-uniform symbol theorem for the exact Fourier response.

The formulas are analytic in a small complex sector about $s>0$, with the powers continued from that ray. On each fixed such sector, $1+s^2$ stays uniformly away from its branch points relative to $1+|s|^2$. The same polynomial estimates therefore extend to the nearby canonical coupled contours, up to angle-dependent constants.

## Rotated turning branch

The inherited classical core multiplier contains two relevant turning-action classes. Their global ordering and lateral continuation must be established in the full connection problem; this note records only the transformation of the supplied insertion.

Under $r\mapsto-ir$, $w=r^{-4}$ is unchanged. The integrand of $A_2$ carries $r^{-2}dr$ and transforms by $i$, whereas the integrand of $A_4$ carries $r^{-12}dr$ and transforms by $-i$. Thus the corresponding continued principal variations are

\[
\boxed{A_2\longmapsto iA_2,\qquad A_4\longmapsto-iA_4.}
\tag{14}
\]

No additional fixed-temperature residue is generated at this order, by (8). On $\arg\Omega=\pi/4$, the two branches consequently have the same real part of their first action-exponent variation: the two-derivative-symbol piece and the quartic piece contribute with their respective phases, rather than a common naive quarter-turn factor. This is useful phase bookkeeping but does not select the global transseries coefficient.

## What the uniform exterior result still needs

Two actual differential-equation estimates complement this calculation:

* [kk-compact-ratio-airy.md](kk-compact-ratio-airy.md) treats a simple turning point for $s$ in a fixed compact subset of $(0,\infty)$. Its phase-normalized local connection is bounded, and an auxiliary first-jet family controls the local insertion derivative. This does not identify that local basis with the globally inherited retarded bounce sector.
* [exterior-large-order-matching.md](exterior-large-order-matching.md) controls the incoming-to-source denominator uniformly for $s\geq1$ and large $|\omega|$, including the coalescing horizon scale. Its relative error is algebraic. It controls the whole incoming solution, and cannot distinguish an exponentially small bounce coefficient from that error.

The remaining missing step is therefore precise: construct the exact lateral basis and ordered continuation defining the one-bounce sector, and bound its phase-normalized numerator and denominator uniformly through the complex turning-point contour. The real exterior horizon Volterra path avoids the Debye turning points; a local Airy connection controls those points only after the appropriate continuation has been supplied. Neither statement alone determines the inherited Stokes weights.

If that construction gives a polynomial bound for the full $\Gamma$ derivative in $\kappa$, the explicit weights (4) can accompany the [classical action-gap envelope](kk-canonical-action-gap.md) without introducing a positive frequency cost. This note proves the weights for the principal action pieces and does not assume the missing global connection estimate. It also gives no finite-$\Gamma$ completion or exact finite-rank bound.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-finite-ratio-insertion.py` for the new symbolic factorization, beta reduction and quarter-turn phases. No completed ten-dimensional kernel or fixed-frequency ultraviolet calculation is repeated.
