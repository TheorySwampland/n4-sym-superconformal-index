# Finite boundary minor and exact physical-jet locality

Date: 2026-10-25. Batch 44, baseline 3ee47cb. The exploration entry was reread in full. This note retains the complete complex self weight in the determinant-charge Hilbert–Schmidt norm. It represents the charge cutoff by an \(N\)-dimensional one-particle boundary and gives an exact finite sum of bordered Cauchy minors coupled to the interacting bath. Separately, the entire physical jet through degree \(D\) only requires \(\exp(O(\sqrt D))\) configurations below that boundary, each containing at most \(\sqrt D\) particles. This is an exact support reduction. It does not estimate their amplitudes or prove a new middle-sector bound.

## Exterior representation

Let \(F\) be a continuous class function on \(U(m)\) satisfying

$$
F(e^{i\theta}U)=F(U),\qquad F(U^{-1})=F(U).
\tag{1}
$$

The complete physical self weight has these properties. Retain the norm from [batch 40](global-fredholm-degree-projection-40.md):

$$
\mathscr S_{m,N}(z;F)
=\sum_{\ell(\mu)\le m}z^{|\mu|}
\|\Pi_{-N}(Fs_\mu)\|_2^2,
\qquad 0<z<1,
\tag{2}
$$

where \(\Pi_{-N}\) keeps dominant signatures with smallest part at least \(-N\).

Put \(\mathcal H=L^2(S^1)\), \(e_k(u)=u^k\), and

$$
\mathcal H_+=\overline{\operatorname{span}}\{e_k:k\ge0\},
\qquad
\mathcal B_N=\operatorname{span}\{e_{-1},\ldots,e_{-N}\},
\qquad
M=\frac{m(m-1)}2.
\tag{3}
$$

Multiplication by the Weyl alternant, divided by \(\sqrt{m!}\), is a unitary map from class \(L^2(U(m))\) to \(\bigwedge^m\mathcal H\). It sends a signature \(\alpha\) to the normalized Slater determinant with occupied momenta

$$
A_\alpha=\{\alpha_i+m-i:1\le i\le m\}.
\tag{4}
$$

Consequently the charge projector is exactly

$$
\Pi_{-N}\longleftrightarrow
\bigwedge\nolimits^m q_{\ge-N},
\qquad
q_{\ge-N}=q_{\ge0}+\sum_{r=1}^N|e_{-r}\rangle\langle e_{-r}|.
\tag{5}
$$

Let \(D_z e_k=z^ke_k\) on \(\mathcal H_+\), and let \(\mathsf M_F\) denote multiplication by the full symmetric function \(F(u_1,\ldots,u_m)\) on the exterior space. The thermal normalization is

$$
\boxed{
\mathscr S_{m,N}(z;F)
=z^{-M}
\left\|
\bigwedge\nolimits^m q_{\ge-N}\,
\mathsf M_F\,
\bigwedge\nolimits^m D_z^{1/2}
\right\|_{\mathrm{HS}}^2.
}
\tag{6}
$$

Indeed, a polynomial character \(s_\mu\) has exterior energy \(\sum_i(\mu_i+m-i)=|\mu|+M\). The factor \(z^{-M}\) in (6) is therefore necessary.

For \(S\subseteq\{1,\ldots,N\}\), write \(k=|S|\), \(R_S=\sum_{r\in S}r\), and let

$$
\iota_S:\bigwedge\nolimits^{m-k}\mathcal H_+
\longrightarrow\bigwedge\nolimits^m\mathcal H
\tag{7}
$$

insert the occupied modes \(\{e_{-r}:r\in S\}\), with one fixed ordering. The summands for distinct \(S\) are orthogonal. Thus

$$
\boxed{
\mathscr S_{m,N}(z;F)
=\sum_{\substack{S\subseteq\{1,\ldots,N\}\\|S|\le m}}
\mathscr H_S(z;F),
\qquad
\mathscr H_S(z;F)
=z^{-M}\left\|
\iota_S^*\mathsf M_F\bigwedge\nolimits^m D_z^{1/2}
\right\|_{\mathrm{HS}}^2.
}
\tag{8}
$$

Every summand is nonnegative. The negative boundary has dimension \(N\); the positive bath remains infinite-dimensional and interacting. In particular, \(\mathscr H_\varnothing=\mathscr S_{m,0}\). This statement includes the actual \(F\), without expanding or taking the modulus of its self factor.

## Bordered Cauchy minor

Choose any \(z<a<1\) and put \(b=z/a\). For torus eigenvalue tuples \(U=(u_1,\ldots,u_m)\), \(V=(v_1,\ldots,v_m)\), define

$$
C_a(U,V)_{ij}=\frac1{1-au_i/v_j},
\qquad
E_S(U)_{i,r}=u_i^{-r},
\qquad
E_S(V)^*_{r,j}=v_j^r.
\tag{9}
$$

Here the star denotes the torus conjugate transpose of the displayed monomial matrix. Write \(d\mathbf u=\prod_i du_i/(2\pi i u_i)\) for the flat torus measure. The boundary contribution in (8) is exactly

$$
\boxed{
\begin{aligned}
\mathscr H_S(z;F)
={}&\frac{z^{-M}a^{-R_S}(-1)^k}{(m!)^2}
\int F(U)\overline{F(V)}\\
&\quad\times
\det\begin{pmatrix}
C_a(U,V)&E_S(U)\\
E_S(V)^*&0
\end{pmatrix}
\det C_b(V,U)\,d\mathbf u\,d\mathbf v .
\end{aligned}
}
\tag{10}
$$

Despite the signed integrand in (10), the completed expression is the nonnegative norm in (8). It is independent of the auxiliary split \(a,b\).

The two ingredients are the elementary one-particle identity

$$
\frac{(v/u)^N}{1-au/v}
=\frac{a^N}{1-au/v}
+\sum_{r=1}^N a^{N-r}(v/u)^r
\tag{11}
$$

and the Cauchy determinant identity

$$
\det C_a(U,V)
=a^M\Delta(U)\Delta(V^{-1})
\prod_{i,j}(1-au_i/v_j)^{-1}.
\tag{12}
$$

The product of the determinants with parameters \(a,b\) cancels both Haar Vandermonde factors, contributing \(z^M\). Expanding the exterior power of the finite-rank addition in (11) gives (10), including \(a^{-R_S}\). The inversion symmetry in (1) identifies the resulting trace with (6). Equivalently, multiplication by \(F\) has a symmetric matrix in the Slater Fourier basis, as follows by inverting every torus variable.

For completeness, the independence from \(a\) also follows directly in the exterior basis. Center invariance makes \(\mathsf M_F\) commute with total Fourier energy. Each nonzero matrix element therefore has equal input and output energy, so its two weights combine as \(a^Eb^E=z^E\).

There is a finite-dimensional minor form of (10). At distinct generic eigenvalues put

$$
\mathcal R_S(U,V;a)
=E_S(V)^*C_a(U,V)^{-1}E_S(U),
\qquad
K_a(U,V^{-1})=\prod_{i,j}(1-au_i/v_j)^{-1}.
\tag{13}
$$

Taking the block Schur complement and using (12) gives

$$
\boxed{
\mathscr H_S(z;F)
=a^{-R_S}
\int_{U(m)^2}
F(U)\overline{F(V)}
K_a(U,V^{-1})K_b(V,U^{-1})
\det\mathcal R_S(U,V;a)\,dU\,dV.
}
\tag{14}
$$

The determinant in (14) has size \(k\le N\). Apparent singularities in \(C_a^{-1}\) at coincident eigenvalues are interpreted through the nonsingular bordered expression (10). Summing its principal minors gives an \(N\times N\) determinant insertion, while leaving the same uncharged two-species bath. This is a separation of the finite boundary from that bath, not an estimate of the bath.

## Exact physical Taylor locality

Now set

$$
p=\frac9{10}-\frac i4,\qquad
F_t=W_{m,p}\mathsf B(t),
\qquad
\mathsf B(t)=\exp\left[-\sum_{r\ge1}\frac{\delta_r(t)}r
\rho_r\rho_{-r}\right]
=\sum_{\ell\ge0}t^\ell B_\ell,
\tag{15}
$$

where

$$
\delta_r(t)
=(1-p^r)\left[\frac{1-t^{3r}/p^r}{(1-t^r)^3}-1\right]
=O(t^r),
\qquad
\rho_r=\sum_{i=1}^m u_i^r.
\tag{16}
$$

The same notation denotes the corresponding multiplication operators. In the bilateral exterior space, \(\rho_r=d\Gamma(S^r)\), where \(S e_j=e_{j+1}\). A term of \(\rho_r\rho_{-r}\) either leaves an occupation set unchanged or moves two momenta by \(+r,-r\). It preserves total energy.

For increasing occupation sets \(A=(a_1<\cdots<a_m)\), \(B=(b_1<\cdots<b_m)\) of equal energy, define

$$
\mathfrak d(A,B)=\frac12\sum_{i=1}^m|a_i-b_i|.
\tag{17}
$$

Ordered matching minimizes the one-dimensional transport cost. A nonzero matrix element of \(\rho_r\rho_{-r}\) has \(\mathfrak d\le r\). Since each occurrence costs physical degree at least \(r\), the triangle inequality proves the exact support statement

$$
\boxed{
\langle B,B_\ell A\rangle\ne0
\quad\Longrightarrow\quad
\sum_i a_i=\sum_i b_i,\qquad
\mathfrak d(A,B)\le\ell.
}
\tag{18}
$$

No coefficient modulus is taken here. All mode contributions to a fixed physical degree are retained.

Fix an integer Hardy wall \(h\). If \(A\) has \(k\) occupied modes below \(h\), define its boundary cost

$$
\varepsilon_h(A)
=\sum_{a_i<h}(h-a_i)+\frac{k(k-1)}2.
\tag{19}
$$

If every \(b_i\ge h\), then \(b_i\ge h+i-1\). The first \(k\) ordered pairs give

$$
\mathfrak d(A,B)
=\sum_i(b_i-a_i)_+
\ge\sum_{i=1}^k(h+i-1-a_i)
=\varepsilon_h(A).
\tag{20}
$$

Combining (18)–(20), and denoting the corresponding occupation projector by \(\Pi_{\varepsilon_h\le\ell}\), yields

$$
\boxed{
\bigwedge\nolimits^m q_{\ge h}\,B_\ell
=\bigwedge\nolimits^m q_{\ge h}\,B_\ell\,
\Pi_{\varepsilon_h\le\ell}.
}
\tag{21}
$$

The reversed support statement is also valid. In particular, starting on the allowed side, a degree-\(\ell\) physical insertion can produce at most \(\lfloor\sqrt\ell\rfloor\) particles below the wall.

To see the square explicitly, write the negative depths as \(1\le r_1<\cdots<r_k\). Then

$$
\varepsilon_h=\sum_{i=1}^k r_i+\frac{k(k-1)}2\ge k^2.
\tag{22}
$$

Depth and particle number must be distinguished: one particle may reach depth \(\ell\), while the number of particles crossing the wall is at most \(\sqrt\ell\).

## Complete jet and boundary count

The configuration of depths in (22) maps injectively to the partition

$$
(r_k+k-1,\ r_{k-1}+k-2,\ \ldots,\ r_1),
\tag{23}
$$

whose adjacent parts differ by at least two and whose size is exactly \(\varepsilon_h\). Thus the number of possible below-wall configurations with cost at most \(D\) is bounded by

$$
\mathfrak B(D)
\le\sum_{e=0}^D\mathfrak p(e)
\le(D+1)\exp\!\left[\pi\sqrt{2D/3}\right],
\tag{24}
$$

where \(\mathfrak p\) is the ordinary partition number.

Take the actual charge wall \(h=-N\). Equations (21) and (24) give the exact whole-jet identity

$$
\boxed{
\Pi_{-N}\,[\mathsf B(t)]_{\le D}\,\mathsf M_{W_{m,p}}
=\Pi_{-N}\,[\mathsf B(t)]_{\le D}\,
\Pi_{\varepsilon_{-N}\le D}\,\mathsf M_{W_{m,p}}.
}
\tag{25}
$$

The reference factor \(W_{m,p}\) has unrestricted Laurent support. In (25) it is followed by the stated defect projector; it has not been assumed to preserve the Hardy half-space.

Relative to the fixed positive space \(\mathcal H_+\), configurations in the right side of (25) can occupy any subset of \(\{-N,\ldots,-1\}\), followed by a below-\(-N\) configuration counted in (24). Therefore the complete reference-side boundary has at most

$$
2^N\mathfrak B(D)
\tag{26}
$$

occupation patterns, each with at most \(N+\lfloor\sqrt D\rfloor\) negative particles and maximum negative depth at most \(N+D\). The positive bath still contains the remaining particles.

For the complete physical cutoff \(D=24N^2\), these statements become

$$
\boxed{
\begin{aligned}
\text{boundary pattern count}
&\le(24N^2+1)\exp[(4\pi+\log2)N],\\
\text{negative particle count}
&\le N+\lfloor\sqrt{24}\,N\rfloor,\\
\text{negative depth}
&\le N+24N^2.
\end{aligned}
}
\tag{27}
$$

A smaller sector surplus may replace \(D\) in every formula. No physical coefficient below the chosen cutoff has been discarded.

The reduction in (27) controls the number of boundary patterns and the order of their fermion insertions. It does not control the norms of the deep Fourier marks, the remaining interacting bath, or their signed contractions. Such amplitude control is still needed to improve the middle complete-sector range.
