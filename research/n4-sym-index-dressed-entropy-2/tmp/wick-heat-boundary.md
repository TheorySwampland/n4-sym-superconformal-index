# Boundary data required by the physical Wick heat flow

Date: 2026-10-28. Status: a quantitative nonclosure result for the actual physical bath operator, not a signed asymptotic of the physical Haar integral. No independent review was performed.

The first-field boundary function, even when known exactly at every field value, does not determine the leading response to the physical higher-mode bath on the class of gauge moment states surviving the current exclusions. Two explicit strictly positive densities have the same first trace and complete real gauge energy above the comparison. Their common-phase orbit measures have identical first-field functions. The complete physical bath separates their logarithmic amplitudes by more than \(39/4000\) on the \(N^2\) scale, uniformly throughout the retained physical field annulus. This difference is already retained by \(B\le4N^2\).

There is an analogous nonclosure for every fixed finite collection of linear source flows. It is proved below with an explicit positive pressure gap. These are operator tests using legal gauge spectra. They do not identify those orbit measures with the actual scalar Cauchy measure or imply a lower bound for its signed Haar integral.

## Physical operator and boundary

The root repository guide, the unit [entry](../ENTRY.md), both input files, and the current report were read in full. The actual conditional source and full-bath degree deletion are [unstable-laplace.md](../work/unstable-laplace.md) and [integrable-signed-trace.md](../work/integrable-signed-trace.md). The old stable-remainder estimates are adopted at their recorded status and are not rerun.

Use the positive-root orientation

\[
 \zeta=e^{2\pi i/5},\quad \beta=\frac{\pi}{\sqrt{15}},\quad
 p=e^{-\beta-i\pi/5},\quad
 t_N=\zeta e^{-\beta/N^2},\quad
 v_N=p\zeta^2e^{\beta/(2N^2)},
\]
\[
 g_{m,N}=(1-t_N^m)
 \left[1-\frac{(1-v_N^m)^2}{(1-p^m)^2}\right],
 \qquad c_{m,N}=\frac{g_{m,N}}m,\quad m\ge2.
 \tag{1}
\]

The scalar regulator and every physical bath coefficient remain exact. The macrofield in the conditional integral is

\[
 A_N=B_N=N\sqrt{g_{1,N}y},
 \qquad \frac14\le y\le16,
 \tag{2}
\]

where the square root has positive real part.

For a finite measure \(\mu_N\) on \(U(N)\), define its full linear-source boundary function

\[
 F_N^{\mu}(A,B;\mathbf u,\mathbf v)
 =\int e^{AP_1+BP_{-1}}
 e^{\sum_{m\ge2}(u_mP_m+v_mP_{-m})}\,d\mu_N(U),
 \qquad P_m=\operatorname{Tr}U^m.
 \tag{3}
\]

The physical bath operator is precisely

\[
 \mathcal H_{N,c}F
 =\left.
 \exp\left(\sum_{m\ge2}c_{m,N}
             \partial_{u_m}\partial_{v_m}\right)F
 \right|_{\mathbf u=\mathbf v=0}.
 \tag{4}
\]

The integral of \(e^{\sum_{m\ge2}c_{m,N}|P_m|^2}\) against (3) is an exact realization of (4). The operator is the one in the complete Wick-Toda equation; no scalar or one-mode substitute is made.

For rescaled fields \(u_m=NU_m,v_m=NV_m\), its heat generator is \(N^{-2}\sum_m c_{m,N}\partial_{U_m}\partial_{V_m}\). A putative leading Hamilton–Jacobi expression consequently needs the transverse gradients of the boundary amplitude. The following result shows that these missing gradients change the leading pressure, rather than merely a prefactor.

## Two retained density profiles

Set

\[
 r=\frac7{10},\qquad b_- =\frac{11}{50},\qquad
 b_+=\frac7{25},
 \qquad
 d\rho_b(\theta)
 =\frac{1+2r\cos\theta+2b\cos2\theta}{2\pi}\,d\theta.
 \tag{5}
\]

These densities are strictly positive. Writing \(x=\cos\theta\), their numerators are \(4bx^2+2rx+1-2b\), whose global minima are

\[
 \min q_{b_-}=\frac7{2200},\qquad
 \min q_{b_+}=\frac1{400}.
 \tag{6}
\]

Their moments are

\[
 \rho_1=r,\qquad \rho_2=b_\pm,\qquad
 \rho_m=0\quad(m\ge3).
 \tag{7}
\]

Thus both first traces lie strictly in the actual retained gauge interval \(2/3<|\rho_1|<49/50\). They also remain above the real-action threshold. Put \(a_m=\operatorname{Re}(f_m(0)-1)\), and use the already certified bounds

\[
 a_1>\frac{547}{200},\qquad
 a_2>-\frac{2461}{1000},\qquad P_*<\frac{1217}{1000}.
\]

The complete real gauge energies are finite sums, with no missing Fourier tail:

\[
 E_b=a_1r^2+\frac{a_2}{2}b^2
 >\frac{547}{200}\frac{49}{100}
  -\frac{2461}{2000}\frac{49}{625}
 =\frac{3109197}{2500000}
 =1.2436788>P_*.
 \tag{8}
\]

In particular, the nonclosure below is not explained by choosing profiles already discarded by the available low/high trace or real-energy thresholds.

## Exact finite-rank boundary agreement

There are determinant-one empirical spectra \(U_N^\pm\) through every sufficiently large integer rank such that

\[
 \frac{P_1(U_N^\pm)}N=r\quad\hbox{exactly},
 \qquad \frac{P_m(U_N^\pm)}N\longrightarrow\rho_m^\pm
 \quad\hbox{for each fixed }m.
 \tag{9}
\]

Here is a construction that also extends to finitely many matched moments. Choose positive-angle quantiles of an even strictly positive density and include each eigenangle together with its negative. At odd rank include one eigenvalue (1). The empirical moments converge, and each fixed moment has error \(O(N^{-1})\). The deformation

\[
 \theta\longmapsto\theta+s\sin\theta
\]

preserves the paired angles and determinant one. The derivative of the normalized first moment tends to
\(-\int\sin^2\theta\,d\rho_b=-(1-b)/2\ne0\).
The inverse function theorem therefore supplies \(s_N=O(N^{-1})\) enforcing the exact first equality in (9). No sampling or numerical construction is needed.

Let \(\mu_N^\pm\) be the common-phase orbit measure of this spectrum:

\[
 \int F\,d\mu_N^\pm
 =\frac1{2\pi}\int_0^{2\pi}F(e^{i\phi}U_N^\pm)\,d\phi.
 \tag{10}
\]

One may also average each orbit over conjugation without changing any trace. These are probability measures, invariant under common scalar multiplication, and their first-field functions agree exactly:

\[
 \boxed{
 F_N^{\mu^+}(A,B;\mathbf0,\mathbf0)
 =F_N^{\mu^-}(A,B;\mathbf0,\mathbf0)
 =I_0(2rN\sqrt{AB}).}
 \tag{11}
\]

Consequently all first-field values and all of their derivatives agree, not merely finitely many boundary jets.

The physical bath is constant on either common-phase orbit. Define the exact finite-regulator energy

\[
 Q_N^\pm=\sum_{m\ge2}c_{m,N}
             \left|\frac{P_m(U_N^\pm)}N\right|^2.
 \tag{12}
\]

Uniform exponential decay of the physical coefficients, including after multiplication by \(\Lambda_m=e^{2(m-1)/5}\), and (9) give

\[
 Q_N^\pm\longrightarrow c_2(0)b_\pm^2.
 \tag{13}
\]

The actual complete heat responses therefore have the exact form

\[
 \mathcal H_{N,c}F_N^{\mu^\pm}(A,B)
 =e^{N^2Q_N^\pm}I_0(2rN\sqrt{AB}).
 \tag{14}
\]

At the fields (2), the Bessel argument remains in a fixed closed subsector of the right half-plane. The ordinary complex asymptotic [DLMF 10.40.1](https://dlmf.nist.gov/10.40#E1) thus evaluates the full signed response, uniformly for \(1/4\le y\le16\):

\[
 \mathcal H_{N,c}F_N^{\mu^\pm}(A_N,B_N)
 =\frac{
 \exp\{N^2[Q_N^\pm+2r\sqrt{g_{1,N}y}]\}}
 {\sqrt{4\pi rN^2\sqrt{g_{1,N}y}}}
 [1+O(N^{-2})].
 \tag{15}
\]

This retains the complex phase and gives eventual nonvanishing of these test responses. Their ratio is simpler and exact already in (14):

\[
 \lim_N\frac1{N^2}
 \log\left|
 \frac{\mathcal H_{N,c}F_N^{\mu^+}(A_N,B_N)}
      {\mathcal H_{N,c}F_N^{\mu^-}(A_N,B_N)}
 \right|
 =\frac3{100}\operatorname{Re}c_2(0)
 <-\frac{39}{4000}.
 \tag{16}
\]

For the last inequality, the existing mode bound gives \(a_2<-123/50\), while \(d_2=(5+\sqrt5)/4<181/100\). Since \(\operatorname{Re}c_2=(a_2+d_2)/2\), it follows that \(\operatorname{Re}c_2<-13/40\). The complex logarithmic ratio on the branch fixed by scaling the bath from zero is \((3/100)c_2(0)\).

The complete physical SU factor is common to both test responses and leaves (16) unchanged. Restoring the first regular quadratic source by its exact Gaussian average also leaves this ratio unchanged.

## Survival of the retained bath cutoff

Let \(n=N^2\) and let \(\mathcal P_{4n}\) be the actual weighted bath section from the parent note. Its pointwise error is

\[
 |e^{nQ_N}-\mathcal P_{4n}(U_N)|
 \le e^{-\frac25(4n+1)}
 \exp\left[n\sum_{m\ge2}\Lambda_m|c_{m,N}|
                   |\rho_{m,N}|^2\right].
 \tag{17}
\]

For both profiles in (5), the limiting weighted sum is \(\Lambda_2|c_2(0)|b_\pm^2\). The stable estimate gives \(\Lambda_2|c_2(0)|<89/100\), and \(b_\pm^2<2/25\). It also gives \(|c_2(0)|<89/100\). Hence

\[
 \limsup_N\frac1n\log
 \left|e^{-nQ_N^\pm}\mathcal P_{4n}(U_N^\pm)-1\right|
 <-\frac85+2\frac{89}{100}\frac2{25}
 =-1.4576<-\frac75.
 \tag{18}
\]

Thus the retained (B\le4N^2) array has the same nonzero signed test amplitudes (15), with additional relative error \(O(e^{-7N^2/5})\). In particular, the pressure separation (16) is not supplied by the already removed high-bath-degree tail.

Equation (16) is a quantitative leading nonclosure. Any proposed pressure prescription whose input is only the common first-field function (11), the physical coefficients, and the stated universal gauge constraints gives the same answer on these two inputs. It consequently has absolute pressure error at least \(39/8000\) on one of them. The actual scalar Cauchy kernel carries more information than (11); this result does not exclude using that full kernel.

## Any fixed finite source collection

The same construction is not restricted to a missing second mode. Fix (M\ge2), choose \(L>M\) with \(L\equiv7\pmod{10}\), and put \(\varepsilon=1/400\). Compare

\[
 d\rho^{(0)}=\frac{1+\frac75\cos\theta+\frac12\cos2\theta}{2\pi}\,d\theta,
\]
\[
 d\rho^{(1)}=\frac{1+\frac75\cos\theta+\frac12\cos2\theta
                       +2\varepsilon\cos L\theta}{2\pi}\,d\theta.
 \tag{19}
\]

The first numerator has minimum \(1/100\), and the second has minimum at least \(1/200\). They share all moments through (M), while \(\rho_L^{(0)}=0\) and \(\rho_L^{(1)}=\varepsilon\). Their complete real gauge energies remain above the comparison. The base energy is larger than \(202119/160000\), and the added mode changes it by at most
\(4\varepsilon^2/L\le1/280000\), because \(|a_L|<4\). Both energies are consequently larger than \(63/50=1.26>P_*\).

One can match the first (M) empirical traces exactly. Replace the single sine deformation above by

\[
 \theta\longmapsto\theta+\sum_{j=1}^M s_j\sin(j\theta).
 \tag{20}
\]

Its derivative on the (k)-th cosine moment is
\(-k\int\sin(k\theta)\sin(j\theta)\,d\rho\).
The Gram matrix is positive definite for a strictly positive density. The inverse function theorem supplies (\mathbf s_N=O(N^{-1})) that sets every first-(M) moment to the common target. The common-phase orbit measures therefore have identical generating functions for every choice of linear source fields in modes (1,\ldots,M).

The sign of the actual omitted physical coefficient is explicit. Let

\[
 R=e^{-\beta},\quad \omega=\zeta^{-1},\quad
 A=\frac{5+\sqrt5}{2},\quad
 B=\frac{15+\sqrt5}{4},\quad
 C=\frac{3\sqrt5-5}{2},\quad
 \chi=\cos(2\pi/5).
\]

For real (s), direct multiplication by the conjugate denominator gives

\[
 \operatorname{Re}\left{
 (1-\omega^3)
 \left[1-\frac{(1-s\omega^2)^2}{(1-s\omega)^2}\right]
 \right}
 =\frac{-As+Bs^2-Cs^3+As^4}{(1-2\chi s+s^2)^2}.
 \tag{21}
\]

At (L\equiv7\pmod{10}), one has (p^L=-R^L\omega), (v_0^L=-R^L\omega^2), and (\zeta^L=\omega^3). Thus (s=-R^L). Since (L\ge7), (R^L<1/5), and every term in the numerator after this substitution is positive. In particular,

\[
 \operatorname{Re}g_L(0)
 >\frac{(7/2)R^L}{(6/5)^4}
 =\frac{4375}{2592}R^L
 >\frac32R^L,
\]
\[
 \boxed{
 \operatorname{Re}c_L(0)\,\varepsilon^2
 >\frac{3e^{-\beta L}}{320000L}>0.}
 \tag{22}
\]

This is a positive physical heat-response pressure absent from every first-(M) source boundary value. The scalar first-field slice is still the explicit Bessel function (11), and its common physical-annulus asymptotic is unchanged. The proof of (18) also applies: the sum of squares of the only nonzero bath moments is \(1/16+1/160000<2/25\). Hence the complete retained array preserves the positive gap (22), with relative error (O(e^{-7N^2/5})).

The hidden-mode factor is (\exp[N^2c_L(0)\varepsilon^2+o(N^2)]). If only (K_N=o(N^2)) of its Taylor contractions are retained, then

\[
 \frac1{N^2}\log\left|
 \sum_{k=0}^{K_N}\frac{(N^2z)^k}{k!}\right|\le o(1)
 \quad\hbox{for fixed }z,
 \tag{23}
\]

because its absolute logarithm is bounded by
\(O(K_N[1+\log(N^2/K_N)]+\log(K_N+1))=o(N^2)\).
At (z=c_L(0)\varepsilon^2), the full exponential instead has the strictly positive rate (22). Thus finitely many or subquadratically many contractions cannot recover this leading response, even though the actual quadratic weighted cutoff does retain it.

## Scope

The boundary measures above are positive and satisfy the common-phase symmetry, the actual intermediate first-trace constraint, and a complete real gauge energy above the comparison. The heat operator, scalar regulator, all bath coefficients, and physical macrofield annulus are the original ones. No arbitrary bath coefficient is substituted, no omitted tail supplies the pressure difference, and no zero of a test amplitude is used.

These facts show that replacing the transverse data of the complete Wick equation by any fixed collection of scalar source-flow boundary values loses leading information on the surviving class. They do not prove that the physical Haar amplitude actually realizes either test pressure. A usable asymptotic must control the full physical scalar kernel at macroscopic higher fields, or supply a separate theorem selecting and controlling its transverse gradients and Gaussian contour. Its first-field scalar asymptotic and the stable-bath total-variation estimate alone do not furnish those data.

No numerical saddle search, finite-rank sampling, or independent review was performed. All new constants above are elementary rational inequalities; the physical first and second mode bounds are inherited from the current certified input.
