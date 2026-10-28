# Native radial cancellation

Date: 2026-10-28. Twelfth analytic batch, baseline `0d46575`. **Signed completion of the first radial Gaussian deletes a macroscopic gauge sector from the actual bounded native annulus. At \(t=1/4\), the sector \(|\operatorname{Tr}U|\ge9N/10\) is exponentially small; at \(t=2/9\), the cutoff improves to \(4N/5\).** The full scalar and higher-source bath remains. On a still-retained trace band, the entire bounded radial annulus also has an evaluated nonzero signed amplitude and an explicit gap from its radial total variation. A separate short-arc theorem completes a boundary cancellation for the actual ordered higher-return functional. The remaining signed gauge rate is unknown. These derivations await independent review.

The unit entry was reread in full, together with the eleventh continuation. The inherited input, [native-bath theorem](first-field-native-bath.md), [radial contour](first-field-radial-current.md), and [actual-annulus assembly](first-field-annulus.md) supply the exact interfaces. The Markdown style skill is applied. No gauge contour, scalar pole, or return-angle mask is moved or dropped. No unrestricted averaged Fredholm expansion is used.

## Exact native density

This record works at the physical marker \(\lambda=1\), for both \(t=1/4\) and \(t=2/9\). Retain
\[
x=ir,\quad r=e^{-\delta},\quad u=v=it,\quad
p=te^{-i\pi/4},\quad q=rp,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
f_m=x^m+(1-x^m)h_m,
\qquad g=(1-x)h_1.
\tag{1}
\]
Write
\[
P_m=\operatorname{Tr}U^m,\qquad T=|P_1|,\qquad \rho=T/N,
\]
\[
\mathcal B_N(U)
=\exp\left[xT^2+\sum_{m\ge2}\frac{f_m}{m}|P_m|^2\right],
\qquad K_N=\frac{(x;x)_N}{Z_1}.
\tag{2}
\]
For every bounded measurable original-gauge mask \(\chi_N(U)\), invariant under a common phase rotation of \(U\) and independent of the first radial variable, the native annulus is
\[
\mathcal H_N^\chi[L,R]
=K_N\int_{U(N)}\chi_N(U)\mathcal B_N(U)
\int_L^R2s e^{-s^2}I_0(2\sqrt g\,sT)\,ds\,dU.
\tag{3}
\]
This is the original fixed-rank Hubbard current after all Gaussian modes \(m\ge2\) have been integrated with their signs. The scalar sequence \(x^m\) remains in (2), and the first Gaussian precision is exactly one. The canonical coefficient and original singlet subtraction are already included in
\[
H_N=K_N\int e^{\sum_m f_m|P_m|^2/m}dU
=\frac{e^G D_N I_N}{Z_1},\qquad
G=\sum_m\frac{(1-x^m)h_m}{m},\qquad
D_N=\prod_{j=2}^N(1-x^j).
\tag{4}
\]
The first equality in (4) is used only after the first radial Gaussian has been completed. It is not substituted for a partial radial integral.

Set
\[
\delta_N=\frac1{\log(N+e)},\qquad
L_N=N\sqrt{\delta_N},\qquad R_N=\frac{25}{16}N.
\tag{5}
\]

## Source bound

The inherited algebraic bounds, valid for \(999/1000\le r<1\), are
\[
0<\operatorname{Re}g<\frac{51}{40},\qquad
1<\operatorname{Im}g<\frac98,\qquad |g|<\frac{169}{100},
\]
\[
a:=\operatorname{Re}\sqrt g>0,\qquad
a^2<\frac{593}{400}<\frac32,\qquad
\operatorname{Re}f_2\le-\frac76.
\tag{6}
\]
The principal square root is used only for estimates; all exact Bessel expressions are independent of its sign.

Two small refinements are useful here. At \(r=1\), direct substitution gives
\[
\operatorname{Re}g=
\begin{cases}
\displaystyle\frac{186-16\sqrt2}{321-136\sqrt2},&t=1/4,\\[2mm]
\displaystyle\frac{4100-288\sqrt2}{7873-3060\sqrt2},&t=2/9.
\end{cases}
\tag{7}
\]
Both expressions exceed \(103/100\); for the second one, the inequality reduces to \(286380\sqrt2>400919\), which already follows from \(\sqrt2>7/5\). The inherited derivative estimate \(|\partial_rg|<3\) therefore gives
\[
\operatorname{Re}g>\frac{1027}{1000}>1
\quad\text{for both }t.
\tag{8}
\]
At \(t=2/9\), (7) is also less than \(209/200\). After multiplying by its positive denominator, this is \(825457>581940\sqrt2\), which follows from \(\sqrt2<99/70\). Thus
\[
\boxed{
\operatorname{Re}g<\frac{131}{125}<\frac{21}{20}
\qquad(t=2/9,\ r\ge999/1000).
}
\tag{9}
\]
These are two exact fixed-source estimates, with no parameter scan.

## Signed radial completion

The elementary Gaussian identity is exact at every fixed gauge configuration:
\[
\boxed{
\int_0^\infty2s e^{-s^2}I_0(2\sqrt g\,sT)\,ds=e^{gT^2}.
}
\tag{10}
\]
For example, insert \(I_0(2\sqrt z)=\sum_{k\ge0}z^k/(k!)^2\) and use the Gaussian moments; absolute convergence at fixed \(T\) justifies the calculation. This completes the radial saddle and both endpoints. In particular, its signed exponential coefficient is \(\operatorname{Re}g\), whereas taking a modulus before the radial integral allows \(a^2\). Their difference is
\[
a^2-\operatorname{Re}g=(\operatorname{Im}\sqrt g)^2>\frac16.
\tag{11}
\]
The last inequality follows from \(\operatorname{Im}g=2a\operatorname{Im}\sqrt g>1\) and \(a^2<3/2\). The signed improvement in (11) is the mechanism used below.

Retain the entire higher bath through
\[
W_N(U)=\exp\left[
\sum_{m\ge3}\frac{\max(0,\operatorname{Re}f_m)}m|P_m|^2\right].
\]
The inherited character estimate and deterministic trace relation are
\[
\int W_N(U)e^{vT^2}dU
\le\frac{e^{\pi^2/(3\delta)}}{1-v},\qquad 0\le v<1,
\]
\[
\frac{|P_2|}{N}\ge(2\rho^2-1)_+.
\tag{12}
\]
No scalar mode is removed from this comparison. Choose \(v=1-N^{-2}\) and define
\[
V(\rho)=\rho^2+\frac7{12}(2\rho^2-1)_+^2,
\]
\[
D(\rho)=(\operatorname{Re}g-1)\rho^2
-\frac7{12}(2\rho^2-1)_+^2.
\tag{13}
\]
After the signed radial completion (10), the full gauge integral with \(|\chi_N|\le1\) supported in a set of trace values has the bound
\[
\left|\mathcal H_N^\chi[0,\infty]\right|
\le C_tN^2
\exp\left[\frac{1+\pi^2/3}{\delta}
+N^2\sup_{\operatorname{supp}\chi_N}D(\rho)\right].
\tag{14}
\]
This estimate takes the gauge modulus only after the entire first radial Gaussian has been integrated. It is not a norm estimate for the original unaveraged field integrand.

For \(t=1/4\), take \(\rho_0=9/10\). Equation (6) gives
\[
\frac7{12}(2\rho_0^2-1)^2
-\frac{11}{40}\rho_0^2
=\frac{89}{60000}.
\]
The left-hand side is increasing for \(\rho\ge\rho_0\), since its derivative is
\(\rho\{(14/3)(2\rho^2-1)-11/20\}>0\). Hence
\[
D(\rho)\le-\frac{89}{60000}
\qquad(\rho\ge9/10, t=1/4).
\tag{15}
\]
For \(t=2/9\), use \(\operatorname{Re}g-1<1/20\) and \(\rho_0=4/5\):
\[
\frac7{12}(2\rho_0^2-1)^2
-\frac1{20}\rho_0^2
=\frac{103}{7500}.
\]
The same derivative test gives
\[
D(\rho)\le-\frac{103}{7500}
\qquad(\rho\ge4/5, t=2/9).
\tag{16}
\]

## Actual annulus sector

The signed full-radial bound transfers to the exact annulus (5) because its entire inner and outer complements are also controlled in the same gauge sector.

For \(s\le L_N\), the original native integrand is bounded using (12) by the radial energy
\[
-\ell^2+2a\ell\rho-V(\rho),\qquad \ell=s/N\le\sqrt{\delta_N}.
\tag{17}
\]
For \(\delta_N\le1/100\), use \(a<49/40\). On \(\rho\ge9/10\), one has \(V(\rho)>1\), so (17) is at most \(-3/4\). On \(\rho\ge4/5\), one has \(V(\rho)>2/3\), so it is at most \(-2/5\). The radial area and character prefactors cost only \(e^{O(\delta_N^{-1}+\log N)}\). Thus the complete inner contribution in either stated sector is exponentially small.

For \(s>R_N\), the inherited native-bath proof gives, with the same bounded gauge mask,
\[
\left|\mathcal H_N^\chi[R_N,\infty]\right|
\le C_tN^2
\exp\left[-\frac{N^2}{50}
+\frac{1+\pi^2/3}{\delta_N}\right].
\tag{18}
\]
Its proof survives \(|\chi_N|\le1\) because the gauge modulus is bounded by the same complete positive character integral. No signed masked Fredholm expansion is invoked.

The exact partition
\[
\mathcal H_N^\chi[L_N,R_N]
=\mathcal H_N^\chi[0,\infty]
-\mathcal H_N^\chi[0,L_N]
-\mathcal H_N^\chi[R_N,\infty]
\tag{19}
\]
now proves
\[
\boxed{
\sup_{\substack{|\chi_N|\le1\\
\operatorname{supp}\chi_N\subset\{|P_1|\ge9N/10\}}}
|\mathcal H_N^\chi[L_N,R_N]|
\le e^{-N^2/1000}
\qquad(t=1/4),
}
\tag{20}
\]
\[
\boxed{
\sup_{\substack{|\chi_N|\le1\\
\operatorname{supp}\chi_N\subset\{|P_1|\ge4N/5\}}}
|\mathcal H_N^\chi[L_N,R_N]|
\le e^{-N^2/100}
\qquad(t=2/9).
}
\tag{21}
\]
Both statements hold through every sufficiently large integer rank. The masks are original-gauge masks independent of \(s\). An additional arbitrary radial or return-angle mask would destroy the completed radial cancellation and is not covered.

These are completed signed bounds for actual pieces of the original bounded annulus. They improve on a radius cutoff: their first-field radius still ranges from \(N\sqrt{\delta_N}\) to \(25N/16\), but a macroscopic gauge-trace sector is removed. In particular, the positive radial norm would use \(a^2-1\) in place of \(\operatorname{Re}g-1\), and does not supply (15)–(16).

## Retained-band radial amplitude

There is a nonzero signed radial amplitude in a portion of the remaining native gauge band. Fix
\[
\frac34\le\rho=\frac TN\le\frac45,
\]
and put
\[
F_N(T)=\int_{L_N}^{R_N}2s e^{-s^2}I_0(2\sqrt g\,sT)\,ds.
\tag{22}
\]
Uniformly on this band, for both physical values of \(t\),
\[
\boxed{
F_N(T)=e^{gT^2}\left[1+O(e^{-N^2/60})\right].
}
\tag{23}
\]
To prove it, start from the complete signed identity (10). The inner radial integral has logarithmic modulus at most \(2aN\sqrt{\delta_N}T+O(\log N)\). Relative to \(e^{gT^2}\), its exponent is negative by a fixed amount for all sufficiently large \(N\), since \(\operatorname{Re}g>1\) and \(\rho\ge3/4\).

For the outer integral, the completed endpoint estimate from the radial companion gives
\[
\left|\int_{R_N}^\infty2s e^{-s^2}I_0(2\sqrt g\,sT)\,ds\right|
\le C_t\exp[-R_N^2+2aR_NT],
\tag{24}
\]
because \(R_N>aT\) uniformly. With \(R_N/N=25/16\), \(a<49/40\), and \(\operatorname{Re}g>1\), the difference between the signed full-radial exponent and the endpoint exponent is at least
\[
\rho^2-2\frac{49}{40}\frac{25}{16}\rho
+\left(\frac{25}{16}\right)^2
\ge\frac{16}{25}-\frac{49}{16}+\frac{625}{256}
=\frac{121}{6400}>\frac1{60}.
\tag{25}
\]
The quadratic expression decreases throughout the stated \(\rho\)-interval, so its minimum is at \(\rho=4/5\). Equations (24)–(25) and the inner bound prove (23), including nonvanishing for sufficiently large rank.

The radial total variation on the same bounded interval has a different rate:
\[
\mathcal V_N(T)
=\int_{L_N}^{R_N}2s e^{-s^2}
|I_0(2\sqrt g\,sT)|\,ds,
\]
\[
\frac1{N^2}\log\mathcal V_N(N\rho)
=a^2\rho^2+o(1),\qquad
\frac1{N^2}\log|F_N(N\rho)|
=\operatorname{Re}g\,\rho^2+o(1),
\tag{26}
\]
uniformly on the band. For completeness, the upper bound follows from \(|I_0(2\sqrt g\,sT)|\le e^{2asT}\). Near the interior radial maximum \(s=aT\), the angular integral for \(I_0\) has a nondegenerate complex Gaussian maximum at angle zero and gives
\(I_0(2bsT)=e^{2bsT}(4\pi bsT)^{-1/2}[1+O((sT)^{-1})]\), uniformly for the compact physical square-root sector. Its other angular part is exponentially smaller. Integrating a fixed neighborhood of \(s=aT\) gives the matching lower bound in (26). Both radial endpoints stay a fixed intensive distance from this maximum.

The resulting signed cancellation gap is
\[
\boxed{
\bigl(a^2-\operatorname{Re}g\bigr)\rho^2
=(\operatorname{Im}\sqrt g)^2\rho^2
>\frac{\rho^2}{6}\ge\frac3{32}.
}
\tag{27}
\]
Every mode in \(\mathcal B_N(U)\) still multiplies (23). In particular, (23) is a nonzero conditional radial amplitude, not a nonzero signed gauge amplitude. Its pointwise relative error must not be called a relative error after gauge integration; the leading gauge integral can cancel. Absolute gauge errors can instead be bounded from the separate full inner/outer estimates.

## Explicit endpoint current

The preceding cancellation also has a direct contour realization containing the conditional radial saddle. Let
\[
\varphi_g=\arg g\in(0,\pi/2),\qquad
d_g=\cos\varphi_g=\frac{\operatorname{Re}g}{|g|}.
\]
On the ray \(y=e^{i\varphi_g}s^2\), the complete native comparison energy is
\[
\begin{split}
&-d_g\ell^2
+2\operatorname{Re}\sqrt{ge^{i\varphi_g}}\,\ell\rho
-V(\rho)\\
&\qquad=-d_g(\ell-\sqrt{|g|}\rho)^2+D(\rho).
\end{split}
\tag{28}
\]
Thus the entire rotated band on either high-trace sector in (20)–(21) has the corresponding negative quadratic gap. All scalar poles remain in the same fixed gauge integral.

For \(A>0\), define the exact endpoint insertion
\[
\mathcal A_A^\chi
=K_N\int\chi_N(U)\mathcal B_N(U)
\int_0^{\varphi_g}
iAe^{i\varphi}e^{-Ae^{i\varphi}}
I_0(2\sqrt{gAe^{i\varphi}}\,T)
\,d\varphi\,dU.
\tag{29}
\]
It is an entire analytic insertion in \(T^2\). For \(0<A<B\), the density in the variable \(y\) is entire, so the exact oriented sector contour gives
\[
\boxed{
\mathcal H_N^\chi[\sqrt A,\sqrt B]
-\mathcal A_A^\chi+\mathcal A_B^\chi
=K_N\int\chi_N\mathcal B_N
\int_{Ae^{i\varphi_g}}^{Be^{i\varphi_g}}
e^{-y}I_0(2\sqrt{gy}\,T)\,dy\,dU.
}
\tag{30}
\]
For example, take \(\sqrt A=3N/4\), \(\sqrt B=5N/4\). Equations (6) and (8) imply \(3N/4<aT<5N/4\) throughout either high-trace sector. Hence this band includes the conditional real radial saddle, together with both of its endpoints. Equations (15)–(16) and (28) evaluate the complete right-hand side at negative quadratic rate. The endpoint countercurrent in (30) is explicit and retains the full gauge bath; the assertion is stronger than dropping a radial saddle or a Laplace residue. The individual real-band and endpoint-current rates are not inferred from their small signed sum.

## Actual higher-return boundary cancellation

There is a separate statement for the actual ordered higher-return functional itself, with no gauge mask. Define the entire full native radial density
\[
q_N(y)=K_N e^{-y}\int\mathcal B_N(U)
I_0(2\sqrt{gy}\,T)\,dU.
\tag{31}
\]
Let \(p_{N,J}(y)\) be the sum of the original canonically extracted radial densities of orders \(0\le n\le J\), with
\(J=\lfloor N\delta_N/40\rfloor\). Angular integration of the first Gaussian field makes each finite-order density entire in \(y\). Define
\[
r_{N,J}(y)=q_N(y)-p_{N,J}(y).
\tag{32}
\]
On the positive radial axis, integrating (32) over a radial interval is exactly the original ordered higher-return current on that interval. This follows by finite subtraction from the original fixed-rank identity; it does not average an unrestricted series.

Set
\[
A_N=\frac94N^2,\qquad \varphi_0=\frac1{10},\qquad
\mathscr A_N^{>}=
\int_0^{\varphi_0}
iA_Ne^{i\varphi}r_{N,J}(A_Ne^{i\varphi})\,d\varphi.
\tag{33}
\]
Then
\[
\boxed{
\left|\mathscr R_{N,J}^{\{|Z_1|>3N/2\}}(1)
-\mathscr A_N^{>}\right|
\le e^{-N^2/125}
}
\tag{34}
\]
through every sufficiently large rank, for both physical \(t\).

Here is a complete bound on the rotated ray proving (34). The source bounds imply
\[
\cos\varphi_0>\frac{199}{200},\qquad
\bigl(\operatorname{Re}\sqrt{ge^{i\varphi_0}}\bigr)^2
<\frac12\left(\frac{169}{100}+\frac{51}{40}-\frac{99}{1000}\right)
=\frac{1433}{1000}<\left(\frac65\right)^2,
\tag{35}
\]
where \(\sin(1/10)>99/1000\). Thus the full native radial exponent is at most
\[
-\frac{199}{200}\ell^2+
2\frac65\ell\rho-V(\rho),\qquad \ell\ge\frac32.
\tag{36}
\]
At \(\ell=3/2\), its negative is greater than \(31/800\) when \(\rho\le1/\sqrt2\), using \(\sqrt2<3/2\). For \(\rho\ge1/\sqrt2\), let
\[
P(\rho)=\frac{199}{200}\frac94+\rho^2
+\frac7{12}(2\rho^2-1)^2-\frac{18}{5}\rho.
\]
Its second derivative is at least \(34/3\). At \(\rho_*=6/7\),
\[
P(\rho_*)=\frac{13379}{823200},\qquad
P'(\rho_*)=-\frac2{245},
\]
\[
P(\rho)\ge P(\rho_*)-\frac3{68}P'(\rho_*)^2
=\frac{1591813}{97960800}>\frac1{100}.
\tag{37}
\]
The derivative of (36) in \(\ell\) is at most \(-117/200\) for all \(\ell\ge3/2\). The complete rotated tail therefore satisfies
\[
\left|\int_{A_Ne^{i\varphi_0}}^{\infty e^{i\varphi_0}}q_N(y)\,dy\right|
\le C_tN^2
\exp\left[-\frac{N^2}{100}
+\frac{1+\pi^2/3}{\delta_N}\right].
\tag{38}
\]

The finite low-return subtraction does not account for the effect. In its exact first-mode Gaussian factor, the real precision on \(y=s^2e^{i\varphi}\) is
\[
\operatorname{Re}[(1-h_1)e^{i\varphi}]
=(1-\operatorname{Re}h_1)\cos\varphi
+\operatorname{Im}h_1\sin\varphi>\frac1{20},
\qquad 0\le\varphi\le\frac1{10}.
\tag{39}
\]
The inherited margin gives \(1-\operatorname{Re}h_1\ge1/10\), and \(\operatorname{Im}h_1>0\) follows from \(h_1=g/(1-ir)\) and (6). The finite-order first vertex is bounded by \(e^{7ns}\), also on this complex ray, because its angularly integrated density is the entire continuation in \(y\). Completing all higher fields retains the inherited factor
\[
C_t\delta_N^{-1/2}
\exp\left[180n^2+7ns+n\log(384/\delta_N^3)-nN\delta_N/2\right].
\tag{40}
\]
Since \(n\le J=o(N)\), the whole finite subtraction on either the rotated exterior or the arc (33) is at most \(e^{-N^2/10}\) for sufficiently large rank. This includes the zero return.

Finally, the density (32) is entire. On the closing arc at infinite radius, (31) decays as \(e^{-c|y|+O_N(\sqrt{|y|})}\), and (39) gives the same decay for every finite subtraction. The arc therefore vanishes. The exact contour identity is
\[
\mathscr R_{N,J}^{\{|Z_1|>3N/2\}}(1)
-\mathscr A_N^{>}
=\int_{A_Ne^{i\varphi_0}}^{\infty e^{i\varphi_0}}
r_{N,J}(y)\,dy.
\tag{41}
\]
Combining (38)–(40) proves (34). Every inverse tilt factor is already present: the rotated density retains \(e^{-y}\), its Jacobian, and the full bath. There is no pole at all in this radial deformation, and no physical gauge pole is crossed.

The old outer theorem further gives the completed macroscopic-shell cancellation
\[
\left|
\mathscr R_{N,J}^{\{3N/2<|Z_1|\le25N/16\}}(1)
-\mathscr A_N^{>}
\right|
\le2e^{-N^2/125}.
\tag{42}
\]
Thus the short arc carries any unresolved pressure of that entire real shell, with a negative-rate completed error. Neither term is replaced by the zero return, whose arc integral was bounded separately in (40).

## Remaining current

The annulus sector (20)–(21) is an original native gauge/field restriction. It must not be called a gauge mask on the individual Fredholm coefficients. The inherited exact assembly is
\[
\mathscr R_{N,J}^{\rm ann}
=\mathcal H_N^1[L_N,R_N]-\mathscr P_{N,J}^{\rm ann},
\qquad \log(1+|\mathscr P_{N,J}^{\rm ann}|)=o(N^2).
\tag{43}
\]
Consequently the original physical slice pressure transfers, with a completed zero-rate error, to the native annulus with
\[
\boxed{
|P_1|<\frac9{10}N\quad(t=1/4),\qquad
|P_1|<\frac45N\quad(t=2/9).
}
\tag{44}
\]
The inherited positive native-energy complement can also be removed by its existing bound. The resulting low-trace native carrier retains every higher field and the original scalar source. Its signed gauge rate is unknown.

Equation (23) evaluates a nonzero radial amplitude on part of that remaining gauge band, while (34) evaluates an actual higher-return boundary cancellation. These statements have different scopes and are not silently intersected. The residual low-trace gauge current and the short boundary arc still need signed gauge asymptotics. No original four-charge coefficient-window theorem, full unstable pressure, or entropy counterexample follows.
