# Degree-aware projection of the contracted Schur matrix

Date: 2026-10-25. Batch 40, based on commit 60401a4. The exploration entry was reread in full. This note retains the determinant-charge cutoff in the Hilbert–Schmidt norm of the complete contracted matrix. It gives an exact projection identity, a reverse-degree recurrence, and a finite Hall–Littlewood factorization for the pure-vector self weight. It also proves a limitation: at fixed ranks the retained projection does not change the leading singularity as the reverse-degree weight approaches one. An all-\(N\) rank-two formula quantifies that limitation exactly. No assertion about the unresolved macroscopic signed sector sum or the entropy proposition follows.

## Exact projected norm

Let \(\mathcal H_m=L^2_{\mathrm{class}}(U(m),dU)\), with irreducible characters \(\chi_\alpha\) indexed by dominant integer signatures \(\alpha_1\ge\cdots\ge\alpha_m\). Let \(\mathcal H_m^+\) be the closed span of polynomial characters \(s_\mu\), where \(\mu\) is a partition of length at most \(m\).

Let \(F\) be a continuous class function satisfying

$$
F(e^{i\theta}U)=F(U),\qquad F(U^{-1})=F(U).
\tag{1}
$$

The complete self weight from [batch 39](global-fredholm-signed-contraction-39.md),

$$
F_t(U)=\exp\sum_{k\ge1}
\frac{p^k-\delta_k(t)}k|\operatorname{Tr}U^k|^2,
\tag{2}
$$

has these properties wherever its mode series converges. No expansion or modulus of \(F_t\) is needed below.

Write \(d=mN\). The matrix in that note is

$$
C^{N}_{d+j,j}(F)_{\lambda\mu}
=\int_{U(m)}
F(U)\det(U)^{-N}s_\lambda(U)s_\mu(U^{-1})\,dU,
\tag{3}
$$

with \(|\lambda|=d+j\), \(|\mu|=j\), and both lengths at most \(m\). Let \(\Pi_{-N}\) be orthogonal projection in \(\mathcal H_m\) onto signatures satisfying

$$
\alpha_m\ge-N.
\tag{4}
$$

Then

$$
\boxed{
H_{N,j}(F):=\|C^N_{d+j,j}(F)\|_{\mathrm{HS}}^2
=\sum_{\substack{\mu\vdash j\\\ell(\mu)\le m}}
\left\|\Pi_{-N}(F s_\mu)\right\|_2^2.
}
\tag{5}
$$

The right side retains the output central degree \(j\), since \(F\) is invariant under the center. Thus it projects precisely onto signatures with

$$
\sum_i\alpha_i=j,\qquad \alpha_m\ge-N,
\tag{6}
$$

rather than onto all characters of that central degree.

To prove (5), invert \(U\) in (3), obtaining

$$
C^N_{\lambda\mu}
=\left\langle F\det(U)^N s_\mu,s_\lambda\right\rangle.
$$

Multiplication by \(\det^N\) shifts every signature by \((N^m)\) and is unitary on \(\mathcal H_m\). The polynomial output condition is therefore exactly (4). The center fixes the output degree, so no additional degree sector occurs in Parseval's sum.

For \(0\le z<1\), define the reverse-degree generating function

$$
\mathscr S_N(z;F)=\sum_{j\ge0}z^jH_{N,j}(F).
\tag{7}
$$

Let \(T_z:\mathcal H_m^+\to\mathcal H_m\) send \(s_\mu\) to \(z^{|\mu|/2}s_\mu\), and let \(M_F\) denote multiplication by \(F\). Since

$$
\|T_z\|_{\mathrm{HS}}^2
=P_m(z):=\sum_{\ell(\mu)\le m}z^{|\mu|}
=\prod_{k=1}^m(1-z^k)^{-1},
$$

\(M_FT_z\) is Hilbert–Schmidt. Equation (5) sums to the exact operator identity

$$
\boxed{
\mathscr S_N(z;F)
=\|\Pi_{-N}M_FT_z\|_{\mathrm{HS}}^2.
}
\tag{8}
$$

In particular, the precise difference from the Bessel bound is

$$
\boxed{
\begin{aligned}
\mathscr B(z;F)-\mathscr S_N(z;F)
&=\|(1-\Pi_{-N})M_FT_z\|_{\mathrm{HS}}^2,\\
\mathscr B(z;F)
&=\int_{U(m)}|F(U)|^2W_{m,z}(U)\,dU.
\end{aligned}
}
\tag{9}
$$

The Schur Cauchy identity identifies \(\mathscr B=\|M_FT_z\|_{\mathrm{HS}}^2\). All sums converge absolutely at every fixed \(z<1\). This is a projected multiplication-operator formula for the actual complete self weight.

## Reverse degree and determinant shift

Every input partition has a unique decomposition

$$
\mu=\nu+(k^m),\qquad \nu_m=0,\qquad k\ge0.
$$

Since \(\Pi_{-N}\det^k=\det^k\Pi_{-(N+k)}\), equation (8) also gives

$$
\mathscr S_N(z;F)
=\sum_{k\ge0}z^{mk}
\sum_{\substack{\nu_m=0\\\ell(\nu)\le m}}
z^{|\nu|}
\|\Pi_{-(N+k)}(F s_\nu)\|_2^2.
\tag{10}
$$

Equivalently,

$$
\boxed{
\mathscr S_N(z;F)-z^m\mathscr S_{N+1}(z;F)
=\sum_{\nu_m=0}z^{|\nu|}
\|\Pi_{-N}(F s_\nu)\|_2^2.
}
\tag{11}
$$

At fixed reverse degree the same statement reads

$$
H_{N,j}(F)
=H_{N+1,j-m}(F)
+\sum_{\substack{\mu\vdash j\\\mu_m=0}}
\|\Pi_{-N}(F s_\mu)\|_2^2,
\tag{12}
$$

with \(H_{N+1,j-m}=0\) for \(j<m\). The cutoff becomes less restrictive as the input acquires full columns; this dependence would be lost by retaining only the total reverse degree.

Also, \(\mathscr S_N\) is nondecreasing in \(N\), and

$$
\lim_{N\to\infty}\mathscr S_N(z;F)=\mathscr B(z;F)
\tag{13}
$$

for each fixed \(m,z,F\). This follows from the increasing projections \(\Pi_{-N}\to1\), applied in Hilbert–Schmidt norm.

## Exact Hall–Littlewood factorization at the reference weight

For \(F=W_{m,p}\), the complete coefficient matrix has a finite formula at every \(j,N\):

$$
\boxed{
C^N_{\lambda\mu}(W_{m,p})
=
\sum_{\substack{\tau\vdash j\\\ell(\tau)\le m}}
\frac{K_{\lambda,\tau+(N^m)}(p)\,K_{\mu\tau}(p)}
{b_{\tau+(N^m)}(p)}.
}
\tag{14}
$$

Here \(K_{\lambda\nu}\) are Kostka–Foulkes polynomials in the convention \(s_\lambda=\sum_\nu K_{\lambda\nu}P_\nu\), and

$$
b_{\tau+(N^m)}(p)
=\phi_{m-\ell(\tau)}(p)b_\tau(p).
\tag{15}
$$

To derive (14), use the inverted form of (3), expand both Schur polynomials in the finite Hall–Littlewood basis, and use

$$
\det(U)^N P_\tau(U;p)=P_{\tau+(N^m)}(U;p).
$$

Every shifted partition has length \(m\), so its finite scalar product is \(1/b_{\tau+(N^m)}\). This gives (14), including the finite-length norm correction (15). For \(j=0\) it reduces to the rectangular projection coefficient \(K_{\lambda,(N^m)}(p)/\phi_m(p)\) from [batch 39](global-fredholm-projected-norm-39.md).

For the full \(F_t\), (8) keeps multiplication by the entire self exponential inside the same cutoff. Expanding a specified physical coefficient of that exponential gives a finite sum of Laurent-polynomial multiplication operators acting on (14); no fixed-mode approximation is required for such a coefficient. The present note does not bound that expansion uniformly in a growing physical surplus.

## Rank-two closed formula

For \(m=2\), the reference case can be summed exactly in the reverse degree. Put \(s=|p|\), \(0<|p|<1\), and \(\phi_2(p)=(1-p)(1-p^2)\). Then, for every integer \(N\ge0\) and \(0\le z<1\),

$$
\boxed{
\mathscr S_N(z;W_{2,p})
=\mathscr B(z;W_{2,p})
\left[
1-\frac{s^{2N+2}(1-z^2)}{1-s^4z^2}
\right],
}
\tag{16}
$$

where

$$
\boxed{
\mathscr B(z;W_{2,p})
=\frac{1+s^2z}
{|\phi_2(p)|^2(1-z)(1-z^2)(1-s^2)|1-pz|^2}.
}
\tag{17}
$$

These formulas retain the complex phase through \(|1-pz|^2\). Their ratio depends only on the modulus.

Here is a derivation. For the zero-central-charge rank-two character

$$
\chi_r(y)=\sum_{k=-r}^{r}y^k,\qquad r=0,1,\ldots,
$$

the geometric identity

$$
\phi_2(p)W_{2,p}(U)=\sum_{r\ge0}p^r\chi_r(U)
\tag{18}
$$

is immediate. Write the reverse degree as \(j=2n+\epsilon\), \(\epsilon\in\{0,1\}\). The input spins are \(a+\epsilon/2\), \(0\le a\le n\), and the allowed output spins are \(b+\epsilon/2\), \(0\le b\le N+n\). The elementary rank-two character product gives the exact entries

$$
C^{N}_{b,a}
=\frac1{\phi_2(p)}
\sum_{r=|b-a|}^{a+b+\epsilon}p^r
=\frac{p^{|b-a|}-p^{a+b+\epsilon+1}}
{(1-p)\phi_2(p)}.
\tag{19}
$$

Thus \(H_{N,2n+\epsilon}\) is the finite sum of the squared moduli of (19) over this rectangle of \(a,b\).

For the missing rows \(b>N+n\), one has \(b>a\), and the numerator in (19) is \(p^{b-a}(1-p^{2a+\epsilon+1})\). Sum first over \(b\), then put \(n=a+c\), and finally sum over \(a,c,\epsilon\). The exact defect is

$$
\mathscr B-\mathscr S_N
=\frac{s^{2N+2}}
{|\phi_2(p)|^2(1-s^2)(1-z)|1-pz|^2(1-s^2z)}.
\tag{20}
$$

One useful intermediate simplification is

$$
\sum_{j\ge0}z^j|1-p^{j+1}|^2
=\frac{|1-p|^2(1-s^2z^2)}
{(1-z)|1-pz|^2(1-s^2z)}.
\tag{21}
$$

To compute \(\mathscr B\), use (18) for \(p,\overline p,z\). The integral of three rank-two integer-spin characters is one precisely when their three spins satisfy the triangle inequalities. The generating function of such triples is

$$
\sum_{\substack{a,b,c\ge0\\|a-b|\le c\le a+b}}
p^a\overline p^{\,b}z^c
=\frac{1+s^2z}{(1-s^2)(1-pz)(1-\overline pz)}.
\tag{22}
$$

Indeed, triples of even total sum are parametrized by \((a,b,c)=(i+j,i+k,j+k)\), and odd total sum adds one to each entry. Dividing (22) by \(|\phi_2(p)|^2\phi_2(z)\) proves (17). Combining (17) and (20) gives (16).

In particular,

$$
(1-s^{2N+2})\mathscr B(z;W_{2,p})
\le\mathscr S_N(z;W_{2,p})
\le\mathscr B(z;W_{2,p}).
\tag{23}
$$

At \(z=0\), (16) reproduces the finite rectangular norm \(\sum_{r=0}^{N}s^{2r}\), divided by \(|\phi_2(p)|^2\). At fixed \(z\), the relative Bessel loss is exponentially small as \(N\) grows. At fixed \(N\), that relative loss tends to zero as \(z\uparrow1\). This is an exact statement for all \(N\), not an inference from small-rank numerics.

## Leading reverse-degree singularity

The latter conclusion holds for every fixed \(m,N\) and every nonzero continuous \(F\) satisfying (1):

$$
\boxed{
\frac{\mathscr S_N(z;F)}{\mathscr B(z;F)}
\longrightarrow1\qquad(z\uparrow1).
}
\tag{24}
$$

More precisely, both functions have the same leading coefficient:

$$
\boxed{
\lim_{z\uparrow1}(1-z)^m\mathscr S_N(z;F)
=\lim_{z\uparrow1}(1-z)^m\mathscr B(z;F)
=\frac1{m!}\int_{\mathbb T^m}|F(U)|^2
\prod_{i=1}^m\frac{d\theta_i}{2\pi}.
}
\tag{25}
$$

The final integral uses flat torus measure, not Haar measure.

First suppose \(F\) is a symmetric Laurent polynomial. Choose an integer \(K\ge0\) such that \(\det^K F\) is a polynomial. If an input partition satisfies \(\mu_m\ge K-N\), then \(\det^N F s_\mu\) is polynomial, and its projection defect vanishes exactly. With \(L=\max(K-N,0)\), the number of possibly excluded input columns, counted with their reverse-degree weights, is

$$
\sum_{\mu_m<L}z^{|\mu|}
=(1-z^{mL})P_m(z).
$$

Hence

$$
0\le\mathscr B-\mathscr S_N
\le\|F\|_\infty^2(1-z^{mL})P_m(z)
=o(P_m(z)).
\tag{26}
$$

For continuous \(F\), approximate uniformly by center-invariant symmetric Laurent polynomials \(F_\varepsilon\). Such approximation follows by averaging a Laurent approximation over permutations and the center. The Hilbert–Schmidt triangle inequality in (9) gives

$$
\sqrt{\mathscr B(F)-\mathscr S_N(F)}
\le
\sqrt{\mathscr B(F_\varepsilon)-\mathscr S_N(F_\varepsilon)}
+\varepsilon\sqrt{P_m(z)}.
\tag{27}
$$

Divide by \(\sqrt{P_m(z)}\), let \(z\uparrow1\), and then let \(\varepsilon\downarrow0\). Thus the defect is \(o(P_m(z))\) for the complete continuous self weight as well.

Finally, the Weyl formula gives

$$
(1-z)^m\mathscr B(z;F)
=\frac1{m!}\int_{\mathbb T^m}|F(U)|^2
\prod_{i<j}
\frac{|1-u_i/u_j|^2}{|1-zu_i/u_j|^2}
\prod_i\frac{d\theta_i}{2\pi}.
\tag{28}
$$

Each ratio tends to one away from the coincidence set and is at most \(1/z\). Dominated convergence proves the second limit in (25). Since \((1-z)^mP_m(z)\to1/m!\), the defect estimate proves the first. Nonzero continuous \(F\) makes the common constant positive, proving (24).

Thus retaining the finite-charge projector does not, by itself, remove the reverse-degree boundary singularity at fixed ranks. This result does not exchange \(z\uparrow1\) with a macroscopic \(m,N\) limit. It identifies an exact obstruction to expecting a uniform improvement of the Bessel bound from that projector alone.

## Author certificate

Run

~~~sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/global_fredholm_degree_projection_40.py
~~~

The [script](global_fredholm_degree_projection_40.py) verifies the rational identities underlying (16), (20), and (21) with independent formal variables for \(p\) and its conjugate. It also checks the first seven reverse-degree coefficients for \(N=1,2,3\) at the actual rational complex nome, comparing the finite matrix (19) with the rational generating function. Its [output](global-fredholm-degree-projection-40.json) records these exact checks. The general projection, determinant recurrence, and fixed-rank singularity theorem are proved above and do not rely on finite-rank extrapolation.

## Remaining task

Equations (5), (8), (11), and (14) retain the finite-charge constraint that the original Bessel step discarded. They can be inserted into the signed block contraction without modifying the complete self weight. The positive norm generating function still loses the transpose-versus-adjoint cancellation and the phases between reverse degrees. Equations (24)–(25) show why restoring the projector alone need not resolve that loss. A useful macroscopic improvement must control the jointly growing cutoff or retain further signed reverse-kernel structure.
