# The triangular complex boundary force

Date: 2026-10-23. The full physical pair kernel has an exactly stationary triangular boundary value, provided its internal vector zeros are approached from the correct side. The principal-value force alone is $2\pi i s$. A positive rigid tilt supplies the contact term $-2\pi i s$, so the complete complex force vanishes throughout the triangle. The opposite tilt gives $4\pi i s$. These statements hold for every original regulator $\delta_N=\beta/N^2$, $N\ge2$, with a uniform continuum convergence estimate.

This identifies the missing imaginary seam term in the real folded calculation. It does not prove a contributing finite-rank saddle, a descending cycle, noncancellation, or coefficient asymptotics. The deductions below await independent review. Inputs are the exact multiplier in [the triangular-core note](finite-beta-triangular-core-obstruction.md), its convergent modular expansion in [the folded-Hessian note](finite-beta-triangular-folded-hessian.md), and the retained-tail stationary family in [the Gaussian-domain note](finite-beta-full-source-gaussian-domain.md).

## Physical kernel and uniform strip

Keep

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac\pi5,\qquad
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=pe^{4i\gamma+\delta/2},\qquad tv^2=p^2,
\tag{1}
$$

and write

$$
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{2}
$$

All sources are retained. Define the meromorphic logarithmic force in the additive period coordinate by

$$
F_\delta(s)=\frac{d}{ds}\log W_\delta(p^s).
\tag{3}
$$

There is no logarithm-branch ambiguity in (3). The symmetry of $W_\delta$ makes $F_\delta$ odd. The exact transport identity gives

$$
F_\delta(s+1)-F_\delta(s)=D_\delta(s),\qquad
D_\delta(s)=\frac{d}{ds}\log R_\delta(p^s).
\tag{4}
$$

The vector identity

$$
\frac1{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}
=-x^{-1}\theta_p(x)^2
\tag{5}
$$

shows that $F_\delta$ has residue $2$ at every real integer. These are the only singularities of $F_\delta$ on a uniform horizontal strip after allowing the integer poles themselves.

For an explicit uniform choice, put

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\Delta_1=\frac15+\frac{i\delta}{2\pi},\qquad
\Delta_2=\Delta_3=\frac3{10}+\frac{i(\beta-\delta/2)}{2\pi},
\tag{6}
$$

and let $d=\delta/\beta\in[0,1/4]$. Directly,

$$
\operatorname{Im}\frac1\tau=-\frac{5\sqrt{15}}4,\qquad
\operatorname{Im}\frac{\Delta_1}\tau=-\frac{\sqrt{15}(2+d)}8,\qquad
\operatorname{Im}\frac{\Delta_2}\tau
=-\frac{\sqrt{15}(8-d)}{16}.
\tag{7}
$$

A chiral zero or pole in the $s$-plane has imaginary part of the form

$$
\pm\operatorname{Im}\left(\frac n\tau-\frac{\Delta_I}\tau\right),
\qquad n\in\mathbb Z.
$$

Equation (7) keeps it a distance at least $\sqrt{15}/4$ from the real axis. The nonreal vector zeros have distance at least $5\sqrt{15}/4$. Consequently

$$
H_\delta(s):=F_\delta(s)-2\pi\cot(\pi s)
\tag{8}
$$

is holomorphic on $|\operatorname{Im}s|<\sqrt{15}/8$, uniformly in $0\le\delta\le\beta/4$ on every compact subset. In particular, none of the chiral factors cancels an integer vector zero. The full original sequence $\delta_N=\beta/N^2$, $N\ge2$, belongs to this interval.

## Multiplier winding

With

$$
Q=e^{-2\pi i/\tau},\qquad
a_I=e^{-2\pi i\Delta_I/\tau},\qquad u=e^{2\pi i s},
$$

the exact modular multiplier is

$$
R_\delta(p^s)=-u\prod_{I=1}^3
\frac{\theta_Q(a_I/u)}{\theta_Q(a_Iu)}.
\tag{9}
$$

Equation (7) gives $|Q|<|a_I|<1$, with strict uniform margins on the regulator interval. Its theta expansion therefore supplies the continuous logarithm on the real cover

$$
\ell_\delta(s)=i\pi+2\pi i s+
\sum_{m\ge1}C_m(\delta)
\left(e^{2\pi i m s}-e^{-2\pi i m s}\right),
\tag{10}
$$

where

$$
C_m(\delta)=
\frac{\sum_I a_I^m-\sum_I(Q/a_I)^m}
{m(1-Q^m)}.
\tag{11}
$$

The series and each fixed derivative converge uniformly. Thus

$$
\ell_\delta(s+1)-\ell_\delta(s)=2\pi i,
\qquad
\int_a^{a+1}D_\delta(s)\,ds=2\pi i.
\tag{12}
$$

The winding is $+1$, not zero. Taking a real part hides precisely this term. If the logarithm is instead represented periodically on $0<s<1$, its derivative has an additional seam distribution $-2\pi i\sum_{k\in\mathbb Z}\delta_{\mathrm D}(s-k)$. The meromorphic derivative $D_\delta$ in (4) does not include that distribution.

## Principal-value triangle

Extend the normalized triangular density to the whole real line by

$$
T(s)=(1-|s|)_+.
\tag{13}
$$

Use the symmetric principal value at every integer pole of $F_\delta$, equivalently the distribution defined by (8). Let

$$
G_{\delta,\mathrm{PV}}(s)
=(\operatorname{PV}F_\delta*T)(s).
\tag{14}
$$

Since $T'=\boldsymbol 1_{(-1,0)}-\boldsymbol 1_{(0,1)}$, differentiation and (4) give

$$
\begin{aligned}
G_{\delta,\mathrm{PV}}'(s)
&=\operatorname{PV}\int_s^{s+1}F_\delta(x)\,dx
-\operatorname{PV}\int_{s-1}^sF_\delta(x)\,dx\\
&=\int_{s-1}^sD_\delta(x)\,dx=2\pi i.
\end{aligned}
\tag{15}
$$

These manipulations are also valid directly as distribution identities. Oddness sets the integration constant to zero. Hence the exact full-source result is

$$
\boxed{\quad
(\operatorname{PV}F_\delta*T)(s)=2\pi i s,
\qquad s\in\mathbb R.
\quad}
\tag{16}
$$

The vanishing real force and the nonzero complex principal-value force are compatible. The triangle becomes complex stationary only after its internal-zero boundary prescription has been supplied.

## Tilt contact term

Tilt the entire support rigidly by $s\mapsto e^{i\epsilon}s$, keeping the diagonal coincidence singularity principal valued. The corresponding force with respect to the real parameter is

$$
F_{\delta,\epsilon}(s)
=e^{i\epsilon}F_\delta(e^{i\epsilon}s),
\qquad \epsilon>0.
\tag{17}
$$

Near a nonzero integer $k$, its singular part is exactly

$$
\frac2{s-ke^{-i\epsilon}}.
\tag{18}
$$

For $k>0$ the pole lies below the real line; for $k<0$ it lies above. The distributional boundary identity for a simple Cauchy pole consequently gives

$$
\boxed{\quad
F_{\delta,+}
=\operatorname{PV}F_\delta
-2\pi i\sum_{k\ne0}\operatorname{sgn}(k)
\delta_{\mathrm D}(s-k).
\quad}
\tag{19}
$$

The sum is locally finite. No contact term is added at zero: its singular part remains $2/s$ exactly under the rigid tilt and receives the stated diagonal principal value. Reversing the tilt reverses the sign of the contact term.

For $-1<s<1$, only the internal zeros at $k=\pm1$ can contribute after convolution with $T$, and

$$
T(s-1)-T(s+1)=s.
\tag{20}
$$

Equations (16), (19), and (20) prove

$$
\boxed{\quad
(F_{\delta,+}*T)(s)=0,\qquad
(F_{\delta,-}*T)(s)=4\pi i s,
\qquad -1<s<1.
\quad}
\tag{21}
$$

This is an exact boundary-value stationary equation, not an approximation that drops regular modes. The contact term is independent of $\delta$; it is fixed by the double vector zeros and their approach direction.

The sign also agrees with the geometry approached by the retained-tail calculation. In its radian endpoint convention, the triangle has $b_\triangle=\gamma-i\beta$, and the positive tilt gives

$$
e^{i\epsilon}b_\triangle
=\gamma+\beta\epsilon+i(-\beta+\gamma\epsilon)+O(\epsilon^2).
\tag{22}
$$

Thus its real endpoint increases and its radial span decreases before reaching the boundary. This directional agreement does not prove that the numerical branch converges to this particular boundary state.

[Choi–Jeong–Kim–Lee, section 3](https://arxiv.org/html/2111.10720v2#S3) prescribe a rigid infinitesimal tilt for their collinear saddle and distinguish internal vector singularities from the diagonal principal value. Their detailed derivation in that section uses the upper fugacity sector and a negative tilt. The benchmark here lies in the lower sector. Equations (9)–(21) determine its positive sign directly from the actual multiplier, without importing a sign from the opposite sector.

## Logarithmic seam and exterior force

The zero-free holomorphic quotient

$$
\frac{W_\delta(p^s)}{4\sin^2(\pi s)}
$$

admits an even holomorphic logarithm $B_\delta(s)$ on the strip above. Choose any such branch and define, away from the integers,

$$
\begin{aligned}
K_{\delta,\mathrm{PV}}(s)
&=B_\delta(s)+2\log|2\sin(\pi s)|,\\
K_{\delta,+}(s)
&=K_{\delta,\mathrm{PV}}(s)-2\pi i\lfloor|s|\rfloor,\\
K_{\delta,-}(s)
&=K_{\delta,\mathrm{PV}}(s)+2\pi i\lfloor|s|\rfloor.
\end{aligned}
\tag{23}
$$

Their derivatives as distributions are precisely the three forces already derived. The latter two are coherent even logarithmic boundary values normalized near the diagonal. Crossing a positive internal zero on the positive tilt changes the logarithm relative to the symmetric prescription by $-2\pi i$. The negative side is fixed by evenness.

Each expression in (23) exponentiates to the same meromorphic pair factor on the real line. The seam has no effect on its modulus, but its derivative matters in the continuum force. This is why a real folded energy cannot choose the signed stationarity prescription.

There is also an exact exterior law. The elementary partition identity is

$$
\sum_{k\ne0}\operatorname{sgn}(k)T(s-k)
=\operatorname{clamp}(s,-1,1).
\tag{24}
$$

Therefore

$$
(F_{\delta,+}*T)(s)
=2\pi i\bigl[s-\operatorname{clamp}(s,-1,1)\bigr],
\tag{25}
$$

and the boundary potential $U_{\delta,+}=K_{\delta,+}*T$ satisfies

$$
\boxed{\quad
U_{\delta,+}(s)-U_{\delta,+}(0)
=\pi i(|s|-1)_+^2.
\quad}
\tag{26}
$$

It is flat inside the support and has purely imaginary quadratic variation outside. This provides no positive real confinement estimate.

For completeness, the seam changes the continuum pair action, with normalization $\frac12\iint K\,d\mu\,d\mu$, by

$$
-\pi i\iint T(s)T(y)\lfloor|s-y|\rfloor\,ds\,dy
=-\frac{\pi i}{12}
\tag{27}
$$

for the positive boundary. Indeed, the difference density on $1<|s-y|<2$ is $(2-|s-y|)^3/6$, whose total mass is $1/12$. At finite rank every pair-log seam shift is an integral multiple of $2\pi i$, so the exact integrand is unchanged. Equation (27) alone does not determine an integrated phase or justify replacing discrete phases by a continuum action.

## Uniform approach estimate

The boundary limit can be quantified while keeping the original regulator. On each fixed compact difference interval, subtract the finitely many singular terms $2/(s-k)$ from $F_\delta$. The remainder is holomorphic on a common neighborhood, with bounds uniform in $0\le\delta\le\beta/4$.

The Cauchy transform of the triangle is elementary:

$$
J(z)=\int_{-1}^1\frac{T(y)}{z-y}\,dy
=(z+1)\log(z+1)-2z\log z+(z-1)\log(z-1),
\tag{28}
$$

where the branches in each half-plane are fixed by $J(z)\sim z^{-1}$. Its boundary values obey

$$
J(x\pm i0)=\operatorname{PV}J(x)\mp i\pi T(x).
\tag{29}
$$

The function $z\log z$ has modulus of continuity $O(h\log(1/h))$ on a compact one-sided neighborhood of its branch point. Away from the three branch points of (28), ordinary bounded-derivative estimates apply. Hence each tilted residue term, whose convolution is $2J(s-ke^{-i\epsilon})$, differs from its prescribed boundary value by at most $C\epsilon\log(1/\epsilon)$, uniformly for $|s|\le1$. The diagonal term is unchanged, and the holomorphic remainder changes by $O(\epsilon)$.

Consequently there are $C,\epsilon_0>0$, independent of $N\ge2$, such that

$$
\boxed{\quad
\sup_{|s|\le1}
\left|\operatorname{PV}\int_{-1}^1
T(y)e^{i\epsilon}
F_{\delta_N}(e^{i\epsilon}(s-y))\,dy\right|
\le C\epsilon\log(1/\epsilon),
\qquad 0<\epsilon<\epsilon_0.
\quad}
\tag{30}
$$

The same proof works uniformly over the entire regulator interval. Thus every sequence $\epsilon_N\downarrow0$ gives a vanishing continuum force while retaining $\delta_N$. For example, $\epsilon_N=N^{-2}$ gives an $O(N^{-2}\log N)$ continuum residual. This is not an error estimate for replacing the continuum integral by a finite-rank eigenvalue sum: near vector zeros that separate discretization problem is essential.

## Remaining requirement

The full-coupling triangular candidate now has an explicit complex boundary-value stationarity mechanism and a uniform regulator-preserving approach bound. The ordinary principal-value equation and the opposite boundary are different equations and cannot be used interchangeably. A finite-rank construction must still resolve the spacings near the internal vector zeros, choose a physical contour with this boundary prescription, and control the signed contribution together with the complementary current. None of those requirements follows from the continuum contact identity or the real value of the triangular action.
