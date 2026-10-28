# Signed amplitude throughout a compact complex scalar layer

Date: 2026-10-28. Sixth analytic batch. Status: a complete relative asymptotic on the original gauge contour, uniformly throughout compact subsets of the complex unit-root layer. No fixed nonzero scalar-phase pressure theorem is established.

The root guide, unit entry, current report, [scalar-pressure-tolerance.md](../work/scalar-pressure-tolerance.md), [scalar-phase-uniformity.md](../work/scalar-phase-uniformity.md), and [global-scalar-convergence.md](../work/global-scalar-convergence.md) were read. The exact finite-rank Gaussian–Cauchy identity is the read-only input from [gaussian-fredholm.md](../../n4-sym-index-dressed-entropy/work/gaussian-fredholm.md), pinned at fa83ee2. Its positive-real convergence theorem is not reproved. The argument below extends the signed amplitude to every compact subset of \(\operatorname{Re}z>0\), without a restriction \(|\operatorname{Im}z|<\operatorname{Re}z\).

## Statement

Let \(K\Subset\{z\in\mathbb C:\operatorname{Re}z>0\}\), fix \(0<t_-\le t_+<1\), and put

\[
 x_N=e^{-z/N^2},\qquad
 |u|=|v|=|p|=t\in[t_-,t_+],\qquad q_N=x_Nuv/p.
 \tag{1}
\]

All three transverse phases are arbitrary. Define the actual complete regular source

\[
 h_{m,N}=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q_N^m)},
 \quad g_{m,N}=(1-x_N^m)h_{m,N},
 \quad G_N=\sum_{m\ge1}\frac{g_{m,N}}m.
 \tag{2}
\]

At the regular endpoint \(x=1\), let

\[
 H_0(u,v,p)=\sum_{m\ge1}
 \left[1-\frac{(1-u^m)(1-v^m)}
 {(1-p^m)(1-(uv/p)^m)}\right].
 \tag{3}
\]

This is a uniformly convergent source sum, not an index integral evaluated through a scalar pole. With the exact scalar factor
\(D_N(x)=\prod_{j=2}^N(1-x^j)\), the original \(SU(N)\) index obeys

\[
 \boxed{
 D_N(x_N)I_N(x_N,u,v,p)
 =1+(N-1)G_N+O_{K,t_-,t_+}(N^{-2})
 =1+\frac{z}{N}H_0(u,v,p)+O_{K,t_-,t_+}(N^{-2}).}
 \tag{4}
\]

The error is uniform over \(z\in K\), the transverse radius interval, and the whole transverse phase torus. In particular the original signed index is nonzero for all sufficiently large ranks on this family. Its complete added-one quadratic pressure is zero there.

A corresponding original-index amplitude is

\[
 \boxed{
 I_N(x_N,u,v,p)
 =\frac{e^{z/4}}{N!}\left(\frac{N^2}{z}\right)^{N-1}
 \left[1+O_{K,t_-,t_+}(N^{-1})\right].}
 \tag{5}
\]

The power in (5) is an integer power, so no logarithmic branch enters the amplitude. This conclusion retains every physical bath mode and the complete \(SU(N)\) subtraction.

For the physical torus with fixed scalar radius \(e^{-\tau/N^2}\), take \(z=\tau-i\sigma\). Every fixed compact interval of \(\sigma\), including intervals with \(|\sigma|>\tau\), is covered. The scalar phase is \(\sigma/N^2\); (4) is not a fixed-phase confinement theorem.

## Uniform Gaussian source

Write

\[
 Z_N[x,g]=\int_{U(N)}
 \exp\left[\sum_{m\ge1}\frac{x^m+g_m}{m}|P_m|^2\right]dU,
 \qquad Z_N^{\rm sc}(x)=\frac1{(x;x)_N}.
 \tag{6}
\]

Then the exact specified normalization is

\[
 D_N(x)I_N=e^{-G_N}\frac{Z_N[x,g]}{Z_N^{\rm sc}(x)}.
 \tag{7}
\]

Let

\[
 H_m=\frac{6t_+^m}{(1-t_+^m)^2},\qquad
 Z=\max_{z\in K}|z|,
 \quad a=\min_{z\in K}\operatorname{Re}z>0.
\]

The complete physical source satisfies \(|h_{m,N}|\le H_m\). Also

\[
 |1-e^{-zm/N^2}|\le\frac{|z|m}{N^2},
 \qquad
 \frac{|g_{m,N}|}{m}\le\frac{ZH_m}{N^2}.
 \tag{8}
\]

The first inequality follows by integrating the exponential on the straight segment, using \(\operatorname{Re}z>0\); it holds for every mode, including \(m\) growing with rank.

For independent standard circular complex Gaussians \(\xi_m\), put

\[
 V_\xi(w)=\sum_{m\ge1}\sqrt{g_{m,N}/m}
      (\xi_mw^m+\overline{\xi_m}w^{-m}),
\]
\[
 Y=2\sqrt Z\sum_{m\ge1}\sqrt{H_m}|\xi_m|.
 \tag{9}
\]

Either square-root branch gives the same Gaussian contraction. The field has zero Fourier mean and obeys

\[
 (V_\xi)_0=0,\qquad
 \|V_\xi\|_\infty\le\frac YN.
 \tag{10}
\]

There is a constant \(b>0\), independent of all physical parameters and of \(N\), such that \(\mathbb E e^{bY^2}<\infty\). Explicitly, write \(Y=\sum b_m|\xi_m|\), \(B=\sum b_m<\infty\), and take \(b=1/(2B^2)\). Cauchy–Schwarz gives \(Y^2\le B\sum b_m|\xi_m|^2\), and

\[
 \mathbb E e^{bY^2}
 \le\prod_m\left(1-\frac{b_m}{2B}\right)^{-1}\le e.
 \tag{11}
\]

The last inequality uses \(-\log(1-s)\le2s\) for \(0\le s\le1/2\). Thus the full infinite source has one rank-independent Gaussian majorant.

## Exact canonical determinant

On the nonnegative Hardy modes, let \(D_xe_j=x^je_j\) and use \(T\) for the Toeplitz operator. Set

\[
 \mathcal V_N(s)=\det(I+sD_x)=(-s;x)_\infty,
 \qquad
 \tau_\xi(s)=\det[I+sD_xT(e^{V_\xi})],
\]
\[
 a_N^0=[s^N]\mathcal V_N(s)
       =\frac{x^{N(N-1)/2}}{(x;x)_N},
 \qquad a_N^\xi=[s^N]\tau_\xi(s).
 \tag{12}
\]

At each fixed physical rank, the scalar Cauchy determinant and Gaussian identity give

\[
 \frac{Z_N[x,g]}{Z_N^{\rm sc}(x)}
 =\mathbb E\frac{a_N^\xi}{a_N^0}.
 \tag{13}
\]

Only the canonical coefficient is averaged in (13). An unbounded-source expectation of the entire grand determinant is neither used nor asserted.

For later tail control, the Cauchy–Binet expansion of the scalar kernel gives the exact inequality

\[
 |a_N^\xi|\le a_N^0(|x|)e^{N\|V_\xi\|_\infty}.
\]

Indeed, replacing each occupation weight \(x^{\sum j}\) by its modulus bounds the absolute Cauchy determinant by its positive-real counterpart. Therefore

\[
 \left|\frac{a_N^\xi}{a_N^0(x)}\right|
 \le B_Ne^Y,
 \qquad
 B_N=\frac{|(x;x)_N|}{(|x|;|x|)_N}
 \le e^{C_KN}.
 \tag{14}
\]

To see the last bound, factor
\(1-e^{-zj/N^2}=(zj/N^2)E(zj/N^2)\), where
\(E(w)=(1-e^{-w})/w\), and compare with the same formula at \(\operatorname{Re}z\). The finite products of the \(E\)-factors and their inverses are uniformly bounded, while \((|z|/\operatorname{Re}z)^N\le(Z/a)^N\). Equations (11) and (14) also justify fixed-rank Gaussian integrability in (13).

## Scalar coefficient contour

Use the exact Cauchy circle

\[
 s=\frac zN e^{i\phi},\qquad -\pi\le\phi\le\pi.
 \tag{15}
\]

Uniformly on this circle,

\[
 \log\mathcal V_N(s)
 =\sum_{k\ge1}\frac{(-1)^{k+1}s^k}{k(1-x^k)}
 =Ne^{i\phi}+O_K(1).
 \tag{16}
\]

The first term uses \(s/(1-x)=Ne^{i\phi}+O_K(N^{-1})\). For the remaining terms, use

\[
 \frac1{|1-x^k|}
 \le\frac1{1-e^{-ak/N^2}}
 \le1+\frac{N^2}{ak},
\]

and sum the geometric series beginning at \(k=2\). It follows that

\[
 \int_{-\pi}^{\pi}|\mathcal V_N((z/N)e^{i\phi})|\,d\phi
 \le C_K\frac{e^N}{\sqrt N}.
 \tag{17}
\]

For example \(\cos\phi\le1-2\phi^2/\pi^2\) supplies the Gaussian integral bound. Independently, the explicit coefficient in (12) gives

\[
 \left(\frac{|z|}{N}\right)^N |a_N^0|
 =\frac{N^N}{N!}e^{O_K(1)}
 \asymp_K\frac{e^N}{\sqrt N}.
 \tag{18}
\]

Consequently the normalized absolute Cauchy cost is bounded:

\[
 \frac{1}{2\pi(|z|/N)^N|a_N^0|}
 \int_{-\pi}^{\pi}|\mathcal V_N((z/N)e^{i\phi})|\,d\phi
 \le C_K.
 \tag{19}
\]

This is a bound for an explicitly known scalar coefficient, not a positivity assumption about the complex determinant.

## Complete source expansion

First restrict to the event \(Y\le N\), so \(\|V_\xi\|_\infty\le1\). Define

\[
 R_s=s(I+sD_x)^{-1}D_x,
 \qquad T_s=\operatorname{Tr}R_s
           =s\partial_s\log\mathcal V_N(s).
 \tag{20}
\]

On (15), for all sufficiently large ranks,

\[
 \|R_s\|\le C_K/N,\qquad
 \|R_s\|_1\le C_KN,
 \qquad |T_s|\le C_KN.
 \tag{21}
\]

The exact determinant ratio is

\[
 \frac{\tau_\xi(s)}{\mathcal V_N(s)}
 =\det[I+R_sT(e^{V_\xi}-1)].
 \tag{22}
\]

Let \(E_s=R_sT(e^{V_\xi}-1)\), and write

\[
 A_2(\xi)=\frac12(V_\xi^2)_0
 =\sum_{m\ge1}\frac{g_{m,N}}m|\xi_m|^2,
 \qquad \mathbb EA_2=G_N.
 \tag{23}
\]

Because \(R_s\) is diagonal and \((V_\xi)_0=0\),

\[
 \operatorname{Tr}E_s
 =T_s(e^{V_\xi}-1)_0
 =T_sA_2+O_K(Y^3/N^2).
 \tag{24}
\]

Furthermore \(\|E_s\|\le C_KY/N^2\) and \(\|E_s\|_1\le C_KY\). The convergent logarithmic determinant series therefore yields

\[
 \log\frac{\tau_\xi}{\mathcal V_N}
 =T_sA_2+O_K((Y^2+Y^3)/N^2),
 \qquad
 \left|\log\frac{\tau_\xi}{\mathcal V_N}\right|
 \le C_KY^2/N.
 \tag{25}
\]

Exponentiating gives the uniform remainder

\[
 \frac{\tau_\xi}{\mathcal V_N}
 =1+T_sA_2+\mathcal E_N(s,\xi),
\]
\[
 |\mathcal E_N(s,\xi)|
 \le\frac{C_K}{N^2}(Y^2+Y^3+Y^4)e^{C_KY^2/N}
 \quad(Y\le N).
 \tag{26}
\]

For sufficiently large \(N\), (11) makes the expectation of the displayed numerator uniformly finite. Thus its expectation is \(O(N^{-2})\). The restricted expectation of \(A_2\) differs from its full expectation \(G_N\) by an exponentially small amount.

Taking the canonical coefficient of the restricted expectation in (26), equation (19) preserves the \(O(N^{-2})\) error. The leading term has the exact extraction

\[
 [s^N]\bigl(\mathcal V_N(s)T_s\bigr)
 =[s^N]\bigl(s\mathcal V_N'(s)\bigr)=Na_N^0.
 \tag{27}
\]

Hence the central Gaussian region gives the relative canonical value
\(1+NG_N+O(N^{-2})\), apart from exponentially small truncation terms.

The excluded Gaussian tail is controlled only after canonical extraction. Equations (11) and (14) imply

\[
 \mathbb E\left[\mathbf1_{Y>N}
   \left(\left|\frac{a_N^\xi}{a_N^0}\right|+1\right)\right]
 \le C\exp(-cN^2+C_KN).
 \tag{28}
\]

For instance, \(e^Y\mathbf1_{Y>N}\le e^{bY^2}e^{-bN^2/2}\) once \(N\) is large enough. This proves that no rare source realization omitted from (26) can cancel or alter the stated amplitude. Combining (13), (26)–(28) gives

\[
 \frac{Z_N[x,g]}{Z_N^{\rm sc}(x)}
 =1+NG_N+O(N^{-2}).
 \tag{29}
\]

All Gaussian averages of an unbounded grand determinant have been avoided.

## Physical normalization and scope

The complete source obeys

\[
 G_N=\frac z{N^2}H_0(u,v,p)+O(N^{-4}).
 \tag{30}
\]

Indeed \((1-e^{-zm/N^2})/m=z/N^2+O_K(m/N^4)\), and \(h_{m,N}-h_m(1)=O_{K,t_+}(mt_+^m/N^2)\). Both error series are summable uniformly. Substituting (29)–(30) in the exact normalization (7) proves (4). Finally

\[
 D_N(e^{-z/N^2})
 =\left(\frac z{N^2}\right)^{N-1}N!
  e^{-z/4}\,[1+O_K(N^{-1})]
 \tag{31}
\]

follows by summing \(\log E(zj/N^2)=-zj/(2N^2)+O_K(j^2/N^4)\), proving (5). In particular \(\log|I_N|=O_{K,t_+}(N\log(N+1))\) in both directions.

The proof supplies actual noncancellation on the original unitary contour in a complex scalar layer. The full bath is perturbative there because every \(g_{m,N}\) contains \(1-x_N^m\), and its random linear field has size \(N^{-1}\). It is not a statement that small transverse radius alone makes the complete signed problem perturbative.

For a fixed nonzero scalar phase \(\theta\), the quantity \(z=\tau-iN^2\theta\) leaves every compact right-half-plane set. The contour (15) is then no longer a small-fugacity contour, (21) fails, and the Gaussian field estimate (10) no longer has a rank-independent numerator. An ordinary Haar GWW truncation also does not fix this gap: its omitted modes include the complete scalar source \(x^m\), which has order-one activities and many nearcritical modes when \(\theta\) is small. The genuinely small transverse source is \(g_m\), not \(f_m\) for \(m\ge2\). The complex GWW analysis of [Copetti–Grassi–Komargodski–Tizzano](https://arxiv.org/abs/2008.04950) does not by itself provide a relative comparison with this retained scalar Cauchy gas.

Therefore neither (4) nor (5) gives the uniform fixed-phase pressure bound required in [scalar-pressure-tolerance.md](../work/scalar-pressure-tolerance.md). No positive signed pressure, full scalar-phase confinement theorem, or original coefficient-window counterexample is claimed. The completed contribution of this branch is the compact-right-half-plane relative amplitude with its explicit first correction and its full Gaussian tail control.
