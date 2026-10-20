# Exact scalar spectral zero flow

Date: 2026-10-20. The scalar Cauchy operator satisfies an exact first-order equation for the square of each simple nonzero eigenvalue's logarithmic field velocity. Its right-hand side depends only on the actual eigenvalues. A direct proof uses the rank-one displacement, reflection symmetry, and residues of two Fredholm determinant ratios. It does not require a truncation or a large-field approximation.

The physical eigenvalue germ at zero field has an explicit first nonzero coefficient, delayed to source order \(t^{2j+2}\) for the level starting at \(q^j\). This distinguishes that germ from the stationary vacuum spectrum, which also solves the squared flow. No uniform continuation from this germ to \(t=Nc\), and no occupied spectral-ratio theorem, follows here.

## Operator and displacement

Fix \(0<|q|<1\) and set

$$
A_q(t)=D_qT(e^{t(z+z^{-1})}),\qquad
\Xi(s,t)=\det(1+sA_q(t)).
\tag{1}
$$

On \(L^2(\mathbb T,d\theta/(2\pi))\), let

$$
f_t(\theta)=e^{t\cos\theta},\qquad
K_t(\theta,\phi)=
\frac{f_t(\theta)f_t(\phi)}
{1-qe^{i(\theta-\phi)}}.
\tag{2}
$$

The nonzero spectra of \(A_q(t)\) and \(K_t\), with algebraic multiplicity, agree, as do their Fredholm determinants. Both are trace class and analytic in \(t\). This is the scalar factorization used in [finite-beta-grand-spectral-reduction.md](finite-beta-grand-spectral-reduction.md).

Write

$$
(Zu)(\theta)=e^{i\theta}u(\theta),\qquad
(Ju)(\theta)=u(-\theta),
$$

and use the continuous bilinear pairing

$$
\langle u,v\rangle_{\mathrm b}
=\int_{\mathbb T}u(\theta)v(\theta)\,\frac{d\theta}{2\pi}.
$$

Thus \(f\otimes f\) means \(u\mapsto f\langle f,u\rangle_{\mathrm b}\), with no complex conjugation of the source. Directly from the kernel,

$$
\boxed{
K-qZKZ^{-1}=f\otimes f,\qquad
\partial_tK=\frac12\{Z+Z^{-1},K\},\qquad
K^{\mathsf T}=JKJ.
}
\tag{3}
$$

Here the transpose is with respect to the bilinear pairing. Put \(R_s=(1+sK)^{-1}\). The rank-one determinant lemma gives the two exact meromorphic identities

$$
\boxed{
\frac{\Xi(qs,t)}{\Xi(s,t)}
=1-s\langle f,R_sf\rangle_{\mathrm b},
}
\tag{4}
$$

$$
\boxed{
\frac{\Xi(s/q,t)}{\Xi(s,t)}
=1+\frac{s}{q}
\langle f,ZR_sZ^{-1}f\rangle_{\mathrm b}.
}
\tag{5}
$$

For (5), conjugate the first identity in (3) by \(Z^{-1}\) to obtain

$$
q^{-1}Z^{-1}KZ
=K+q^{-1}(Z^{-1}f)\otimes(fZ).
$$

The notation \(fZ\) in this equation denotes the functional \(u\mapsto\langle f,Zu\rangle_{\mathrm b}\). Equations (4)–(5) are initially evaluated where \(\Xi(s,t)\ne0\), and then read as identities of meromorphic functions.

## Closed eigenvalue equation

Suppose \(\lambda_j(t)\ne0\) is algebraically simple on a neighborhood of the source value under consideration. List the other nonzero eigenvalues with algebraic multiplicity, without imposing a modulus ordering. Then

$$
\boxed{
\left(\partial_t\log\lambda_j(t)\right)^2
=4\prod_{k\ne j}
\frac{(\lambda_j-q\lambda_k)(\lambda_j-q^{-1}\lambda_k)}
{(\lambda_j-\lambda_k)^2}.
}
\tag{6}
$$

The logarithmic derivative means \(\lambda_j'/\lambda_j\), so no global logarithm is needed. All eigenvalues on the right are taken at the same \(t\) and the same fixed \(q\). This is a closed infinite spectral relation, not a finite-dimensional system.

### Convergence

Set

$$
\mathfrak f_q(r)
=\frac{(1-qr)(1-q^{-1}r)}{(1-r)^2}
=1+\frac{(2-q-q^{-1})r}{(1-r)^2}.
\tag{7}
$$

Trace class gives \(\sum_k|\lambda_k|<\infty\). For the fixed nonzero simple eigenvalue \(\lambda_j\), the tail therefore satisfies

$$
\sum_{k\ne j}
|\mathfrak f_q(\lambda_k/\lambda_j)-1|<\infty
$$

after removing finitely many terms. The denominators of the finitely many remaining factors are nonzero by simplicity. Consequently the product in (6) converges independently of ordering. It is nonzero unless one of its finite factors vanishes. In particular,

$$
\boxed{
\partial_t\lambda_j=0
\quad\Longleftrightarrow\quad
q\lambda_j\ \text{or}\ q^{-1}\lambda_j
\text{ is another eigenvalue}.
}
\tag{8}
$$

This characterizes a turning point of a simple branch. It gives no equation through a collision of eigenvalues.

### Direct proof

Choose a right eigenvector \(\psi\), a left eigenfunctional \(\ell\), and the rank-one Riesz projection

$$
K\psi=\lambda_j\psi,\qquad
\ell K=\lambda_j\ell,\qquad
\ell(\psi)=1,\qquad
P_j=\psi\otimes\ell.
$$

Reflection symmetry allows the choice

$$
\ell(u)=
\frac{\langle J\psi,u\rangle_{\mathrm b}}
{\langle J\psi,\psi\rangle_{\mathrm b}}.
\tag{9}
$$

The denominator is nonzero for an algebraically simple eigenvalue: otherwise the left and right eigenvectors would pair to zero and the Fredholm alternative would give a generalized eigenvector. Since \(JZJ=Z^{-1}\), transposing a scalar bilinear expression gives

$$
a_j:=\ell(Z\psi)=\ell(Z^{-1}\psi)=:b_j.
\tag{10}
$$

The derivative identity in (3) now yields

$$
\frac{\lambda_j'}{\lambda_j}=a_j+b_j=2a_j.
\tag{11}
$$

Multiplying the displacement identity by \(Z\), or by \(Z^{-1}\) on the left, and taking its diagonal matrix element in this eigenpair gives

$$
(1-q)\lambda_j a_j
=\ell(f)\langle f,Z\psi\rangle_{\mathrm b},
$$

$$
(1-q)\lambda_j b_j
=\ell(Z^{-1}f)\langle f,\psi\rangle_{\mathrm b}.
\tag{12}
$$

Define

$$
\alpha_j=\langle f,P_jf\rangle_{\mathrm b},\qquad
\beta_j=\langle f,ZP_jZ^{-1}f\rangle_{\mathrm b}.
$$

Multiplying (12) shows that

$$
a_jb_j=\frac{\alpha_j\beta_j}{(1-q)^2\lambda_j^2}.
\tag{13}
$$

It remains to compute these two overlaps from the spectrum. Put \(\rho_j=-1/\lambda_j\). Near this simple Fredholm zero,

$$
R_s=\frac{P_j}{1+s\lambda_j}+R_s^{\mathrm{reg}},
\qquad
\Xi(s,t)=(1+s\lambda_j)
\prod_{k\ne j}(1+s\lambda_k).
$$

Multiplying (4)–(5) by \(1+s\lambda_j\) and taking \(s\to\rho_j\) gives

$$
\alpha_j=(1-q)\lambda_j
\prod_{k\ne j}
\frac{1-q\lambda_k/\lambda_j}{1-\lambda_k/\lambda_j},
$$

$$
\beta_j=(1-q)\lambda_j
\prod_{k\ne j}
\frac{1-q^{-1}\lambda_k/\lambda_j}{1-\lambda_k/\lambda_j}.
\tag{14}
$$

These products converge by the same trace-class argument. A \(q\)-neighbor resonance may make one product zero; no division by such a product has occurred. Substituting (14) in (13), then using (10)–(11), proves (6).

### Toda normalization

There is a separate short derivation from the accepted scalar Toda identity in [root-recurrence.md](root-recurrence.md). It also fixes the signs and source normalization in (6). Write \(w=t^2\), \(d=1-q\), \(\mathcal L_w=w\partial_w^2+\partial_w\), and

$$
F(s,w)=\frac{\Xi(s,t)}{V(s)},\qquad
V(s)=(-s;q)_\infty.
$$

The Toda equation and the vacuum product identity are

$$
d^2\mathcal L_w\log F+q
=\frac{s+q}{s+1}
\frac{F(qs,w)F(s/q,w)}{F(s,w)^2},
$$

$$
\frac{V(qs)V(s/q)}{V(s)^2}
=\frac{s+q}{q(s+1)}.
$$

Thus the bilinear equation for the entire determinant is

$$
\boxed{
d^2\left[\Xi\mathcal L_w\Xi-w(\partial_w\Xi)^2\right]
+q\Xi^2
=q\,\Xi(qs,w)\Xi(s/q,w).
}
\tag{15}
$$

At \(s=\rho_j\), let \(P=\prod_{k\ne j}(1-\lambda_k/\lambda_j)\). Then

$$
\partial_w\Xi(\rho_j,w)
=-(\partial_w\log\lambda_j)P,
$$

while the self-factor in the shifted product is

$$
(1-q)(1-q^{-1})=-\frac{d^2}{q}.
$$

Canceling these factors in (15) gives

$$
w(\partial_w\log\lambda_j)^2
=\prod_{k\ne j}\mathfrak f_q(\lambda_k/\lambda_j).
$$

Since \(\partial_t=2t\partial_w\), this is exactly (6). The direct proof above establishes the same relation without assuming Toda.

## Physical source germ

At \(t=0\), \(A_q(0)=D_q\), so every nonzero eigenvalue \(q^j\), \(j\ge0\), is isolated and simple. Let \(\lambda_j(t)\) denote the analytic branch with \(\lambda_j(0)=q^j\). For each fixed \(q\) and \(j\),

$$
\boxed{
\lambda_j(t)
=q^j+
\frac{q^j(1-q^{j+1})}
{((j+1)!)^2(1-q)^{2j+2}}\,
t^{2j+2}
+O_{q,j}(t^{2j+4}).
}
\tag{16}
$$

Consequently,

$$
\boxed{
\partial_t\log\lambda_j(t)
=
\frac{2(j+1)(1-q^{j+1})}
{((j+1)!)^2(1-q)^{2j+2}}\,
t^{2j+1}
+O_{q,j}(t^{2j+3}).
}
\tag{17}
$$

The displayed coefficient is nonzero for \(0<|q|<1\). It specifies the initial sign of the physical branch's square root in (6). It does not assert that (6), with these leading coefficients alone, has a globally unique continuation.

### Boundary expansion

Use the exact bounded similarity from [fermion-root.md](fermion-root.md):

$$
C^{-1}A_q(t)C=D_q+E(t),
$$

$$
E(t)=X_+^{-1}D_qX_-^{-1}
[e^{tS},X_-]X_+,
$$

$$
X_+=e^{btS},\qquad
X_-=e^{atS^*},\qquad
a=\frac1{q-1},\qquad
b=\frac q{1-q}=-qa.
\tag{18}
$$

The exact Hankel product for the commutator gives, entrywise for fixed \(i,j\ge0\),

$$
[e^{tS},e^{atS^*}]_{ij}
=-\sum_{h\ge0}
\frac{a^{j+h+1}t^{i+j+2h+2}}
{(i+h+1)!(j+h+1)!}.
\tag{19}
$$

In (18), the leading power \(t^{i+j+2}\) receives contributions from the left factor \(X_+^{-1}\); every nonconstant contribution from the adjacent \(X_-^{-1}\), the right \(X_+\), or \(h>0\) in (19) adds at least two powers of \(t\). Therefore

$$
E_{ij}(t)=
-\frac{a^{j+1}t^{i+j+2}}{(j+1)!}
\sum_{p=0}^i
\frac{(-b)^{i-p}q^p}{(i-p)!(p+1)!}
+O_{q,i,j}(t^{i+j+4}).
$$

The finite sum is

$$
q^i
\frac{(1+a)^{i+1}-a^{i+1}}{(i+1)!}
=
\frac{q^ia^{i+1}(q^{i+1}-1)}{(i+1)!},
$$

because \(1+a=qa\). Hence

$$
\boxed{
E_{ij}(t)=
\frac{q^i(1-q^{i+1})}
{(i+1)!(j+1)!(q-1)^{i+j+2}}\,
t^{i+j+2}
+O_{q,i,j}(t^{i+j+4}).
}
\tag{20}
$$

For the eigenvalue originating at \(q^j\), first-order analytic perturbation contributes \(E_{jj}(t)\). Every term with at least two defect entries starts at \(t^{2j+4}\): a closed path from \(j\) through indices \(i_1,\ldots,i_{m-1}\) and back has minimum degree

$$
2j+2(i_1+\cdots+i_{m-1})+2m,
\qquad m\ge2.
$$

The reduced resolvent of \(D_q\) at \(q^j\) is bounded for fixed \(q,j\), so these are valid coefficients of the analytic perturbation expansion. The diagonal coefficient in (20) proves (16). Finally, conjugation by \(\operatorname{diag}((-1)^n)\) maps \(A_q(t)\) to \(A_q(-t)\). Each simple germ is therefore even in \(t\), consistently with the two-step remainder in (16).

## Balanced regulator and continuation gap

For the actual regulator and scalar source,

$$
q=q_N=\zeta e^{-\beta/N^2},\qquad
\zeta=e^{2\pi i/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
t=Nc,
$$

equation (6) becomes the exact finite-\(N\) relation

$$
\boxed{
\left(\frac{\partial_c\log\lambda_j(Nc)}{2N}\right)^2
=
\prod_{k\ne j}
\mathfrak f_{q_N}
\!\left(\frac{\lambda_k(Nc)}{\lambda_j(Nc)}\right).
}
\tag{21}
$$

The derivative holds \(N\) and \(q_N\) fixed. Equation (16) determines the physical local source germ for every such \(N\), but the elementary perturbation estimates are not uniform on the target scale. For \(j=O(N)\),

$$
|q_N^j-q_N^{j+5}|
=|q_N|^j|1-q_N^5|
\sim\frac{5\beta}{N^2}.
\tag{22}
$$

Thus the vacuum gaps entering the reduced resolvent collapse. No estimate here continues the simple germs across the full distance from \(t=0\) to \(t=Nc\), excludes spectral collisions on that path, or controls their ordering at the endpoint.

There is also an exact nonuniqueness obstruction to using the initial positions alone. The constant family

$$
\widetilde\lambda_j(t)=q^j,\qquad j\ge0,
\tag{23}
$$

solves (6): every level has a \(q\)-neighbor, so every right-hand side vanishes. It has the same initial spectrum as the physical operator and is analytic in \(t^2\). The source coefficient (16), obtained from the operator itself, distinguishes the physical family. The squared spectral equation does not make that branch selection by itself.

## Conditional occupied-edge bridge

The local geometric hypotheses of [finite-beta-local-spectral-occupation.md](finite-beta-local-spectral-occupation.md) give a concrete interpretation of (21). Suppose, in addition to simplicity of the selected occupied eigenvalue, that its neighboring ratios have the common value \(\omega_N\), with \(|\omega_N|\le r_0<1\), to the accuracy and over the logarithmic window specified there. Retain that note's exponential lower bound on the occupied eigenvalue and its tail control.

The symmetry \(\mathfrak f_q(r^{-1})=\mathfrak f_q(r)\) converts the larger occupied eigenvalues into their small inverse ratios. The two sides of the edge then approach two copies of the same geometric sequence. Since \(\mathfrak f_{q_N}\) is analytic and nonzero on every fixed disk \(|r|\le r_1<1\) for sufficiently large \(N\), the same \(\ell^1\) estimates used for occupation give

$$
\boxed{
\left(\frac{\partial_c\log\lambda_{N,N}}{2N}\right)^2
=
\mathcal D(\omega_N;q_N)^2[1+O(N^{-1})],
}
\tag{24}
$$

where

$$
\mathcal D(\omega;q)
=
\prod_{k\ge1}\mathfrak f_q(\omega^k)
=
\frac{(q\omega;\omega)_\infty
(q^{-1}\omega;\omega)_\infty}
{(\omega;\omega)_\infty^2}.
\tag{25}
$$

Here the logarithmic window is chosen with the \(O(N^{-1})\) tail precision of that note. The prefactor in (25) is bounded above and away from zero uniformly for \(|\omega|\le r_0\) and \(q=q_N\) with \(N\) large. Equation (24) therefore determines the field velocity up to a sign; a continuous simple branch on a connected domain satisfying these uniform hypotheses has a fixed sign there. Neither the hypotheses nor the sign reached by continuation from the physical zero-field germ are established by this argument.

The exact results are (6), its turning-point criterion (8), and the operator-selected local coefficient (16). The occupied-edge statement (24) remains conditional. All concern the scalar field before the higher-mode Gaussian average or the final signed physical integration.
