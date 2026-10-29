# Signed Laguerre wall

Date: 2026-10-28. Fifteenth analytic batch, baseline e8f2f40. **One complete coherent direction of the actual one-rank Laguerre residual now has a nonzero signed amplitude, including every Laguerre degree and physical source mode. Its exact decay rate at speed \(N\delta_N\) is \(-1\), with the phase \(i^{N+1}\) retained through all ranks.** The exact complementary weighted wall is orthogonal to that direction and still carries the unknown native quadratic pressure. No full signed rate for \(U_N\) is claimed.

The unit entry was reread in full, together with the fifteenth coordination record. The original all-mode reflection and stable subtraction in [native-correlated-rank.md](native-correlated-rank.md), equation (30a), are inputs. The proof below completes a full correlated source functional of that actual wall. It does not replace the wall by its fixed-degree limit, truncate its degrees, or reassert its unboundedness.

## Actual one-rank current

Keep the two physical families
\[
x=ir,\quad r=e^{-\delta_N},\quad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,\qquad
t\in\{1/4,2/9\},
\]
\[
\delta_N=\frac1{\log(N+e)},\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\quad g_m=(1-x^m)h_m,\quad
G=\sum_mg_m/m.
\tag{1}
\]
Retain the full original singlet and stable subtraction
\[
D_N=\prod_{j=2}^N(1-x^j),\qquad
B_h=\prod_m(1-h_m)^{-1},\qquad
A=e^{-G}B_h,\qquad
U_N=I_N-A/D_N.
\tag{2}
\]
For \(\mathbf k\) of finite support, the actual fixed-rank multiplier is
\[
\mathcal D_{N,\mathbf k}
=(x;x)_N\int_{U(N)}
e^{\sum_mx^m|P_m|^2/m}
\prod_mL_{k_m}\left(
\frac{1-x^m}{4m}|P_m|^2\right)dU.
\tag{3}
\]
Put
\[
\zeta_m=-\frac{4h_m}{1-4h_m},\qquad
Z_4=\prod_m(1-4h_m)^{-1},\qquad
s_{\mathbf k}=(3/4)^{\sum_mk_m}.
\]
The exact physical current is
\[
U_N=\frac{e^{-G}Z_4}{D_N}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
\{\mathcal D_{N,\mathbf k}-s_{\mathbf k}\}.
\tag{4}
\]
Its complete finite-rank convergence is part of the input. The physical reflected activities have a uniform strict \(\sup_m|\zeta_m|<1\) and geometric decay in \(m\).

## A complete coherent projection

Define positive degree weights and the corresponding Hilbert pairing by
\[
\rho_m=|\zeta_m|,\qquad
\langle a,b\rangle_\rho
=\sum_{\mathbf k}\boldsymbol\rho^{\mathbf k}
a_{\mathbf k}\overline{b_{\mathbf k}}.
\tag{5}
\]
Zero source modes are interpreted by continuity. All vectors used below belong to this Hilbert space at each fixed rank. For the wall, apply the preceding record's generating-circle bound with weights \(\sqrt{\rho_m}\) and circle radii \(\rho_m^{1/4}\); the resulting complete weighted \(\ell^1\) sum bounds \(\sum\boldsymbol\rho^{\mathbf k}|\mathcal D_{N,\mathbf k}|^2\). Its products converge by the uniform geometric source envelope. This proves membership without a degree cutoff.

The full stable direction has norm
\[
S_\rho=\|s\|_\rho^2
=\prod_m(1-9\rho_m/16)^{-1}.
\tag{6}
\]
Its correlation with the actual wall is
\[
\mathfrak C_N
=\langle\mathcal D_N,s\rangle_\rho
=\sum_{\mathbf k}
\prod_m(3\rho_m/4)^{k_m}\mathcal D_{N,\mathbf k}.
\tag{7}
\]
Write
\[
\xi_N=\mathfrak C_N-S_\rho,\qquad
d_{N,\mathbf k}=\mathcal D_{N,\mathbf k}-s_{\mathbf k}.
\]
The orthogonal decomposition
\[
d_N=\frac{\xi_N}{S_\rho}s+d_N^\perp,
\qquad
\langle d_N^\perp,s\rangle_\rho=0
\tag{8}
\]
is exact. It splits the original physical current, at its unchanged \(\boldsymbol\zeta\), as
\[
\boxed{
U_N=U_N^\parallel+U_N^\perp,\qquad
U_N^\parallel=\frac{A}{D_N}\frac{\xi_N}{S_\rho},
}
\tag{9}
\]
\[
U_N^\perp=
\frac{e^{-G}Z_4}{D_N}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
\left[
\mathcal D_{N,\mathbf k}
-\frac{\mathfrak C_N}{S_\rho}s_{\mathbf k}
\right].
\tag{10}
\]
The identity
\[
Z_4\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}s_{\mathbf k}=B_h
\]
gives the factor in (9). Thus \(U_N^\parallel\) is one specified complete coherent contribution to (4), not an evaluation at a different physical fugacity followed by an unproved identification. Its complement (10) remains on the same physical point and includes all occupations.

The new signed amplitude is
\[
\boxed{
U_N^\parallel
=\frac{A}{D_N}\,
\frac{x^{N+1}}{1-x}
\left[
1-\exp\left\{
\sum_{m\ge1}\frac{\widehat v_m}{m}(x^{-m}-1)
\right\}
\right]
\{1+O_t(e^{-N\delta_N/4})\},
}
\tag{11}
\]
where the complete real negative activities are
\[
\eta_m=\frac{3\rho_m}{4},\qquad
\widehat h_m=-\frac{\eta_m}{4(1-\eta_m)},\qquad
\widehat v_m=\frac{\widehat h_m}{1-\widehat h_m}.
\tag{12}
\]
The coefficient in square brackets is uniformly nonzero for sufficiently large \(N\). Consequently, through every sufficiently large integer rank,
\[
\boxed{
\lim_{N\to\infty}
\frac{\log|U_N^\parallel|}{N\delta_N}=-1.
}
\tag{13}
\]
The contribution is eventually nonzero, and has zero quadratic logarithmic rate. No subsequence of ranks or absolute value of a separate Laguerre coefficient is substituted for this signed statement.

## Exact evaluation interface for the correlation

Summing all degrees in (7) with the Laguerre generating identity gives
\[
\mathfrak C_N
=\prod_m(1-\eta_m)^{-1}\widehat R_N,
\]
\[
\widehat R_N
=(x;x)_N\int_{U(N)}
\exp\left[\sum_m\frac{\widehat f_m}{m}|P_m|^2\right]dU,
\qquad
\widehat f_m=x^m+(1-x^m)\widehat h_m.
\tag{14}
\]
Every higher physical source mode enters through its exact \(\rho_m\); none is set to zero. Let
\[
\widehat Z=\prod_m(1-\widehat h_m)^{-1},
\qquad
\widehat H_N=\widehat R_N/\widehat Z.
\]
The product identity
\[
(1-\eta_m)(1-\widehat h_m)=1-9\rho_m/16
\]
then gives
\[
\boxed{\mathfrak C_N/S_\rho=\widehat H_N.}
\tag{15}
\]
This is an evaluation device for the actual all-degree correlation (7). The physical current in (9) still uses the original \(A,D_N,\boldsymbol\zeta\).

The exact activities obey
\[
-\frac34<\widehat h_m\le0,\qquad
|\widehat h_m|\le C_t t^m,\qquad
-\frac37<\widehat v_m\le0.
\tag{16}
\]
The first source is strictly negative, with a nonzero root limit. All products in (12)–(16) and their inverses are uniformly bounded.

The proof of (11) is a complete asymptotic for (15):
\[
\boxed{
\widehat H_N
=1+\frac{x^{N+1}}{1-x}(1-e^{\Psi_N})
+O_t(e^{-5N\delta_N/4}),
\qquad
\Psi_N=\sum_{m\ge1}\frac{\widehat v_m}{m}(x^{-m}-1).
}
\tag{17}
\]
Both the full higher return and every scalar pole crossed in its first return are controlled below.

## Entire higher-return completion

Use the original conditional periodic-Schur formula at scalar parameter \(x\), with regular activity \(\widehat h_m\). Let
\[
\widehat g_m=(1-x^m)\widehat h_m,\qquad
\mathcal F_Z(z)=
\exp\left[
\sum_{m\ge1}
\frac{(-1)^{m-1}\sqrt{\widehat g_m/m}}
{1-x^m}
(Z_mz^m-\overline Z_mz^{-m})
\right].
\tag{18}
\]
The normalized tilted Gaussian is now a genuine positive product:
\[
d\nu_{\widehat h}
=\widehat Z^{-1}
e^{\sum_m\widehat h_m|Z_m|^2}d\gamma(Z).
\tag{19}
\]
The exact normalized rank integral is
\[
\widehat H_N
=\mathsf C_N\int
[c^0]\Theta(c;x)\det(1-\mathsf K_{c,Z})_{L_N}
\,d\nu_{\widehat h}(Z),
\qquad
\mathsf C_N=\frac{(x;x)_N}{(x;x)_\infty}.
\tag{20}
\]
The fieldwise determinant and its canonical coefficient precede this Gaussian integral.

Choose the reciprocal contours
\[
|z|=e^{3\delta/8},\qquad |w|=e^{-3\delta/8}.
\tag{21}
\]
They are strictly inside the thermal annulus because
\(|xz|<|w|<|z|\). Define the complete field norm
\[
\mathcal B_\delta(Z)=
2\sum_{m\ge1}e^{3m\delta/8}
\sqrt{\frac{|\widehat h_m|}{m|1-x^m|}}\,|Z_m|.
\tag{22}
\]
It bounds \(|\Re\log\mathcal F_Z|\) on both circles. The full thermal series is bounded by \(C\delta^{-2}\) there, so the nuclear matrix-entry bound gives
\[
\|\mathsf K_{c,Z}\|_1
\le C_t\delta^{-4}
\exp\left[2\mathcal B_\delta(Z)-\frac34N\delta\right].
\tag{23}
\]
On
\[
\mathfrak C_N=\{\mathcal B_\delta\le N\delta/64\},
\tag{24}
\]
the right side is at most \(e^{-11N\delta/16}\) for sufficiently large \(N\). Thus the complete fieldwise Fredholm tail after order one is bounded by
\[
\sum_{n\ge2}\frac{\|\mathsf K_{c,Z}\|_1^n}{n!}
\le e^{\|\mathsf K_{c,Z}\|_1}\|\mathsf K_{c,Z}\|_1^2.
\]
Canonical extraction costs only \(C\delta^{-1/2}\). Integration against the probability (19) consequently gives an \(O(e^{-5N\delta/4})\) bound on this whole central tail.

The entire field complement can also be completed. Put
\[
\kappa(z)=\frac{|z|+\Re z}{2}.
\]
Writing \(\widehat h_m=-a_m\), \(0\le a_m<3/4\), gives
\[
\kappa(\widehat g_m)=0\quad(m\ {\rm even}),
\]
\[
\kappa(\widehat g_m)
=\frac{a_m}{2}\{\sqrt{1+r^{2m}}-1\}
<\frac16\quad(m\ {\rm odd}).
\tag{25}
\]
The full modulus of the conditional native gauge integral therefore has the positive comparison
\[
|\widehat{\mathcal Q}_N(Z)|
\le
(r^4;r^4)_\infty^{-1}
\exp\left[
\sum_{m\ {\rm odd}}\kappa(\widehat g_m)|Z_m|^2
\right].
\tag{26}
\]
One direct proof keeps every positive scalar mode \(m\equiv0\pmod4\), discards only the negative scalar real parts, and applies the complete Haar Cauchy bound after Gaussian linearization of those positive modes. The even regular linear sources have zero real part on the unitary gauge cycle. Their disappearance in the modulus bound does not delete them from (18), (20), or the signed current.

The geometric activity envelope implies uniform constants \(a_t,C_t>0\) such that
\[
\int
e^{\sum_{\rm odd}\kappa(\widehat g_m)|Z_m|^2}
e^{a_t\delta\mathcal B_\delta(Z)^2}
d\gamma(Z)\le C_t.
\tag{27}
\]
For an elementary verification, use \(|1-x^m|\ge1\) on nonresonant modes and
\(\delta/(1-r^m)\le\delta+1/m\) on fourth multiples. Weighted Cauchy–Schwarz with weights \(2^{-m}\) bounds
\(\delta\mathcal B_\delta^2\) by a fixed multiple of
\(\sum_m2^{-m}|Z_m|^2\). Choosing \(a_t\) below the uniformly positive Gaussian margins in (25) then gives a convergent infinite product. This includes every resonant field.

From (24), (26), and (27), the actual full canonical gap on the complement has bound
\[
C_t\exp\left[-c_tN^2\delta^3+C_t/\delta\right].
\tag{28}
\]
The scalar normalization in (20) and the positive scalar product in (26) account for the displayed \(C_t/\delta\). The zeroth coefficient has the same Gaussian exterior bound. The first coefficient has a bound of the form
\(C_t\delta^{-C}e^{-3N\delta/4}e^{2\mathcal B_\delta}\); (27) and completion of the linear term give the same exterior estimate (28).

Since \(N\delta_N^2\to\infty\), (28) is smaller than \(e^{-2N\delta_N}\). Subtracting those two finite coefficients from the full exterior current completes the entire higher-return remainder. Hence, with \(T_{N,1}\) the exact canonically averaged first return,
\[
\boxed{
\widehat H_N
=\mathsf C_N\{1+T_{N,1}
+O_t(e^{-5N\delta_N/4})\}.
}
\tag{29}
\]
No unrestricted averaged Fredholm series has been introduced. The central fieldwise tail, full exterior gauge integral, and its two finite subtractions exhaust the current.

## Every first-return pole

The original canonical one-return formula gives
\[
\begin{split}
T_{N,1}
={}&-\oint_{|y|=e^{-3\delta/4}}
\frac{dy}{2\pi iy}\,
\frac{y^{N+1}(x;x)_\infty^2}
{(1-y)\theta_x(y)}\,\mathcal V(y),
\end{split}
\tag{30}
\]
\[
\mathcal V(y)=
\exp\left[
-\sum_{m\ge1}
\frac{\widehat v_m}{m(1-x^m)}
(2-y^m-y^{-m})
\right],
\qquad
\theta_x(y)=(y;x)_\infty(x/y;x)_\infty.
\tag{31}
\]
All transformed source modes remain in \(\mathcal V\).

Let \(K=\lfloor(\log2)/\delta\rfloor\) and move the contour to
\[
|y|=R_\delta=r^{K+1/2}.
\tag{32}
\]
This circle is between consecutive scalar pole radii and tends to \(1/2\). The complete set of crossed poles is \(y=x^k\), \(1\le k\le K\). There is no omission of higher translated contacts.

The theta derivative is exactly
\[
\theta_x'(x^k)
=(-1)^{k-1}x^{-k(k+1)/2}(x;x)_\infty^2.
\]
Consequently the residue before the overall minus sign in (30) is
\[
\mathcal R_{N,k}
=\frac{(-1)^{k-1}x^{kN+k(k+1)/2}}{1-x^k}
\mathcal V(x^k).
\tag{33}
\]
For \(k=1\),
\[
\mathcal V(x)=
\exp\left[\sum_m\frac{\widehat v_m}{m}(x^{-m}-1)\right]
=e^{\Psi_N}.
\tag{34}
\]
This gives the nonzero completed first pole.

For every \(1\le k\le K\),
\[
|\log\mathcal V(x^k)|\le C_tk.
\tag{35}
\]
Indeed,
\[
\frac{2-x^{km}-x^{-km}}{1-x^m}
=S_k(x^m)(1-x^{-km}),
\qquad |S_k(x^m)|\le k,
\]
and \(r^{-k}\) stays below a fixed number slightly larger than two, while \(\widehat v_m\) has geometric decay at \(t\le1/4\). Also
\(|1-x^k|\ge c k\delta\) over this range. Therefore the entire family \(k\ge2\) has bound
\[
\sum_{k=2}^K|\mathcal R_{N,k}|
\le C_t\delta^{-1}e^{-2N\delta+C_t}.
\tag{36}
\]

The new circle retains its full integral. Direct product estimates give
\[
|\theta_x(y)|^{-1}\le e^{C/\delta},
\qquad |\mathcal V(y)|\le e^{C_t/\delta}
\qquad(|y|=R_\delta).
\]
For the first inequality, compare each factor with its radial distance, split the second theta product at \(K\), and bound the resulting half-shifted Euler products. Thus the complete inner contour is
\[
O_t(e^{-cN+C_t/\delta}).
\tag{37}
\]
Equations (33)–(37) prove the full first-return asymptotic
\[
\boxed{
T_{N,1}
=-\frac{x^{N+1}}{1-x}e^{\Psi_N}
+O_t(e^{-5N\delta_N/4}).
}
\tag{38}
\]

Finally the scalar normalization has its complete expansion
\[
\mathsf C_N
=1+\frac{x^{N+1}}{1-x}
+O_t(\delta_N^{-2}e^{-2N\delta_N}).
\tag{39}
\]
Combining (29), (38), and (39) proves (17). The bare scalar pole and the source-dressed first return are combined before taking a modulus.

## Nonvanishing and exact coherent complement

The negative real activities in (12) have nonzero first-mode limits. At \(x\to i\),
\[
\Re\Psi_N\longrightarrow
-\sum_{m\ {\rm odd}}\frac{\widehat v_m^{(0)}}m
-2\sum_{m\equiv2\ (4)}\frac{\widehat v_m^{(0)}}m
>0.
\tag{40}
\]
Fourth multiples contribute zero to this limit. The complete convergence is uniform because the activities have a geometric envelope. Hence \(|e^{\Psi_N}|>1+c_t\) eventually, and the factor \(1-e^{\Psi_N}\) in (11) stays away from zero.

All remaining factors in \(A/D_N\) are nonzero and have logarithm \(O_t(1/\delta_N)\). This is negligible compared with \(N\delta_N\), so (11) proves the nonzero all-rank rate (13), including its oscillating factor \(i^{N+1}\).

The complement (10) obeys the exact all-degree relation
\[
\boxed{
\sum_{\mathbf k}
\prod_m(3\rho_m/4)^{k_m}
\left[
\mathcal D_{N,\mathbf k}
-\frac{\mathfrak C_N}{S_\rho}s_{\mathbf k}
\right]=0.
}
\tag{41}
\]
It remains evaluated at the original physical \(\boldsymbol\zeta\) in (10). Since the completed parallel contribution tends to zero, the upper and lower added-one native quadratic pressures of \(U_N\) are those of \(U_N^\perp\).

This is a whole coherent projection across unbounded degrees, not a low-degree deletion. It does not estimate the norm or signed value of \(U_N^\perp\), and orthogonality (41) is not a positivity assertion. The dependence of \(\rho_m\) on \(|\zeta_m|\) also means that this projection is being used on the specified native slices; it is not silently inserted into a holomorphic four-charge coefficient contour.
The exterior proof specifically uses \(\kappa(\widehat g_1)<1/6\) for the correlation source. The original physical first regular source has \(\kappa(g_1)>1\); substituting it into (26) would destroy the Gaussian margin. Thus the correlation's completed asymptotic is applied only through the exact projection identity (9), not as a replacement for the remaining physical wall.

The attempted direct Hille–Hardy norm route has a separately recorded complete kernel and modulus obstruction in [ordered-native-return.md](../tmp/ordered-native-return.md). No additional gauge-modulus estimate of that blocked class is claimed here. The new evaluated quantity is the signed full correlation (17) and its exact physical contribution (11). The remaining one-rank wall current, full native pressure, and original entropy equality are unresolved.
