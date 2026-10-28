# Macroscopic contraction in the physical Wick equation

Date: 2026-10-28. Status: quantitative nonclosure bounds on the actual retained source and field range; the physical signed Haar amplitude remains unevaluated. The new derivation has not been independently reviewed.

The complete Wick equation cannot be replaced uniformly on the retained gauge class by an ordinary product, a fixed number of cross derivatives, or even \(N^2/400\) cross contractions. An explicit smooth profile gives a retained cross-factor pressure

\[
 q>\frac{603}{49000}>\frac3{250},
 \tag{1}
\]

while that contraction section is exponentially smaller, with relative upper rate below \(-1/500\). The profile has original complete real gauge energy above the comparison, and its relevant real conditional field lies inside \(1/4\le y\le16\).

A separate test evaluates the complete signed heat response of two legal gauge orbit measures. They have identical first-field functions at every complex field, but their physical bath pressures differ by more than \(39/4000\). Both profiles have complete real energy above the comparison, and the separation survives the actual bath cutoff \(B\le4N^2\). The same phenomenon occurs for any fixed finite collection of source flows.

The exact canonical form of Wick–Toda also has an instructive cancellation: after fixing the union of the two gauge spectra, its entire bilinear defect vanishes by summing the assignments of those eigenvalues to the two blocks. The physical bath, its retained Taylor section, and the first field factor out of this identity. Thus this single corrected equation does not itself select a leading density or its signed pressure.

These are precise nonclosure results for the indicated approximations and boundary prescriptions. The test orbit measures are not the physical scalar Cauchy measure. The cross-factor calculation is not a lower bound for a signed gauge integral. No full conditional pressure, benchmark coefficient lower bound, or new equality region follows.

## Physical parameter

The repository guide, the unit [entry](../ENTRY.md), both input files, and the four-batch current report were read. The complete-source definitions and the global bath cutoff are those of [integrable-signed-trace.md](integrable-signed-trace.md). The old stable-remainder theorem is adopted at its recorded status from the source pinned at \(\texttt{fa83ee2}\); its certificate is not rerun.

Put

\[
 n=N^2,\qquad \beta=\frac\pi{\sqrt{15}},\qquad
 \zeta=e^{2\pi i/5},\qquad p=e^{-\beta-i\pi/5},
\]
\[
 t_N=\zeta e^{-\beta/n},\qquad
 v_N=p\zeta^2e^{\beta/(2n)},\qquad
 g_{m,N}=(1-t_N^m)
 \left[1-\frac{(1-v_N^m)^2}{(1-p^m)^2}\right],
 \qquad c_{m,N}=\frac{g_{m,N}}m.
 \tag{2}
\]

Only modes \(m\ge2\) enter the bath. The first regular mode is retained by the original conditional field or its exact Laplace integral. Its physical macroscopic values are

\[
 A_N=B_N=N\sqrt{g_{1,N}y},\qquad \frac14\le y\le16,
 \tag{3}
\]

with the square root having positive real part. The complete physical singlet factor
\(\mathsf S_N=\exp[-\sum_m f_{m,N}/m]\) stays unmarked. It is nonzero and has zero quadratic logarithmic rate here.

The weighted bath degree is

\[
 B(\mathbf k)=\sum_{m\ge2}(m-1)k_m,
 \qquad K_N=4n,
 \qquad \Lambda_m=e^{2(m-1)/5}.
 \tag{4}
\]

The preceding theorem removes \(B>K_N\) with coefficient error below gravity on the existing \(10^{-8}\) four-phase box. The arguments below concern its retained array, not that removed tail. In every canonical-rank relation, \(t_N\) and every \(c_{m,N}\) are fixed while the canonical rank varies.

## Exact split-current equation

There is a useful interpretation of the correct Wick equation before proposing a leading pressure closure. Write

\[
 d\mathsf M_{r,t}^0(U)
 =\exp\left[\sum_{m\ge1}\frac{t^m}{m}|P_m(U)|^2\right]dH_r(U),
 \qquad P_m(U)=\operatorname{Tr}U^m.
 \tag{5}
\]

At rank zero take the one-point measure with every trace equal to zero. For \(j+k=N\), set

\[
 D_m=P_m(U)+P_m(V),\qquad
 Q_m=P_m(U)-P_m(V),\qquad
 U\in U(j),\ V\in U(k).
\]

Let \(\mathcal T_KF=\sum_{b=0}^K[z^b]F(z)\), evaluated at marker one. Define the signed split current

\[
 \begin{aligned}
 \mathscr C_{N,K}^{A,B}[F]
 ={}&\sum_{j+k=N}t_N^{j(j-1)/2+k(k-1)/2}
 \int F(j,U,V)e^{AD_1+BD_{-1}}\\
 &\quad\times
 \mathcal T_K\exp\left[\sum_{m\ge2}c_{m,N}z^{m-1}|D_m|^2\right]
 d\mathsf M_{j,t_N}^0(U)d\mathsf M_{k,t_N}^0(V).
 \end{aligned}
 \tag{6}
\]

Every coefficient in (6) is an ordinary finite-rank integral. The complete bath acts on the combined traces \(D_m\), whereas the scalar references remain separate.

With

\[
 \lambda_\ell(t)
 =\frac{t(t^\ell+t^{-\ell}-2)}{(1-t)^2},
 \tag{7}
\]

the exact canonical consequence of Wick–Toda is

\[
 \boxed{\mathscr C_{N,K}^{A,B}
       [\,|Q_1|^2-\lambda_{j-k}(t_N)\,]=0.}
 \tag{8}
\]

To derive it, take the rank-\(N\) coefficient of the corrected bilinear equation. The contraction product of ranks \(j,k\) adds

\[
 \exp\left[\sum_{m\ge2}c_{m,N}
 (P_m(U)P_{-m}(V)+P_{-m}(U)P_m(V))\right],
\]

which combines with their two self factors into the bath in (6). Symmetrization under \((j,U)\leftrightarrow(k,V)\) changes
\(\tau\star\tau_{AB}-\tau_A\star\tau_B\) into the insertion \(|Q_1|^2/2\), and the two fugacity shifts give
\((t_N^{j-k}+t_N^{k-j}-2)/2\). This proves (8).

The derivation holds before extracting the bath marker, so (8) is valid for every \(K\), including \(K=4N^2\). This is a shared total-degree projection. Multiplying two individually truncated arrays and omitting the final total-degree projection is a different operation. Nor may the lower canonical rank \(j\) silently replace the common budget by \(4j^2\) or the regulator by \(t_j\).

Equation (8) holds for every first field, hence throughout (3), and it may be integrated against the exact physical Laplace weight on the retained annulus. No gauge-cut boundary term is introduced by this canonical identity. Multiplication by the full common factor \(\mathsf S_N\) leaves it unchanged.

The spectral coefficient in (7) stays microscopic:

\[
 \sup_{|\ell|\le N}|\lambda_\ell(t_N)|<3
 \quad\hbox{for all sufficiently large }N.
 \tag{9}
\]

For example,

\[
 |\lambda_\ell(t_N)|
 \le\frac{2|t_N|[1+\cosh(\beta/N)]}{|1-t_N|^2}
 \longrightarrow\frac4{|1-\zeta|^2}<3.
\]

Thus the normalized first term in (8) is a macroscopic trace-difference square, while the second is \(O(N^{-2})\). The current is signed. Equation (8) does not assert concentration on \(Q_1=0\), and it is not a closed scalar equation for the physical pressure. The next profile shows that its cross contractions cannot be removed uniformly from the macroscopic part.

## Pointwise color cancellation

The cancellation in (8) can be completed before any gauge or field integration. Fix \(z_1,\ldots,z_N\) on the circle and define, for a subset \(S\subseteq\{1,\ldots,N\}\),

\[
 C_S(t)=\det\left[\frac1{1-tz_i/z_j}\right]_{i,j\in S},
 \quad C_\varnothing=1,\qquad
 p_S=\sum_{i\in S}z_i,\quad p_{-S}=\sum_{i\in S}z_i^{-1}.
 \tag{9a}
\]

The finite Cauchy identity gives

\[
 \boxed{
 \sum_{S\subseteq[N]} C_S(t)C_{S^c}(t)
 \left[(p_S-p_{S^c})(p_{-S}-p_{-S^c})
       -\lambda_{2|S|-N}(t)\right]=0.}
 \tag{9b}
\]

One direct derivation uses arbitrary formal one-particle weights \(w_i\) in

\[
 T(s;A,B,\mathbf w)
 =\det\left[I+s\operatorname{diag}
             (w_i e^{Az_i+B/z_i})C(t)\right].
 \tag{9c}
\]

This is the finite atomic Cauchy determinant used to derive the scalar bilinear equation. Extracting \(w_1\cdots w_N\) from that equation forces its two determinants to use complementary subsets. The common exponential \(e^{A\sum z_i+B\sum z_i^{-1}}\) factors out. Symmetrizing the two complementary assignments yields exactly (9b). It is a meromorphic algebraic identity, and \(|t|<1\) makes every denominator legal on the original circle.

After the Weyl formula, the current (6) is \(1/N!\) times the union eigenvalue integral of the left side of (9b), multiplied by

\[
 e^{A\sum_i z_i+B\sum_i z_i^{-1}}
 \mathcal T_K\exp\left[
 \sum_{m\ge2}c_{m,N}z^{m-1}
 \left|\sum_i z_i^m\right|^2\right].
\]

This factor is independent of the subset \(S\). The same statement would hold with any symmetric integrable weight of the union in its place. Hence (8) remains exactly zero after the shared \(B\le4N^2\) cutoff, any restriction depending only on the union spectrum, the physical field annulus, and the full singlet factor. In particular, it holds inside the actual intermediate-trace gauge sector without new boundary terms.

This identifies a limitation of the proposed leading equation. Before additional relations express these split currents in terms of the physical conditional amplitude, the pointwise content of this bilinear identity supplies no independent density-selection condition for the bath. Keeping the correct cross factors restores the Cauchy cancellation; omitting them replaces the common union weight by a subset-dependent weight. The macroscopic cost of that replacement is quantified next.

## A retained cross-contraction profile

Take the smooth probability density

\[
 d\rho_0(\theta)=\frac{|1+e^{i\theta}|^8}{140\pi}\,d\theta,
 \qquad
 (r_1,r_2,r_3,r_4)
 =\left(\frac45,\frac25,\frac4{35},\frac1{70}\right),
 \tag{10}
\]

with all higher moments zero. These moments follow directly from
\(r_m=\binom8{4+m}/\binom84\). Rotate it by \(\pm\pi/6\), giving \(\rho_+,\rho_-\), and take equal limiting block fractions. Their joined density \(\bar\rho\) has

\[
 (\bar\rho_1,\bar\rho_2,\bar\rho_3,\bar\rho_4)
 =\left(\frac{2\sqrt3}{5},\frac15,0,-\frac1{140}\right).
 \tag{11}
\]

All three first-trace moduli lie in \((2/3,49/50)\). Empirical quantile spectra in ranks \(j_N=\lfloor N/2\rfloor\), \(k_N=N-j_N\) realize these profiles through all integers. Distinct perturbations and determinant-one rotations of size \(O(1/j_N)\), \(O(1/k_N)\) preserve the limits if needed.

For those exact finite-rank spectra, let

\[
 S_N(z)=\sum_{m\ge2}c_{m,N}z^{m-1}
        (|P_m(U_N)|^2+|P_m(V_N)|^2),
\]
\[
 X_N(z)=\sum_{m\ge2}c_{m,N}z^{m-1}
        (P_m(U_N)P_{-m}(V_N)+P_{-m}(U_N)P_m(V_N)),
 \qquad J_N=S_N+X_N.
 \tag{12}
\]

The full physical coefficients are uniformly summable with the weight \(\Lambda_m\). Consequently weak convergence of the spectra and a complete summable-tail bound give

\[
 \frac{X_N(1)}n\longrightarrow
 A_*=-\frac{c_2^0}{25}
       -\frac{8c_3^0}{1225}
       -\frac{c_4^0}{19600},
 \qquad c_m^0=\lim_Nc_{m,N}.
 \tag{13}
\]

No finite-rank higher moment has been set to zero: only the limiting profile has Fourier degree four.

The existing certified physical bounds imply

\[
 \operatorname{Re}c_2^0<-\frac{13}{40},\qquad
 \operatorname{Re}c_3^0<\frac{21}{200},
\]
\[
 \Lambda_2|c_2^0|<\frac{81}{100},\qquad
 \Lambda_3|c_3^0|<\frac{27}{50},\qquad
 \Lambda_4|c_4^0|<\frac4{25}.
 \tag{14}
\]

For example, the first two real bounds follow from
\(a_2<-123/50\), \(a_3\le-1497/1000\), and
\(d_2=d_3<181/100\), since \(\operatorname{Re}c_m^0=(a_m+d_m)/m\).
The weighted bounds follow from the imported all-mode theorem.
Hence the actual complex cross factor has the evaluated rate

\[
 \boxed{
 q=\operatorname{Re}A_*>
 \frac{13}{1000}-\frac8{1225}\frac{21}{200}
                  -\frac1{19600}\frac4{25}
 =\frac{603}{49000}>\frac3{250}.}
 \tag{15}
\]

This rate is unchanged by any common first-field factor. In the split equation, moreover,

\[
 \frac{Q_1(U_N,V_N)}N\longrightarrow\frac{2i}{5},
 \qquad
 \frac{|Q_1|^2-\lambda_{j_N-k_N}(t_N)}n
 \longrightarrow\frac4{25}.
 \tag{16}
\]

Here \(j_N-k_N\) is zero or \(-1\), and the corresponding \(\lambda\) is exactly zero or one. The leading current insertion therefore does not suppress the cross-factor effect.

## Quadratic order is necessary

The actual global retained bath factors at these spectra are

\[
 C_N=\mathcal T_{4n}e^{J_N},\qquad
 O_N=\mathcal T_{4n}e^{S_N}.
 \tag{17}
\]

They correspond to the coupled Wick product and its ordinary-product replacement, with the same total bath-degree cutoff. Equations (10)–(14) give the complete marked norm bounds

\[
 \limsup_Nn^{-1}\|S_N\|_\Lambda
 <\frac{299}{4375}<\frac7{100},\qquad
 \limsup_Nn^{-1}\|J_N\|_\Lambda
 <\frac{397}{12250}<\frac1{30},
\]
\[
 \limsup_Nn^{-1}\|X_N\|_\Lambda
 <\frac{2201}{61250}<\frac9{250}.
 \tag{18}
\]

For any marked exponent \(Y_N\), the complete tail satisfies

\[
 |\mathcal T_{4n}e^{Y_N}-e^{Y_N(1)}|
 \le e^{-\frac25(4n+1)}e^{\|Y_N\|_\Lambda}.
 \tag{19}
\]

Together with \(|e^{Y_N(1)}|\ge e^{-\|Y_N\|_\Lambda}\), this proves eventual nonvanishing and the relative asymptotics

\[
 C_N=e^{J_N(1)}[1+O(e^{-7n/5})],\qquad
 O_N=e^{S_N(1)}[1+O(e^{-7n/5})],
\]
\[
 \boxed{\lim_Nn^{-1}\log|C_N/O_N|=q>3/250.}
 \tag{20}
\]

The strict margins in (18) justify the conservative exponent in (20). Thus the discarded high-\(B\) tail is not responsible for the pressure difference.

For a contraction-order cutoff \(L\), put

\[
 T_L(w)=\sum_{r=0}^L\frac{w^r}{r!},\qquad
 C_{N,L}=\mathcal T_{4n}\{e^{S_N(z)}T_L(X_N(z))\}.
 \tag{21}
\]

This is precisely the pointwise Wick expansion with at most \(L\) cross contractions. Since \(|X_N(1)|<n/25\) eventually, the factorial bound gives

\[
 \limsup_Nn^{-1}\log|T_{L_N}(X_N(1))|
 \le\frac1{400}\log(16e)<\frac1{100}
 \quad\hbox{if }L_N\le n/400.
 \tag{22}
\]

The additional marker tail is bounded by
\(e^{-\frac25(4n+1)}e^{\|S_N\|_\Lambda+\|X_N\|_\Lambda}\), which is negligible relative to \(e^{J_N(1)}\). Therefore

\[
 \boxed{
 \limsup_Nn^{-1}\log|C_{N,L_N}/C_N|
 \le\frac1{100}-q<-\frac1{500},
 \qquad L_N\le n/400.}
 \tag{23}
\]

For every \(L_N=o(n)\), the same argument improves the right side to \(-q\). The relative approximation error tends to one. This is a quantitative failure of a uniform contraction truncation on the actual retained array.

## The witness remains in the physical range

The joined profile is not already below the available real-energy threshold. Its complete real original action is

\[
 E(\bar\rho)=\frac{12}{25}a_1+\frac1{50}a_2+
                             \frac1{78400}a_4.
 \tag{24}
\]

There is no Fourier tail in (24). The inherited bounds
\(a_1>547/200\), \(a_2>-2461/1000\), and the all-mode consequence \(a_4>-1\) give

\[
 E(\bar\rho)>
 \frac{12382959}{9800000}>1.2635>P_*.
 \tag{25}
\]

Let \(\chi=\operatorname{Re}\sqrt{g_1^0}\). The full real conditional Laplace trial at this density is

\[
 F(y)=-y+2\chi\bar\rho_1\sqrt y+R(\bar\rho),\qquad
 E(\bar\rho)=\operatorname{Re}g_1^0\bar\rho_1^2+R(\bar\rho).
\]

Its maximum occurs at \(y_*=\chi^2\bar\rho_1^2\). The imported \(\chi<19/10\) and
\(\chi^2\ge\operatorname{Re}g_1^0=a_1+d_1>2041/600\) imply

\[
 \frac{2041}{1250}<y_*<\frac{1083}{625},\qquad
 F(y_*)\ge E(\bar\rho)>P_*.
 \tag{26}
\]

This is strictly inside the physical annulus. Equations (24)–(26) are real-estimator values, not signed lower bounds. The ratios (20)–(23), by contrast, are actual complex bath-factor statements and are independent of the common first field, so they hold uniformly on that annulus.

The regular cross-action and trace inequalities persist in weak neighborhoods of the explicit profiles. Persistence of (25) is asserted only in a finite Fourier family or a smooth topology controlling the scalar Fourier tail; the scalar/Haar logarithmic energy is not weakly continuous on arbitrary probability measures. The previously proved bound
\(\sum_{m\ge2}\Lambda_m|\Delta c_m|<129\cdot10^{-8}\) also preserves the conservative constants in (20) and (23) on the existing fixed phase box.

## Boundary data lose a finite pressure

The first-field scalar amplitude alone also fails to specify the leading physical heat response on the retained class. Consider

\[
 r=\frac7{10},\quad b_- =\frac{11}{50},\quad b_+=\frac7{25},\qquad
 d\rho_b(\theta)=\frac{1+2r\cos\theta+2b\cos2\theta}{2\pi}\,d\theta.
 \tag{27}
\]

Their density numerators have minima \(7/2200\) and \(1/400\). Both are strictly positive, have the same first moment \(r\), and have no positive moments after the second. Their full real energies obey

\[
 E_b=a_1r^2+\frac{a_2}{2}b^2
 >\frac{3109197}{2500000}=1.2436788>P_*.
 \tag{28}
\]

Choose determinant-one empirical spectra \(U_N^\pm\) with these limiting densities and exactly \(P_1(U_N^\pm)=rN\). Such spectra exist through all large integer ranks: take even quantile pairs, add the eigenvalue one at odd rank, and use the small deformation \(\theta\mapsto\theta+s_N\sin\theta\), with \(s_N=O(N^{-1})\), to correct the first moment. Its limiting derivative is \(-(1-b)/2\ne0\).

Average each spectrum over its common scalar phase, obtaining a probability measure \(\mu_N^\pm\) on \(U(N)\). Their entire first-field boundary functions agree exactly:

\[
 F_N^+(A,B;\mathbf0,\mathbf0)
 =F_N^-(A,B;\mathbf0,\mathbf0)
 =I_0(2rN\sqrt{AB}).
 \tag{29}
\]

Here \(F_N^\pm\) also has the usual higher linear fields \(u_mP_m+v_mP_{-m}\). The physical heat operator

\[
 \mathcal H_{N,c}F
 =\left.
 e^{\sum_{m\ge2}c_{m,N}\partial_{u_m}\partial_{v_m}}F
 \right|_{\mathbf u=\mathbf v=0}
 \tag{30}
\]

acts on these orbit measures exactly as

\[
 \mathcal H_{N,c}F_N^\pm(A,B)
 =e^{nQ_N^\pm}I_0(2rN\sqrt{AB}),\qquad
 Q_N^\pm=\sum_{m\ge2}c_{m,N}|P_m(U_N^\pm)/N|^2
 \longrightarrow c_2^0b_\pm^2.
 \tag{31}
\]

This uses the actual full coefficients, with their complete uniformly summable tail. On (3), the standard complex Bessel asymptotic [DLMF 10.40.1](https://dlmf.nist.gov/10.40#E1) evaluates the signed responses uniformly:

\[
 \mathcal H_{N,c}F_N^\pm(A_N,B_N)
 =\frac{\exp\{n[Q_N^\pm+2r\sqrt{g_{1,N}y}]\}}
        {\sqrt{4\pi rn\sqrt{g_{1,N}y}}}
 [1+O(n^{-1})].
 \tag{32}
\]

Their arguments stay in a fixed closed subsector of the right half-plane, so these test amplitudes are nonzero for all large ranks. More decisively, their ratio satisfies

\[
 \boxed{
 \lim_N n^{-1}\log\left|
 \frac{\mathcal H_{N,c}F_N^+(A_N,B_N)}
      {\mathcal H_{N,c}F_N^-(A_N,B_N)}\right|
 =\frac3{100}\operatorname{Re}c_2^0
 <-\frac{39}{4000}.}
 \tag{33}
\]

Every first-field value and derivative in (29) is the same on the two inputs. A prescription using only that boundary function, the physical coefficients, and the stated universal gauge constraints must give the same pressure on them; its absolute error is at least \(39/8000\) on one input.

The pressure separation remains inside the retained array. The limiting weighted bath norm on either profile is \(\Lambda_2|c_2^0|b_\pm^2\), with \(\Lambda_2|c_2^0|<89/100\) and \(b_\pm^2<2/25\). Applying (19) to the complete bath factor therefore gives

\[
 \limsup_N n^{-1}\log
 \left|e^{-nQ_N^\pm}\mathcal P_{4n}(U_N^\pm)-1\right|
 <-\frac85+2\frac{89}{100}\frac2{25}
 <-\frac75.
 \tag{34}
\]

The common singlet factor and the exact restoration of the first regular quadratic mode do not change (33). These evaluated functions are boundary tests of the actual heat operator, not the original Haar conditional function.

## A fixed finite flow set is insufficient

The boundary test can hide the leading response beyond any prescribed fixed number of flows. Fix \(M\ge2\), choose \(L>M\) with \(L\equiv7\pmod{10}\), and set \(\varepsilon=1/400\). Compare the two densities

\[
 \frac{1+\frac75\cos\theta+\frac12\cos2\theta}{2\pi},
 \qquad
 \frac{1+\frac75\cos\theta+\frac12\cos2\theta
                  +2\varepsilon\cos L\theta}{2\pi}.
 \tag{35}
\]

Their numerator minima are at least \(1/100\) and \(1/200\). Both complete real energies exceed \(63/50>P_*\); the extra contribution has absolute size below \(4\varepsilon^2/L\). Their first \(M\) moments agree, while the second density has the additional moment \(\rho_L=\varepsilon\).

The first \(M\) empirical traces can be matched exactly using
\(\theta\mapsto\theta+\sum_{j=1}^M s_{j,N}\sin(j\theta)\).
The derivative matrix is, up to the nonzero row factors \(-k\), the Gram matrix of \(\sin(k\theta)\) in a strictly positive measure, so it is invertible. The needed corrections are \(O(N^{-1})\). Their orbit measures thus have identical full generating functions for arbitrary linear fields in modes \(1,\ldots,M\).

The sign of the omitted physical coefficient can be proved without a numerical estimate. Put \(R=e^{-\beta}\), \(\omega=\zeta^{-1}\), and \(\chi_0=\cos(2\pi/5)\). Direct algebra gives, for real \(s\),

\[
 \operatorname{Re}\left\{(1-\omega^3)
 \left[1-\frac{(1-s\omega^2)^2}{(1-s\omega)^2}\right]\right\}
 =\frac{-A s+B s^2-C s^3+A s^4}
 {(1-2\chi_0s+s^2)^2},
 \tag{36}
\]
\[
 A=\frac{5+\sqrt5}{2},\qquad
 B=\frac{15+\sqrt5}{4},\qquad
 C=\frac{3\sqrt5-5}{2}.
\]

For the chosen \(L\), \(p^L=-R^L\omega\), \(v_0^L=-R^L\omega^2\), and \(\zeta^L=\omega^3\). Substituting \(s=-R^L\), every numerator term is positive. Since \(L\ge7\) and \(R^L<1/5\),

\[
 \operatorname{Re}c_L^0>\frac{3R^L}{2L},\qquad
 \boxed{\operatorname{Re}c_L^0\varepsilon^2
 >\frac{3e^{-\beta L}}{320000L}>0.}
 \tag{37}
\]

This is an explicit positive heat-response pressure invisible in the entire first-\(M\) source boundary function. The retained-cutoff estimate (34) still holds, because the only bath moment squares sum to \(1/16+1/160000<2/25\). A subquadratic Taylor section of the hidden factor cannot reproduce the gain: for fixed \(z\) and \(K_N=o(n)\),

\[
 n^{-1}\log\left|\sum_{k=0}^{K_N}\frac{(nz)^k}{k!}\right|
 \le o(1),
\]

whereas \(e^{nz}\) has pressure \(\operatorname{Re}z>0\) at \(z=c_L^0\varepsilon^2\). This result concerns every fixed finite flow set. It does not rule out a number of controlled flows growing with rank, or an asymptotic exploiting the full special scalar Cauchy kernel.

## Remaining signed problem

The exact canonical Wick–Toda constraint (8) is completed by the pointwise color cancellation (9b). It is valid for arbitrary symmetric union weights, so a leading physical pressure equation needs further relations or boundary information. Its cross derivatives carry a positive quadratic exponential factor on an explicit retained profile, and the ordinary first-field boundary slice does not determine the physical heat response even on smooth legal profiles whose complete real action exceeds the comparison. Both mechanisms persist under the proved \(B\le4N^2\) deletion and at the physical field scale.

These results exclude two specific closures: uniformly replacing the contraction product by a subquadratic contraction section, and specifying the physical heat-pressure response from any fixed finite source-flow boundary function plus only the current universal gauge constraints. They do not prove that the physical Haar measure realizes either test response. In particular, its additional scalar Cauchy structure may impose useful identities absent from the probe measures, and signed integration can cancel the profile neighborhood used in (15).

A successful leading equation must therefore keep the shared quadratic-degree contractions, or prove an integrated cancellation that removes them. Its boundary data must control the scalar Cauchy amplitude at macroscopic transverse fields, together with the relevant Gaussian and canonical contours. Neither that control nor an evaluated physical annulus amplitude has been obtained here. The original dressed-entropy proposition remains unresolved.

The detailed specialist derivations are [the cross-contraction calculation](../tmp/wick-cross-contraction.md) and [the boundary heat-response calculation](../tmp/wick-heat-boundary.md). All new constants in this batch use exact rational arithmetic and the already certified physical mode bounds. No numerical saddle search, finite-rank integral sampling, or independent review was performed.
