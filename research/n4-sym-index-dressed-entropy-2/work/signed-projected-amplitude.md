# A completed signed Schur-projection amplitude

Date: 2026-10-28. Status: evaluated signed projection-correction asymptotic with the complete stable bath; the intermediate conditional trace remains unresolved. The derivation awaits independent review.

At the actual fifth-root regulator, the completed Schur-projection correction cancels an explicit unprojected Gaussian amplitude to exponential relative accuracy on a small macroscopic-field domain. The statement also holds after integrating over an actual inner disk of the physical auxiliary field. It retains every stable source mode and \(\delta_N=\beta/N^2\).

This evaluates the completed correction, not the small difference that gives the finite-rank conditional trace. The controlled field domain lies outside the surviving physical auxiliary annulus.

## Exact conditional function

The unit [entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. Keep
\[
 n=N^2,\quad \beta=\frac{\pi}{\sqrt{15}},\quad
 \zeta=e^{-2\pi i/5},\quad
 x_N=\zeta e^{-\delta_N},\quad \delta_N=\frac{\beta}{n},
\]
\[
 p=e^{-\beta+i\pi/5},\qquad
 u_N=v_N=\zeta^2p\,e^{\delta_N/2},\qquad q=p.
 \tag{1}
\]
The balance relation \(x_Nu_Nv_N=pq\) is exact. Write
\[
 f_{m,N}=x_N^m+g_{m,N},\qquad
 g_{m,N}=(1-x_N^m)h_{m,N},\qquad
 h_{m,N}=1-\frac{(1-u_N^m)^2}{(1-p^m)^2}.
\]
The stable conditional bath removes only the first regular mode:
\[
 d_{1,N}=x_N,\qquad d_{m,N}=f_{m,N}\quad(m\ge2),
\]
\[
 \mathcal L_N(a,b)=
 \int_{U(N)}
 \exp\left[
 a\operatorname{Tr}U+b\operatorname{Tr}U^{-1}
 +\sum_{m\ge1}\frac{d_{m,N}}m|\operatorname{Tr}U^m|^2
 \right]dU.
 \tag{2}
\]
All higher physical couplings in (2) are at their full values.

For sufficiently large \(N\), every bath coefficient satisfies
\[
 \operatorname{Re}d_{m,N}<1,\qquad
 \sum_{m\ge1}|d_{m,N}|<\infty.
 \tag{3}
\]
For nonresonant \(m\ge2\), the complete source bound imported from [finite-beta-stable-remainder.md](../../n4-sym-index-dressed-entropy/work/finite-beta-stable-remainder.md), pinned at fa83ee2, gives
\[
 \operatorname{Re}d_{m,N}
 \le e^{-\delta_Nm}\{1-0.11[1-\cos(2\pi m/5)]\}<1.
\]
For \(m=5k\), both \(p^m\) and \(u_N^m\) are real, and
\[
 1-d_{m,N}
 =(1-e^{-\delta_Nm})
       \frac{(1-u_N^m)^2}{(1-p^m)^2}>0.
 \tag{4}
\]
The first mode follows directly from \(d_{1,N}=x_N\). Absolute summability holds at each retained positive regulator. These are physical finite-rank statements; \(x_N\) is never replaced by \(\zeta\) inside an integral.

## Completed Schur projection

For two deterministic source sequences \(\mathsf a,\mathsf b\), define
\[
 \tau_N(\mathsf a,\mathsf b)
 =\int_{U(N)}
 e^{\sum_{m\ge1}
       [\mathsf a_m p_m(U)+\mathsf b_m p_{-m}(U)]}\,dU,
 \qquad
 \tau_\infty(\mathsf a,\mathsf b)
 =e^{\sum_{m\ge1}m\mathsf a_m\mathsf b_m}.
 \tag{5}
\]
With the power-sum specializations \(p_m[A]=m\mathsf a_m\) and \(p_m[B]=m\mathsf b_m\), Schur orthogonality and Cauchy give
\[
 \tau_N=\sum_{\ell(\lambda)\le N}s_\lambda[A]s_\lambda[B],
 \qquad
 \tau_\infty-\tau_N
 =\sum_{\ell(\lambda)>N}s_\lambda[A]s_\lambda[B].
 \tag{6}
\]
Thus the difference is the kernel of the complementary Schur projection. There is no conjugation of the two source specializations in (6).

Let \(\xi_m\) be independent standard complex Gaussians, and choose any square roots
\[
 c_{m,N}^2=d_{m,N}/m.
\]
Use the same root in both fields:
\[
 \mathsf a_m=a\,\mathbf1_{m=1}+c_{m,N}\xi_m,\qquad
 \mathsf b_m=b\,\mathbf1_{m=1}+c_{m,N}\overline{\xi_m}.
 \tag{7}
\]
At each fixed \(N\), Gaussian decoupling proves
\[
 \mathbb E\,\tau_N(\mathsf a,\mathsf b)=\mathcal L_N(a,b).
 \tag{8}
\]
The expectation of the complete unprojected kernel is also absolutely convergent by (3). Its exact value is
\[
 \mathcal U_N(a,b)
 :=\mathbb E\,\tau_\infty(\mathsf a,\mathsf b)
 =\left[\prod_{m\ge1}(1-d_{m,N})^{-1}\right]
       \exp\left(\frac{ab}{1-x_N}\right).
 \tag{9}
\]

For clarity about the infinite sequences, \(\sum_m\sqrt{|d_{m,N}|/m}<\infty\) at every fixed positive regulator. The finite-rank integral is dominated by an exponential linear in a summable weighted Gaussian norm, so \(\mathbb E|\tau_N|<\infty\). For \(\tau_\infty\), the quadratic Gaussian terms have coefficients \(\operatorname{Re}d_{m,N}<1\), and the tail is summable; its first-mode linear terms are integrable as well. Hence \(\mathbb E|\tau_\infty|<\infty\). The coherent specializations have finite weighted square norm almost surely, making (6) a well-defined pointwise kernel identity.

Define the completed correction by
\[
 \boxed{
 \Delta_N(a,b)
 :=\mathbb E\,[\tau_\infty(\mathsf a,\mathsf b)
                         -\tau_N(\mathsf a,\mathsf b)]
 =\mathcal U_N(a,b)-\mathcal L_N(a,b).}
 \tag{10}
\]
The Schur sum in (6) is completed before its Gaussian expectation. No interchange with the individual forbidden-shape expectations is asserted. In particular, the raw power-sum geometric trace is not claimed absolutely convergent: the physical second bath coefficient can have modulus larger than one. Equation (9) is the exact stable Gaussian product, and agrees with the meromorphic continuation from the usual small-coupling trace domain.

## Explicit unprojected amplitude

The entire higher-mode product in (9) simplifies without truncation:
\[
 \mathcal U_N(a,b)=
 \frac{\mathcal A_N}{(x_N;x_N)_\infty}
       \exp\left(\frac{ab}{1-x_N}\right),
\]
\[
 \mathcal A_N=
 \left[\frac{(p^2;p)_\infty}
              {(u_N^2;u_N)_\infty}\right]^2
 \longrightarrow
 \mathcal A_*=
 \left[\frac{(p^2;p)_\infty}
              {((\zeta^2p)^2;\zeta^2p)_\infty}\right]^2
 \ne0.
 \tag{11}
\]
The products are nonzero because their nomes have modulus less than one. The first regular mode is absent in (2), which is why the products in \(\mathcal A_N\) start at \(m=2\).

An elementary root estimate gives
\[
 \log |(x_N;x_N)_\infty^{-1}|
 =\frac{\pi^2}{150\delta_N}
       +O(\log(1/\delta_N))
 =\frac{\beta}{10}n+O(\log N).
 \tag{12}
\]
Indeed,
\[
 \log |(x;x)_\infty^{-1}|
 =\operatorname{Re}\sum_{k\ge1}\frac{x^k}{k(1-x^k)}.
\]
For \(k=5j\), the summand is \(1/[5j(e^{5\delta j}-1)]\). The difference \(1/(25\delta j^2)-1/[5j(e^{5\delta j}-1)]\) is nonnegative and at most
\[
 \frac1{5j}\min\{1,(5\delta j)^{-1}\}.
\]
Splitting at \(j\asymp1/\delta\) bounds the sum of differences by \(O(\log(1/\delta))\). For \(5\nmid k\), the denominator is bounded away from zero uniformly along the radius, and the entire contribution is \(O(\sum e^{-\delta k}/k)=O(\log(1/\delta))\). This proves (12).

For independent macroscopic fields \(a=NA,\ b=NB\), (11)–(12) imply, uniformly on compact field sets,
\[
 \frac1n\log|\mathcal U_N(NA,NB)|
 =\frac{\beta}{10}
      +\operatorname{Re}\frac{AB}{1-\zeta}
      +O\left(\frac{\log N}{n}\right).
 \tag{13}
\]
The explicit finite-\(N\) expression (11) keeps its complex phase. Only its modulus is estimated in (12)–(13).

## Evaluated signed correction

The complete stable-bath theorem also supplies
\[
 |\mathcal L_N(a,b)|
 \le\mathfrak B_N
 \exp\left[\frac{|a+\overline b|^2}{4\kappa_0}\right],
 \qquad \kappa_0=\frac{69}{100},
 \qquad \log\mathfrak B_N=O(N\log(N+1)).
 \tag{14}
\]
For example, the imported prefactor can be taken as
\[
 \mathfrak B_N=
 \frac1{N!}\exp\left[
 -N\log(1-e^{-\delta_N})
 +\delta_N\binom N2+0.611\,\delta_N^2n\right].
\]
This upper estimate retains every stable mode at the physical coupling. It is not a relative approximation to a scalar-only conditional function.

Define the open field domain
\[
 \mathscr U=
 \left\{(A,B)\in\mathbb C^2:
 \Gamma(A,B):=
 \frac{\beta}{10}
 +\operatorname{Re}\frac{AB}{1-\zeta}
 -\frac{|A+\overline B|^2}{4\kappa_0}>0\right\}.
 \tag{15}
\]
For a compact set \(K\Subset\mathscr U\), let \(\gamma_K=\inf_K\Gamma>0\). Combining the actual conditional upper bound (14) with the explicit amplitude (11) gives
\[
 \boxed{
 \frac{\Delta_N(NA,NB)}{\mathcal U_N(NA,NB)}
 =1+O_K\left(
 e^{-\gamma_Kn+C_KN\log(N+1)}\right),
 \qquad (A,B)\in K.}
 \tag{16}
\]
In particular the completed correction is eventually nonzero, through every integer rank, and
\[
 \lim_{N\to\infty}\frac1n
       \log|\Delta_N(NA,NB)|
 =\frac{\beta}{10}
      +\operatorname{Re}\frac{AB}{1-\zeta}.
 \tag{17}
\]

This is an asymptotic for the signed, completed projection amplitude (10). The identity
\(\mathcal L_N=\mathcal U_N-\Delta_N\) then requires exponential relative cancellation. Equations (16)–(17) do not evaluate that small difference.

A concrete macroscopic-field segment is \(A=B=s\), \(0\le s\le1/4\). Since \(\operatorname{Re}(1-\zeta)^{-1}=1/2\),
\[
 \Gamma(s,s)
 =\frac{\beta}{10}
   -s^2\left(\frac1{\kappa_0}-\frac12\right)
 \ge\frac{\beta}{10}-\frac{131}{2208}
 >\frac1{50}.
 \tag{18}
\]
Thus
\[
 \boxed{
 \Delta_N(Ns,Ns)=
 \frac{\mathcal A_N}{(x_N;x_N)_\infty}
 e^{ns^2/(1-x_N)}
 \left[1+O\left(e^{-n/50+CN\log(N+1)}\right)\right]}
 \tag{19}
\]
uniformly on that segment and on sufficiently small compact complex neighborhoods of it.

The normalized ratio in (16) is analytic in \(A,B\). Cauchy's estimate on a slightly larger compact subset of \(\mathscr U\) therefore controls every fixed derivative with the same exponentially small type of error. In particular, on each smaller compact set,
\[
 \frac1n\partial_A\log\Delta_N(NA,NB)
 =\frac{B}{1-x_N}
       +O\left(e^{-\gamma n+CN\log(N+1)}\right),
\]
\[
 \frac1n\partial_A\partial_B\log\Delta_N(NA,NB)
 =\frac1{1-x_N}
       +O\left(e^{-\gamma n+CN\log(N+1)}\right).
 \tag{20}
\]
These are controlled derivatives of the completed correction, not derivatives of \(\log\mathcal L_N\).

## Actual auxiliary-field inner disk

The first regular physical mode is restored by the exact Gaussian average with
\[
 c_N^2=g_{1,N},\qquad
 a=c_N\xi,\qquad b=c_N\overline\xi.
 \tag{21}
\]
The same complex square root occurs in both fields. On \(\xi=N\eta\), the unprojected conditional amplitude is exactly
\[
 \mathcal U_N(Nc_N\eta,Nc_N\overline\eta)
 =\frac{\mathcal A_N}{(x_N;x_N)_\infty}
       e^{n h_{1,N}|\eta|^2}.
 \tag{22}
\]
The finite [constant certificate](signed-projected-amplitude-certificate.py) and its saved [output](signed-projected-amplitude-certificate.json) prove
\[
 \operatorname{Re}h_{1,*}<\frac34,\qquad
 |\operatorname{Re}\sqrt{g_{1,*}}|<\frac{19}{10},
 \qquad \frac{\beta}{10}>\frac{81}{1000}.
 \tag{23}
\]
Continuity gives these strict first two bounds at all sufficiently large retained regulators. Also the physical radius estimate \(t=9/20\) gives \(|h_{1,N}|\le9\).

For \(|\eta|\le1/20\), (14) and (22) yield a pointwise version of (16) with relative gap at least
\[
 \frac{\beta}{10}
 -\frac{9+(19/10)^2/\kappa_0}{400}
 =\frac{\beta}{10}-\frac{491}{13800}
 >\frac9{200}.
 \tag{24}
\]

The completed physical-field disk integral is even more explicit. Define
\[
 \mathcal L_N^{\mathrm{in}}
 =\frac1\pi\int_{|\xi|\le N/20}
       e^{-|\xi|^2}\mathcal L_N(c_N\xi,c_N\overline\xi)\,d^2\xi,
\]
and define \(\mathcal U_N^{\mathrm{in}}\) and \(\Delta_N^{\mathrm{in}}\) by replacing \(\mathcal L_N\) with \(\mathcal U_N\) and \(\Delta_N\). Their exact relation is
\(\Delta_N^{\mathrm{in}}=\mathcal U_N^{\mathrm{in}}-\mathcal L_N^{\mathrm{in}}\). Radial integration of (22) gives
\[
 \boxed{
 \mathcal U_N^{\mathrm{in}}
 =\frac{\mathcal A_N}{(x_N;x_N)_\infty}
 \frac{1-\exp[-(1-h_{1,N})n/400]}{1-h_{1,N}}.}
 \tag{25}
\]
It is nonzero for all sufficiently large ranks, and has raw pressure \(\beta/10\). The bracket approaches one with error at most \(e^{-n/1600}\), by (23).

For the actual finite-rank disk, let
\(\chi_N=|\operatorname{Re}c_N|\). Since
\(|a+\overline b|=2\chi_N|\xi|\), (14) proves
\[
 |\mathcal L_N^{\mathrm{in}}|
 \le\mathfrak B_N\frac n{400}
       \exp\left(\frac{73}{6900}n\right),
 \tag{26}
\]
using
\[
 \frac{(19/10)^2/\kappa_0-1}{400}
 =\frac{73}{6900}.
\]
The evaluated gap is
\[
 \frac{\beta}{10}-\frac{73}{6900}
 >\frac7{100}.
\]
Therefore the actual signed completed disk correction obeys
\[
 \boxed{
 \Delta_N^{\mathrm{in}}
 =\mathcal U_N^{\mathrm{in}}
 \left[1+O\left(
       e^{-7n/100+CN\log(N+1)}\right)\right].}
 \tag{27}
\]
Its leading complex amplitude is the explicit physical product and exponential in (25); the root regulator and the whole stable bath remain present.

To restore the original \(SU(N)\) physical auxiliary integral, multiply all three disk quantities by the same exact factor
\[
 S_N=(1-x_N)\exp\left(-\sum_{m\ge1}\frac{g_{m,N}}m\right).
 \tag{28}
\]
This factor is uniformly bounded and bounded away from zero near the retained root. Hence it preserves (27), its relative error, and its pressure.

The disk \(|\xi|\le N/20\) lies strictly inside the already excluded small-field region \(|\xi|<N/2\). It does not intersect the unresolved physical auxiliary annulus. Thus (27) is a completed signed amplitude evaluation, but supplies no leading amplitude for the surviving intermediate sector.

## Certificate and remaining problem

The finite fixed-constant calculation is reproduced by
~~~sh
uv run research/n4-sym-index-dressed-entropy-2/work/signed-projected-amplitude-certificate.py --output research/n4-sym-index-dressed-entropy-2/work/signed-projected-amplitude-certificate.json
~~~
Its output is PASS at 256-bit Arb precision. It proves the strict constants in (18), (23), (24), and (27). The complete stable-bath bound is imported from the pinned source and is not independently re-certified.

The correction in (10) has a genuine convergent Gaussian interpretation at the actual physical bath, even though a raw geometric power-sum trace does not. The exact finite-rank projection is responsible for cancellation of the unprojected pressure \(\beta/10\), already at zero field and throughout the displayed macroscopic-field domain.

The small difference \(\mathcal L_N\), its signed amplitude in the surviving gauge sector, and the full physical auxiliary annulus remain unevaluated. No new coefficient lower bound, equality region, or counterexample is established.
