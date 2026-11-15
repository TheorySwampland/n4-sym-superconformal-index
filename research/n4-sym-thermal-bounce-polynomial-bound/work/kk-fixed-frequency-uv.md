# Fixed-frequency ultraviolet control of the momentum cycle

## Result

The remaining large-momentum arc can be removed at every fixed upper-half-plane frequency, for both the classical exterior response and the formal first protected insertion. This is a fixed-frequency result; its constants are not uniform as $|\omega|\to\infty$ or $\operatorname{Im}\omega\to0$.

Let $\mathcal K\Subset\{\operatorname{Im}\omega>0\}$, fix $\beta>0$, and use the unit-vacuum retarded convention of [kk-boundary-resonance.md](kk-boundary-resonance.md). Write

\[
G_R=G_R^{(0)}+\gamma G_R^{(1)}+O_{\rm formal}(\gamma^2).
\]

For $-\pi/4\leq\arg k\leq0$, uniformly for $\omega\in\mathcal K$ and sufficiently large $|k|$,

\[
\boxed{
\partial_\omega^5G_R^{(0)}(\omega,k)
=-\frac{15\pi^2\omega}{k^4}+O_{\mathcal K}(|k|^{-6}),
\qquad
\partial_\omega^5G_R^{(1)}(\omega,k)
=O_{\mathcal K}(|k|^{-6}).
}
\tag{1}
\]

Frequency derivatives are taken at fixed physical $k$. Standard local counterterm polynomials have been removed or annihilated by these derivatives. The first-order coefficient includes the full completed probe insertion and the fixed-temperature dilation; it is not a computation in a stand-in scalar theory.

Consequently the clockwise circular momentum arc obeys

\[
\boxed{
\left|\int_{\mathrm{arc}(K,\vartheta)}k^2\partial_\omega^5G_R^{(0)}\,dk\right|
\leq C_{\mathcal K}K^{-1},
\quad
\left|\int_{\mathrm{arc}(K,\vartheta)}k^2\partial_\omega^5G_R^{(1)}\,dk\right|
\leq C_{\mathcal K}K^{-3},
}
\tag{2}
\]

for $-\pi/4\leq\vartheta\leq0$. Combined with the finite-pole-free cycle in [local-momentum-cycle.md](local-momentum-cycle.md), this closes the noncompact spatial rotation of the fifth-frequency-derivative response at fixed frequency. It does not justify exchanging the local momentum integral with the correlated large-$\omega$ core limit.

## Actual exterior equation and horizon matching

Put $z=1/r$, $a=r_h^4$, $f(z)=1-az^4$, and $z_h=1/r_h$. The actual uncorrected $\Delta=3$ mode satisfies

\[
\partial_z(fz^{-3}\partial_zK)
+\left(\frac{\omega^2}{f}z^{-3}-k^2z^{-3}+3z^{-5}\right)K=0,
\qquad K(z)=z+O(z^3\log z).
\tag{3}
\]

The source-normalized solution is ingoing at $z_h$. Introduce a screening coordinate and Liouville field,

\[
x=\int_0^z\frac{du}{\sqrt{f(u)}},\qquad
\ell=x(z_h)<\infty,\qquad
u=f^{1/4}z^{-3/2}K.
\tag{4}
\]

Then

\[
-\nu_{xx}+V_\omega(x)\nu=-k^2\nu,
\qquad
V_\omega=\frac{3f}{4z^2}-\frac{a^2z^6+\omega^2}{f}.
\tag{5}
\]

At the boundary and horizon, respectively,

\[
V_\omega=\frac{3}{4x^2}-\omega^2
-\frac{3a}{5}x^2-a\omega^2x^4+O_{\mathcal K}(x^6),
\tag{6}
\]

\[
V_\omega=\frac{\mu^2-1/4}{(\ell-x)^2}+O_{\mathcal K}(1),
\qquad \mu=-\frac{i\omega}{2r_h},\quad\operatorname{Re}\mu>0.
\tag{7}
\]

The ingoing choice is $\nu\sim(\ell-x)^{1/2+\mu}$. The uniform endpoint construction is given separately in [exterior-bessel-matching.md](exterior-bessel-matching.md). Its essential points are that the local regular solution is a Volterra perturbation of $\sqrt{\ell-x}\,I_\mu(k(\ell-x))$, the bounded middle potential has a uniform large-$k$ transfer expansion, and the resulting source coefficient is nonzero. In horizon units, its leading coefficient is

\[
A_{\rm in}
=\frac{2^\mu\Gamma(1+\mu)}\pi
k^{-\mu-1}e^{k\ell}[1+O_{\mathcal K}(k^{-1})].
\tag{8}
\]

The compact set of indices has $\operatorname{Re}\mu>0$, and $\Gamma(1+\mu)$ is bounded away from zero there. Thus no exponentially small denominator is assumed away. A fixed boundary collar may be replaced by a half-line problem with a smooth cutoff of its regular potential; the change in its source-normalized response is exponentially small in $\operatorname{Re}k$. The same statement holds for each fixed frequency derivative by analytic parameter dependence and Cauchy's formula.

This construction works on every fixed closed subsector of $\operatorname{Re}k>0$. We use a slightly larger sector than $[-\pi/4,0]$ when applying $k$-derivative estimates below. All frequency compact sets are likewise enlarged slightly while remaining in the upper half-plane.

## Source-normalized boundary estimate

Choose the square root

\[
p=(k^2-\omega^2)^{1/2},\qquad p/k\longrightarrow1.
\tag{9}
\]

For $\omega$ in an enlarged compact set and large $|k|$, $|p|\asymp|k|$ and $\operatorname{Re}p\geq c|k|$. Write the cutoff boundary potential as

\[
V_\omega=\frac{3}{4x^2}-\omega^2+U_\omega(x),
\quad |U_\omega(x)|\leq C_{\mathcal K}x^2,
\quad U_\omega\text{ smooth and compactly supported}.
\tag{10}
\]

Near zero it has the expansion in (6). The cutoff is fixed independently of $(\omega,k)$ and leaves a smaller boundary collar unchanged.

The source-one Bessel solution is $\nu_0(x)=p\sqrt{x}K_1(px)$. The positive half-line Green kernel regular at zero and recessive at infinity is

\[
\mathcal G_p(x,s)=\sqrt{xs}\,
I_1(p\min(x,s))K_1(p\max(x,s)).
\tag{11}
\]

Its normalization follows from the [modified Bessel Wronskian](https://dlmf.nist.gov/10.28.E2). The cutoff solution is the source-normalized integral equation

\[
\boxed{\nu=\nu_0-\mathcal G_p(U_\omega\nu).}
\tag{12}
\]

This normalization matters. A recessive solution normalized only at infinity can acquire an $O(k^{-1})$ overall transport factor. Dividing by its boundary source, equivalently using (12), removes that factor before estimating the response.

Here is a quantitative weighted estimate. Let $t=|p|x$. The scaled Green kernel $g_\theta(t,u)=|p|\mathcal G_p(t/|p|,u/|p|)$, with $\theta=\arg p$, has uniform bounds

\[
|g_\theta(t,u)|\leq C
\begin{cases}
\min(t,u)^{3/2}\max(t,u)^{-1/2},&\max(t,u)\leq1,\\
e^{-c_0|t-u|},&\min(t,u)\geq1,\\
\min(t,u)^{3/2}e^{-c_0\max(t,u)},&\min(t,u)\leq1\leq\max(t,u).
\end{cases}
\tag{13}
\]

The large-argument bounds and their derivatives are the standard [uniform Bessel estimates inside the right half-plane](https://dlmf.nist.gov/10.40). Their constants can be chosen with $c_0$ below the minimum cosine of the enlarged sector. Small-argument series provide the first line. No continuation through the imaginary-$p$ axis is used.

For $0<c<c_0$, use a source weight with behavior $t^{-1/2}$ at zero and $e^{-ct}$ at infinity, and a response weight with behavior $t^{3/2}$ at zero and $(1+t)^M e^{-ct}$ at infinity. Equation (13) shows that $\mathcal G_pU_\omega$ has operator norm $O_{\mathcal K}(|p|^{-2})$ on either weighted space. The two factors $|p|^{-1}$ come from the kernel and $ds$. For its first action on $\nu_0$, the additional bound $U_\omega(s)=O(s^2)$ gives two further inverse powers. Therefore the convergent Neumann series in (12) yields

\[
|\nu-\nu_0|
\leq C|p|^{-7/2}t^{3/2}(1+t)^M e^{-ct},
\tag{14}
\]

with the corresponding differentiated estimate. For example, when $t<1$, the portion $u>t$ of the first insertion is bounded by $Ct^{3/2}\int_t^1u\,du$, while $u<t$ is smaller. This explicitly controls the resonant endpoint without an assumed thermal OPE.

The coordinate and field conversion is $x=z+az^5/10+O(z^9)$ and $K=f^{-1/4}z^{3/2}\nu$. Combining (14) with that conversion and the exponentially small horizon-matching error gives, on a fixed small collar $0<z\leq z_*$,

\[
K_0(z)=pz^2K_1(pz),\qquad t=|k|z,
\]

\[
\boxed{\begin{aligned}
|K-K_0|&\leq C|k|^{-5}t^3(1+t)^M e^{-ct},\\
|\partial_zK-\partial_zK_0|&\leq C|k|^{-4}t^2(1+t)^M e^{-ct}.
\end{aligned}}
\tag{15}
\]

Constants and the unimportant finite integer $M$ are uniform on the stated compact frequency set and momentum sector. Differentiating (11) proves the second estimate; it does not follow by differentiating an inequality. The exact source and logarithmic source coefficient agree in $K$ and $K_0$, so their difference begins with the normalizable $z^3$ coefficient.

Outside the collar, the normalized solution and its radial derivative are bounded by $|k|^M e^{-c|k|}$ times their regular horizon powers. Near the horizon, $K$ carries $(z_h-z)^{-i\omega/(4r_h)}$. The potentially least integrable quadratic terms are bounded by

\[
C|k|^M e^{-c|k|}(z_h-z)^{\operatorname{Im}\omega/(2r_h)-1},
\tag{16}
\]

which is uniformly integrable because $\mathcal K$ stays a positive distance above the real frequency axis. This controls the full exterior insertion rather than only its boundary-layer approximation.

## Classical response remainder

Let $m$ be the normalizable coefficient of the source-one Liouville solution, with the common logarithmic subtraction. The small-$x$ limit of (11) gives the exact response identity

\[
m-m_{\rm vac}=-\frac12\int_0^\infty U_\omega(x)\nu_0(x)\nu(x)\,dx.
\tag{17}
\]

Replacing $\nu$ by $\nu_0$ costs $O_{\mathcal K}(|k|^{-6})$ by (14). Replacing $U_\omega$ by the first two terms in (6) also costs $O_{\mathcal K}(|k|^{-6})$. The remaining integrals are elementary Bessel moments, giving

\[
\boxed{
m=m_{\rm vac}+\frac{a}{5p^2}
+\frac{4a\omega^2}{5p^4}+O_{\mathcal K}(|k|^{-6}).
}
\tag{18}
\]

The needed moments are $\int_0^\infty t^3K_1(t)^2dt=2/3$ and $\int_0^\infty t^5K_1(t)^2dt=8/5$. They follow, for example, by inserting the Schwinger integral for each $K_1$, performing the positive $t$ integral, and then the beta integral. On the complex $p$ ray the contour rotates within $\operatorname{Re}p>0$; the powers and absolute convergence agree with (18).

The near-boundary coordinate/field change first alters the source branch at relative order four and therefore does not change this normalizable coefficient. With $G_R=-2\kappa_3m$ and $\kappa_3=\pi^2/4$, equation (18) gives the actual classical thermal ultraviolet expansion

\[
\boxed{
G_R^{(0)}
=G_R^{\rm vac}
-\frac{\pi^2a}{10}\frac{k^2+3\omega^2}{(k^2-\omega^2)^2}
+O_{\mathcal K}(|k|^{-6}).
}
\tag{19}
\]

The remainder is analytic in $\omega$ on an enlarged compact set. Cauchy's formula therefore gives the same $O(|k|^{-6})$ estimate for any fixed number of frequency derivatives. The fifth derivative of the rational stress term is $O(|k|^{-8})$. The vacuum expression is

\[
G_R^{\rm vac}=-\frac{\pi^2}{8}p^2\log(p^2/\mu^2)+\text{local polynomial},
\tag{20}
\]

whose fifth derivative is $-15\pi^2\omega/k^4+O_{\mathcal K}(|k|^{-6})$. This proves the first bound in (1).

## Completed first-order insertion

The full insertion is equation (21) of [kk-lower-kernel.md](kk-lower-kernel.md), analytically continued to retarded frequency. In the $z$ coordinate its density, apart from the fixed overall normalization, is

\[
\begin{aligned}
&a_rf z^{-3}(K_z)^2\\
&\quad+\left[-a_t\frac{\omega^2}{fz^3}
+a_x\frac{k^2}{z^3}+\frac{a_0}{z^5}
-48a^2k^4z^7\right]K^2.
\end{aligned}
\tag{21}
\]

The coefficient functions are the completed ones, including the background contribution and both field maps. In particular, as $z\to0$,

\[
\begin{aligned}
a_rf z^{-3}&=-75az+O(z^5),\\
-a_t\omega^2/(fz^3)&=-75a\omega^2z+O_{\mathcal K}(z^5),\\
a_xk^2z^{-3}&=O(k^2z^5),\qquad
 a_0z^{-5}=O(z^3).
\end{aligned}
\tag{22}
\]

Equations (15)–(16) justify substituting $K_0$ into the two leading terms and extending their integrals to infinity. The following power bounds account for every remainder in the actual insertion:

| Term | Boundary-layer bound |
| --- | --- |
| $z[(K_z)^2-(K_{0,z})^2]$ | $O(|k|^{-6})$ after integration |
| $z^5(K_z)^2$ | $O(|k|^{-6})$ |
| $\omega^2z(K^2-K_0^2)$ | $O_{\mathcal K}(|k|^{-8})$ |
| $\omega^2z^5K^2$ | $O_{\mathcal K}(|k|^{-8})$ |
| $k^2z^5K^2$ | $O(|k|^{-6})$ |
| $z^3K^2$ | $O(|k|^{-6})$ |
| $k^4z^7K^2$ | $O(|k|^{-6})$ |

Each bound follows by $t=|k|z$, $K_0=O(|k|^{-1})$ in the weighted profile, and (15). The endpoint powers of the weights make all integrals finite. The omitted exterior region is exponentially small by (16). This proof retains the spatial quartic vertex and all lower-derivative functions; their higher ultraviolet power is a derived estimate.

The exact leading coefficient has already been evaluated in [kk-ultraviolet-insertion.md](kk-ultraviolet-insertion.md). Combining that calculation with the remainder just proved gives, at fixed physical temperature $r_0=\pi/\beta$,

\[
\boxed{
G_R^{(1)}(\omega,k)
=-\frac{3\pi^2r_0^4}{2}
\frac{k^2+3\omega^2}{(k^2-\omega^2)^2}
+R_1(\omega,k),
\qquad |R_1|\leq C_{\mathcal K}|k|^{-6}.
}
\tag{23}
\]

Before temperature conversion the leading coefficient is the fixed-horizon one in that note. The dilation term acts on (19). Its action on the remainder preserves $O(|k|^{-6})$: frequency Cauchy estimates apply on an enlarged compact set, and a $k$ disk of radius proportional to $|k|$ lies in the slightly enlarged right-half-plane sector. Hence $k\partial_kR=O(|k|^{-6})$ as well. The dilation of the vacuum answer is a local contact polynomial, annihilated by five frequency derivatives.

The integrated Born response is analytic in $\omega$ on the enlarged compact set, including its horizon endpoint, by (16). Therefore

\[
|\partial_\omega^5R_1|\leq C_{\mathcal K}|k|^{-6}.
\tag{24}
\]

The fifth derivative of the displayed rational term in (23) starts at $-14040\pi^2r_0^4\omega/k^8$. This is a coefficient of that explicit term; the proved remainder (24) is larger, so no $O(k^{-8})$ theorem for the complete first-order derivative is inferred. The $O(k^{-6})$ bound suffices for the second inequality in (1) and for the arc estimate (2).

## Meaning for the local contour

At fixed $\omega$ on the coupled cycle, the finite-contour identity of [local-momentum-cycle.md](local-momentum-cycle.md) has no residue term. Equations (1)–(2) now let its spatial radius tend to infinity:

\[
\int_0^\infty k^2\partial_\omega^5G_R^{(j)}(\omega,k)\,dk
=\int_0^{e^{i\vartheta}\infty}
 k^2\partial_\omega^5G_R^{(j)}(\omega,k)\,dk,
\qquad j=0,1,
\tag{25}
\]

when $\vartheta$ is the inherited pole-free angle and lies in the stated sector. The angular part of the spatial measure contributes the usual $1/(2\pi^2)$ on both sides. The construction is uniform for frequency in every compact portion of that upper-half-plane cycle.

Undoing five frequency derivatives in a finite-part definition leaves a polynomial of degree at most four in $\omega$. Such a difference is supported at $t=0$ after inverse Fourier transformation and does not change the continued positive-time retarded germ. This is a way to define and compare the spatial transform, not a subtraction or momentum filter in the target observable.

This result supplies no bound uniform in the noncompact frequency variable. In particular it does not control $k/\omega=O(1)$ as $|\omega|\to\infty$, the full weighted error of the correlated core approximation, or the wall-uniform frequency symbol in [kk-local-bounce-moment.md](kk-local-bounce-moment.md). Those are precisely the remaining transfer questions. The finite-order first insertion also remains distinct from a finite-$\gamma$ interior completion and from the exact finite-rank continued correlator.
