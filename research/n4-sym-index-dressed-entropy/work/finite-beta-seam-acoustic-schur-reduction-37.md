# Acoustic control after exact seam elimination

Date: 2026-10-25. Eliminating the growing seam block of the actual complex array does not change its limiting physical acoustic symbol. The exterior Schur complement has a uniformly coercive compression to a sufficiently slowly growing folded Fourier band, with every seam interaction, every modular source mode, and the original regulator included. This is stronger than acoustic control of the uneliminated Jacobian: its seam feedback has now been estimated explicitly.

An exact complex-bilinear decomposition also gives a quantitative sufficient condition for the remaining exterior inverse: a bounded inverse on the complementary block, together with a small response of that inverse to the acoustic-to-microscopic forcing. It does not require the whole complementary inverse to decay faster than the acoustic tail permits. The required complementary estimates are not proved here. Consequently this note supplies a coupled seam/acoustic theorem and a narrower remaining inverse problem, rather than a globally critical sequence. The new deductions await separate independent review.

The inputs are the [maximum-force construction](finite-beta-all-rank-max-force-matching-36.md), [seam Dirichlet inverse](finite-beta-phase-seam-dirichlet-inverse-36.md), [complete acoustic identity](finite-beta-triangular-acoustic-jacobian-32.md), and [complex seam-transfer estimate](finite-beta-phase-seam-transfer-37.md). Only finite-matrix identities and the already established physical Fourier identities are used below. In particular, no real-cell coercivity is transferred through a varying complex tangent.

## Actual partially exact configuration

Use the all-integer-rank partially exact arrays constructed in the transfer note, and write their coordinates as \(r_i\). Their complete physical force is

\[
f_i(r)=\frac1N\sum_{j\ne i}
\left[2\pi\cot\pi(r_i-r_j)+2\pi i(r_i-r_j)
+S_{\delta_N}(r_i-r_j)\right],
\qquad \delta_N=\frac\beta{N^2}.
\tag{1}
\]

The Jacobian \(J=Df(r)\) is complex symmetric and has zero row and column sums. Let \(I\) be the union of its seam windows, let \(E=I^c\), and put

\[
s_N=|I|,\qquad
A=J_{II},\qquad
T=J_{EI}A^{-1},\qquad
\mathcal S=J_{EE}-J_{EI}A^{-1}J_{IE}.
\tag{2}
\]

Thus \(\mathcal S\) is the exact exterior Schur complement. It is not a sum of independent bulk blocks. The transfer theorem and the Dirichlet estimate give, after the sufficiently slow stage choice,

\[
\boxed{
\|T\|_{1\to1}\le2,
\qquad
\kappa_N:=\|A^{-1}\|_{2\to2}
\le\frac{C_M R}{N(\log N)^2}.
}
\tag{3}
\]

These estimates apply at the final partially corrected coordinates, since the transfer and Dirichlet arguments hold throughout the partial Newton ball. The diagonal stage choice can ensure

\[
s_N=N^{o(1)},\qquad \kappa_N=N^{-1+o(1)}.
\tag{4}
\]

The same arrays have uniformly bounded coordinates, exact trace zero, and

\[
g_N:=\|f(r)\|_\infty\longrightarrow0,
\qquad h_N:=\max_i|\operatorname{Im}r_i|\longrightarrow0,
\qquad
d_N:=W_1\!\left(\frac1N\sum_i\delta_{r_i},(1-|r|)_+\,dr\right)
\longrightarrow0.
\tag{5}
\]

For all sufficiently large ranks their pairs remain in the fixed source tube used previously. Consequently all source bounds in what follows have constants independent of the stage. The possibly large stage constants remain only in (3) and its rank threshold. All formulas use the actual source at \(\delta_N\).

The common translation survives elimination exactly:

\[
\mathcal S\mathbf1_E=0,
\qquad
\mathcal S^T=\mathcal S,
\qquad
H:=-A^{-1}J_{IE}=-T^T,
\qquad
H\mathbf1_E=\mathbf1_I,
\qquad
\|H\|_{\infty\to\infty}\le2.
\tag{6}
\]

In particular, taking an exterior displacement and solving the linearized seam equations is a bounded continuation in maximum norm. The tangent phase in the proof of (3) has canceled from these identities; it has not been set equal to one.

There is also a genuine local nonlinear reduction. At the partially exact array, \(f_I=0\) and \(A\) is invertible. The finite-dimensional holomorphic implicit-function theorem therefore gives a local graph \(r_I=\psi(r_E)\) of exact seam solutions, with \(D\psi=H\). The reduced exterior force \(r_E\mapsto f_E(\psi(r_E),r_E)\) has derivative exactly \(\mathcal S\). Its algebraic sum is zero, and common translation acts equivariantly. No rank-uniform size of this nonlinear chart is asserted here.

## A pointwise bound for smooth Fourier forcing

Set

\[
w_i=e^{2\pi i r_i},\qquad
a_m=\frac1N\sum_iw_i^m,\qquad
u_m=(w_i^m-a_m)_{i=1}^N,
\qquad 0<|m|\le L.
\tag{7}
\]

The vectors \(u_m\) lie in the exact full trace-zero section. Let \(U\) have these \(2L\) columns, in an ordering fixed throughout the argument. Assume

\[
Lh_N\le1,\qquad g_N\le1.
\tag{8}
\]

There is a uniform constant \(C\) such that

\[
\boxed{
\|u_m\|_\infty\le C,
\qquad
\|Ju_m\|_\infty\le C L^2
\quad(0<|m|\le L).
}
\tag{9}
\]

This estimate does not follow by applying an absolute row-sum bound to \(J\), which would lose the microscopic scale. It follows from the exact finite-rank identity in the acoustic note. In its notation,

\[
T_i^{\rm cot}=\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j},
\qquad
\frac{T_i^{\rm cot}}N
=\frac{f_i-2\pi i r_i-N^{-1}\sum_{j\ne i}S_{\delta_N}(r_i-r_j)}{2\pi i}.
\tag{10}
\]

The right side of (10) is uniformly bounded by (5), (8), and the complete source bound. For \(n=|m|\) and \(\epsilon=\operatorname{sgn}m\), the exact cotangent response is

\[
(J^{\rm cot}u_m)_i
=4\pi^2n w_i^m
\left(\epsilon\frac{T_i^{\rm cot}}N-1+\frac nN\right)
-8\pi^2\sum_{k=1}^{n-1}(n-k)a_{\epsilon k}w_i^{\epsilon(n-k)}.
\tag{11}
\]

For the band choices below \(L\le N\). Each exponential in (11) is bounded under (8), and the coefficient sum is \(O(n^2)\). The Gaussian response is bounded on \(u_m\), and the complete source derivative has uniformly bounded absolute row sums. This proves (9). The argument retains the original cotangent force through (10), so it remains valid at logarithmically small seam gaps.

## Exact Schur identity

For any full vectors \(u,v\), complex symmetry gives

\[
\boxed{
v_E^T\mathcal S u_E
=v^TJu-(Jv)_I^TA^{-1}(Ju)_I.
}
\tag{12}
\]

The transpose is bilinear, not Hermitian. To verify (12), expand its right side using
\((Ju)_I=Au_I+J_{IE}u_E\); the terms containing \(u_I\) or \(v_I\) cancel, and the remaining exterior term is exactly (2).

For the Fourier pair \(v=u_{-\ell}\), \(u=u_m\), (3) and (9) imply

\[
\left|
\frac1N u_{-\ell,E}^T\mathcal S u_{m,E}
-\frac1N u_{-\ell}^TJu_m
\right|
\le C\frac{s_N\kappa_N L^4}{N}.
\tag{13}
\]

No absolute estimate of \(J_{EI}\) is used in (13). The complete seam-to-exterior and exterior-to-seam feedback is already present in the exact quadratic correction in (12).

The corresponding comparison for the actual Hermitian compression is only slightly larger. Put

\[
q_\ell=\overline{u_\ell}-u_{-\ell},
\qquad \|q_\ell\|_\infty\le C Lh_N.
\tag{14}
\]

Also, directly from (2),

\[
\mathcal S u_{m,E}=(Ju_m)_E-T(Ju_m)_I.
\tag{15}
\]

Subtract the full Hermitian pairing from the exterior pairing, use (12) for their negative-mode parts, and use (15) for their \(q_\ell\) parts. The latter difference is exactly

\[
-q_{\ell,E}^T T(Ju_m)_I-q_{\ell,I}^T(Ju_m)_I.
\tag{16}
\]

Equations (3), (9), and (14) bound (16) in modulus by \(C s_N L^3h_N\). Combining it with (13) and multiplying the entrywise bound by the dimension \(2L\) proves

\[
\boxed{
\left\|
\frac1N U_E^*\mathcal S U_E
-\frac1N U^*JU
\right\|_2
\le C\frac{s_N}{N}
\left(\kappa_N L^5+h_N L^4\right).
}
\tag{17}
\]

This estimate uses the complex transfer norm in (3). Replacing it by a real positive-graph assertion would not prove (17) for the actual array.

## Complete acoustic symbol after elimination

Use the full source coefficients \(C_n(\delta),V_n(\delta)\) defined in the preceding acoustic note, and put

\[
\sigma_m(\delta)
=-4\pi^2|m|+2\pi i
-4\pi i|m|C_{|m|}(\delta)
+4\pi^2m^2V_{|m|}(\delta).
\tag{18}
\]

The established geometric coefficient majorant implies, for every nonzero integer \(m\) and every original regulator,

\[
\operatorname{Re}\sigma_m(\delta_N)
<-0.99\,(4\pi^2|m|).
\tag{19}
\]

Combining (17) with the quantitative full-Jacobian acoustic identity gives

\[
\boxed{
\begin{aligned}
\left\|
\frac1N U_E^*\mathcal S U_E
-\operatorname{diag}\sigma_m(\delta_N)
\right\|_2
\le C\bigg[
&L^2g_N+\frac{L^3}{N}+L^4d_N+L^3h_N\\
&+\frac{s_N\kappa_N L^5}{N}
+\frac{s_Nh_N L^4}{N}\bigg].
\end{aligned}
}
\tag{20}
\]

The full force in (5) bounds the normalized mean force required by the earlier identity. The last two terms in (20) are the new seam Schur error.

Center the restricted columns on the exterior,

\[
\widehat U_E
=U_E-\mathbf1_E\frac{\mathbf1_E^TU_E}{|E|}.
\tag{21}
\]

Because \(\mathcal S\) has zero row and column sums, replacing \(U_E\) by \(\widehat U_E\) leaves every Schur pairing unchanged. Removing \(s_N\) bounded rows and recentering gives the Gram estimate

\[
\boxed{
\left\|\frac1N\widehat U_E^*\widehat U_E-I\right\|_2
\le C\left[L^2(d_N+h_N)+\frac{Ls_N}{N}\right].
}
\tag{22}
\]

Choose \(L=L_N\to\infty\) sufficiently slowly that (8) holds and the right sides of (20) and (22) tend to zero. This is possible along all integer ranks by (4)–(5); no quantitative convergence rate for the contour detour is needed. Then, for all sufficiently large ranks,

\[
\boxed{
-\operatorname{Re}\frac1N
\langle\widehat U_Ec,\mathcal S\widehat U_Ec\rangle
\ge0.98\,(4\pi^2)
\sum_{0<|m|\le L_N}|m|\,|c_m|^2.
}
\tag{23}
\]

For example, making the norm error in (20) smaller than \(0.01(4\pi^2)\) suffices, since every retained \(|m|\) is at least one. After using (22), the orthogonal compression of \(\mathcal S\) to

\[
\mathcal A_N=\operatorname{ran}\widehat U_E
\subset\{x\in\mathbb C^E:\mathbf1_E^Tx=0\}
\tag{24}
\]

has inverse norm at most \([0.97(4\pi^2)]^{-1}<0.027\) for all sufficiently large ranks. This is an inverse of the actual growing acoustic compression of the exact exterior Schur complement. It does not assert that \(\mathcal S\) leaves \(\mathcal A_N\) invariant.

## A symmetric decomposition for the remaining inverse

The distinction between a compression and a full inverse is material: \(\mathcal S\mathcal A_N\) has a microscopic component. The following algebra controls both directions of its coupling without assuming that the complex matrix is Hermitian.

For \(m=1,\ldots,L\), form the exterior-centered trigonometric columns

\[
v_m^{c}=\frac{\widehat u_{m,E}+\widehat u_{-m,E}}{\sqrt2},
\qquad
v_m^{s}=\frac{\widehat u_{m,E}-\widehat u_{-m,E}}{\sqrt2\,i}.
\tag{25}
\]

Let \(Y\) be the matrix of these columns divided by \(\sqrt N\). Both \(Y^*Y\) and the complex-bilinear Gram matrix \(G=Y^TY\) tend to the identity for the sufficiently slow band choice. The latter follows directly from the same moment estimates: the folded triangle makes the sine and cosine columns orthonormal, and the thin complex perturbation changes their pairings by a vanishing amount.

For sufficiently large ranks define

\[
Z=YG^{-1/2},\qquad
Z^TZ=I,\qquad
P=ZZ^T,\qquad Q=I-P
\tag{26}
\]

on the exterior trace-zero section. The inverse square root is the convergent analytic branch around \(I\). It is symmetric, so \(P^T=P\) and \(Q^T=Q\). Their Euclidean operator norms are bounded independently of rank. These projections generally are not Hermitian; this is deliberate, because transposition is the symmetry the actual Jacobian possesses.

The acoustic block

\[
\mathcal A=Z^T\mathcal S Z
\tag{27}
\]

has a uniformly bounded inverse. One can see this without amplifying a Gram error by \(L\): the exact bilinear estimate (12) and the moment derivation of the acoustic identity give

\[
\left\|Y^T\mathcal S Y
-\operatorname{diag}_{m=1,\ldots,L}
\bigl(\sigma_m,\sigma_m\bigr)\right\|_2
\le C\left[
L^2g_N+\frac{L^3}{N}+L^4d_N
+\frac{s_N\kappa_N L^5}{N}\right].
\tag{28}
\]

There is no Hermitian-conjugation error in (28). The uniform lower bound (19), followed by the bounded congruence \(G^{-1/2}\), proves the claim for (27).

The cross blocks are

\[
\mathcal B=Z^T\mathcal S Q,
\qquad
\mathcal C=Q\mathcal S Z,
\qquad
\mathcal D=Q\mathcal S Q\big|_{\operatorname{ran}Q}.
\tag{29}
\]

Since \(\mathcal S\) and \(Q\) are symmetric, the ambient matrices obey \(\mathcal B=\mathcal C^T\), so their ambient Euclidean operator norms agree. Restricting \(\mathcal B\) to \(\operatorname{ran}Q\) cannot increase its norm. To bound them, (9), (15), and the transfer estimate give, for each Fourier column,

\[
\|\mathcal S u_{m,E}\|_2
\le C L^2\sqrt N+2C s_N L^2.
\tag{30}
\]

Combining the \(2L\) columns, dividing by \(\sqrt N\), and applying the bounded matrices in (26) yields

\[
\boxed{
\|\mathcal B\|_2+\|\mathcal C\|_2
\le C L^{5/2}\left(1+\frac{s_N}{\sqrt N}\right).
}
\tag{31}
\]

For (31), a restriction to \(\operatorname{ran}Q\) can only decrease the ambient Euclidean norm; an exact equality of the two restricted norms is not needed. Equivalently one can use the ambient matrices \(Z^T\mathcal S Q\) and \(Q\mathcal S Z\), whose transpose norms agree exactly.

This makes a useful remaining sufficient condition explicit. Suppose the actual complementary block in (29) is invertible. Extend its inverse by zero on the acoustic range and put

\[
\boxed{
\mathcal K_N=Q\mathcal D^{-1}Q,
\qquad
\|\mathcal K_N\|_2\le C_0,
\qquad
\eta_N:=\|\mathcal K_N\mathcal C\|_2,
\qquad
\eta_N L_N^{5/2}
\left(1+\frac{s_N}{\sqrt N}\right)\longrightarrow0.
}
\tag{32}
\]

The inverse is measured in the ordinary induced Euclidean norm, with the bounded projections in (26) explicitly retained. The extended inverse is complex symmetric: it is uniquely characterized by
\((Q\mathcal S Q)\mathcal K_N=\mathcal K_N(Q\mathcal S Q)=Q\) and \(P\mathcal K_N=\mathcal K_NP=0\), and transposition preserves these identities. Thus
\(\mathcal B\mathcal K_N=(\mathcal K_N\mathcal C)^T\). In particular, (32) controls the reverse cross response as well. The acoustic Schur correction obeys

\[
\|\mathcal B\mathcal K_N\mathcal C\|_2
\le C\eta_N L_N^{5/2}
\left(1+\frac{s_N}{\sqrt N}\right)=o(1).
\tag{33}
\]

Since \(\mathcal A^{-1}\) is bounded, \(\mathcal A_{\rm eff}=\mathcal A-\mathcal B\mathcal K_N\mathcal C\) is invertible for all sufficiently large ranks. The exact block inverse can be written without choosing an orthogonal basis for \(\operatorname{ran}Q\):

\[
\mathcal S^{-1}
=\mathcal K_N
+(Z-\mathcal K_N\mathcal C)
\mathcal A_{\rm eff}^{-1}
(Z^T-\mathcal B\mathcal K_N).
\]

The bounded projections (26) and hypotheses (32)–(33) therefore prove

\[
\boxed{
\|\mathcal S^{-1}\|_{2\to2}\le C
\quad\hbox{on the exterior trace-zero section}.
}
\tag{34}
\]

For the slow-stage arrays (4), \(s_N/\sqrt N\to0\), so the small-response hypothesis is simply \(L_N^{5/2}\eta_N\to0\). No fixed power of \(N\) is demanded. In contrast, the cruder sufficient condition \(L_N^5\|\mathcal D^{-1}\|_2\to0\) would demand decay of the entire complementary inverse; that is not a suitable expected target when the complement retains acoustic frequencies just above \(L_N\). Equation (32) only asks for small response on a specified forcing range while allowing the rest of the inverse to stay bounded.

This forcing range has a concrete physical description. For every fixed nonzero \(m\), let \(\widehat v_{m,E}^{\rm lift}\) be the exterior-centered vector with entries \(r_iw_i^m\). The complete Fourier identity, now using \(g_N\to0\) in maximum norm, and (15) imply

\[
\frac1{\sqrt N}Q\mathcal S\widehat u_{m,E}
=\tau_m(\delta_N)
\frac1{\sqrt N}Q\widehat v_{m,E}^{\rm lift}+o_{\ell^2}(1),
\qquad
\tau_m(\delta)
=-\operatorname{sgn}(m)4\pi^2|m|
\left[1-|m|C_{|m|}(\delta)\right].
\]

Indeed, the acoustic term \(\sigma_m\widehat u_{m,E}\) is killed by \(Q\), the full Fourier error tends to zero uniformly at a fixed mode, and the seam-transfer error has Euclidean norm at most \(C_m s_N=o(\sqrt N)\). The lift-weighted vectors have vanishing limiting projection on each fixed acoustic mode because every triangular lift-weighted moment is zero. Thus (32) asks the complementary inverse to relax this retained optical forcing; it does not discard that forcing from the Jacobian.

The matrix \(\mathcal D\) itself contains the full nonperiodic bulk, the exact seam Schur coupling, and the full physical source. Neither its bounded inverse nor the directional response estimate in (32) is proved here. A frozen-cell inverse or a sampled Bloch gap does not establish them.

## Reconstruction and remaining limitation

For completeness, condition (32) would also imply a subpolynomial Euclidean inverse bound for the original full trace-zero Jacobian. Given a full trace-zero forcing \(b\), solve

\[
x_E=\mathcal S^{-1}(b_E-Tb_I),
\qquad
x_I=A^{-1}b_I+Hx_E,
\tag{35}
\]

and subtract the common mean from \(x\). The right side of the first equation has exterior sum zero because
\(\mathbf1_E^TT=-\mathbf1_I^T\), so this reconstruction is well-defined. From (6), each of the \(s_N\) rows of \(H\) has absolute sum at most two; therefore

\[
\|H\|_2=\|T\|_2\le\|H\|_{\rm F}\le2\sqrt{s_N}.
\tag{36}
\]

Equations (34)–(36), followed by the norm-decreasing trace projection, give the conditional estimate

\[
\left\|\left.J\right|_{\sum x_i=0}^{-1}\right\|_2
\le C(1+s_N)+\kappa_N=N^{o(1)}.
\tag{37}
\]

Neither (32) nor its stronger local Bloch or variable-cell consequences have been proved here. Even (37), if obtained, would still need a nonlinear estimate in a norm controlling relative microscopic strain: a small unscaled maximum force and a Euclidean inverse alone do not ensure that Newton displacement remains inside the vector guard. Thus exact all-rank criticality, original-cycle incidence, and the coefficient entropy proposition remain open.

The unconditional advance is (17)–(23): the growing seam block can be solved and eliminated while the complete physical acoustic inverse survives its actual complex feedback. The global gap is now stated in (32) as an estimate on one specified complementary operator, with both of its couplings already bounded in (31).
