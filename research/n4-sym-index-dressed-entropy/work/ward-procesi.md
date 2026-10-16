# Procesi realization of the Ward ratio

The full ratio in [ward-gaussian.md](ward-gaussian.md) is the derived exterior-power class of a single tautological multiplication complex. Its McKay transform gives a finite derived bimodule whose matching-cycle character is exactly the requested power-sum diagonal. This retains the fixed-point cancellations and also the cancellation between exterior and symmetric insertions. It does not yet bound the resulting character mass.

Two normalization issues prevent the standard polygraph positivity theorem from closing the estimate immediately. A raw two-sided Procesi fiber already fails the identity-operator test. After the correct derived contraction, a total dimension bound divided by $d!$ controls the repeated-$p_1$ diagonal but not every cycle type. More decisively, even the unweighted Frobenius multiplicity of the correctly contracted complex is necessarily superexponential in degree. The viable norm must retain cancellation in the normalized matching-cycle characters.

## Tautological incidence complex

Let $H_d=\operatorname{Hilb}^d(\mathbb A^2)$, let $\pi:\mathcal Z_d\to H_d$ be the universal finite flat family, and let $B=\pi_*\mathcal O_{\mathcal Z_d}$. Give the coordinate functions $x,y$ torus weights $q,u$. The nodal divisor $D=(xy=0)$ has the equivariant resolution

$$
[qu\,\mathcal O_{\mathbb A^2}\xrightarrow{xy}\mathcal O_{\mathbb A^2}].
$$

Restricting it to the universal family and pushing forward gives the perfect complex

$$
\mathcal K_d
=R\pi_*(\mathcal O_{\mathcal Z_d}\otimes^{\mathbb L}\mathcal O_D)
=\bigl[quB\xrightarrow{m_{xy}}B\bigr],
\qquad \deg(quB)=-1,\quad\deg(B)=0.
$$

Thus $[\mathcal K_d]=(1-qu)[B]$. Its derived exterior powers satisfy

$$
\boxed{\quad
\sum_{r\ge0}(-\xi)^r[\mathbb L\Lambda^r\mathcal K_d]
=\frac{\lambda_{-\xi}(B)}{\lambda_{-qu\xi}(B)}.
\quad}
$$

At the monomial ideal indexed by $\lambda$, the fiber of $B$ has character $B_\lambda=\sum_{(i,j)\in\lambda}q^{j-1}u^{i-1}$. Consequently multiplication by this class has the exact spectral eigenvalue

$$
\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
$$

This construction uses the whole ratio. It does not introduce separate bounds for its fixed-point projectors.

In characteristic zero,

$$
\mathbb L\Lambda^r\mathcal K_d
=\bigl(\mathcal K_d^{\otimes r}\otimes\operatorname{sgn}_r\bigr)^{S_r},
$$

where $S_r$ acts by graded permutation. Its degree-$-\ell$ term is

$$
\Lambda^{r-\ell}B\otimes\operatorname{Sym}^{\ell}(quB).
$$

Multiplication by the outer sign $(-\xi)^r$ turns its cohomological sign into $(-1)^{r+\ell}=(-1)^k$, where $k+\ell=r$. The terms are therefore exactly

$$
\xi^{k+\ell}(-1)^k(qu)^\ell\,
\Delta_{e_kh_\ell},
$$

including the differential between them.

The positive-degree complexes are supported where the length-$d$ subscheme meets $D$. This incidence divisor is cut out by

$$
\det(m_{xy})=\operatorname{Norm}_{\mathcal Z_d}(xy)
=\operatorname{Norm}_{\mathcal Z_d}(x)\operatorname{Norm}_{\mathcal Z_d}(y).
$$

It is not the ordinary Hilbert scheme $\operatorname{Hilb}^d(D)$: containment in $D$ requires the entire multiplication map $m_{xy}$ to vanish, whereas meeting $D$ requires only its determinant to vanish. On the whole smooth irreducible $H_d$, the map is generically invertible and injective as a sheaf map, so $\mathcal K_d$ is a resolution of the torsion sheaf $B/(xy)B$. Its derived fibers and derived exterior powers still have higher homology.

The virtual class also has the exact decomposition

$$
(1-qu)B=(1-q)B+q(1-u)B.
$$

Thus the ratio factors into the two smooth-axis restriction classes. For example the first factor has eigenvalue

$$
\frac{\lambda_{-\xi}(B_\lambda)}{\lambda_{-q\xi}(B_\lambda)}
=\prod_{i\ge1}\frac{1-\xi u^{i-1}}{1-\xi q^{\lambda_i}u^{i-1}}.
$$

This factorization is exact but supplies no bound for the composition in the power-sum basis.

## Correct finite bimodule

Put $S=\mathbb C[x_1,y_1,\ldots,x_d,y_d]$ and $A=S\rtimes S_d$. Let $P$ be Haiman's Procesi bundle and choose the standard McKay equivalence, realized by the tilting generator $P^*$. The global endomorphism algebra is $A$. The Procesi setup and its vanishing property are described in [Losev, Section 1](https://arxiv.org/pdf/1303.4617).

For a perfect complex $E$ on $H_d$, the tensor functor $-\otimes^{\mathbb L}E$ is represented by the derived $A$-bimodule

$$
\mathfrak B_E
=R\Gamma\bigl(H_d,P\otimes E\otimes P^*\bigr).
$$

The finite complex relevant to representation-valued $K$-theory is its derived fiber on the output polynomial side:

$$
\boxed{\quad
\mathfrak C_E=\mathbb C\otimes_S^{\mathbb L}\mathfrak B_E.
\quad}
$$

It is a finite bigraded complex of $S_d\times S_d$ representations. Indeed, the Hilbert–Chow morphism is projective, so the global cohomology is finite over $S^{S_d}$ and hence finite over the acting copy of $S$; the derived fiber over the polynomial ring is bounded and finite-dimensional. One takes this derived fiber before the absolute coefficient estimate.

Only one polynomial-side contraction is required. An input representation $V$ corresponds to the free equivariant module $S\otimes V=A\otimes_{\mathbb C S_d}V$. Applying the bimodule functor and then the output fiber yields

$$
\mathfrak C_E\otimes_{\mathbb C S_d}V.
$$

At $E=\mathcal O$, one has $\mathfrak B_E=A$ and $\mathfrak C_E=\mathbb C S_d$, the regular bimodule. This gives the identity operator with the correct normalization.

The McKay multiplication operator $\mathcal E_E$ and the modified Macdonald eigenoperator $\Delta_E$ obey

$$
\mathcal E_E=\omega\,\Delta_E^*\,\omega,
$$

where the adjoint is for the Hall form. This is [Koncki–Zielenkiewicz, Theorem 5.10](https://arxiv.org/html/2407.14293v2#S5.SS2). Both Hall adjunction and the diagonal involution $\omega$ preserve power-sum diagonal entries. The finite bimodule therefore computes the diagonal needed here without an additional star-form normalization.

For $\nu\vdash d$, let $g_\nu$ have cycle type $\nu$ and let $z_\nu$ be its centralizer order. The elementary character formula for bimodule convolution gives

$$
\boxed{\quad
[p_\nu]\Delta_Ep_\nu
=\frac1{z_\nu}\,
\chi_{\mathfrak C_E}(g_\nu,g_\nu^{-1};q,u).
\quad}
$$

The character is the bigraded Euler character. To verify the normalization, identify $p_\nu$ with the class function $z_\nu\mathbf1_{\operatorname{class}(g_\nu)}$. Convolution averages over the input group; the class size $d!/z_\nu$ cancels that input normalization. Dividing the output class value by $z_\nu$ gives the display. Inversion makes no difference to a symmetric-group cycle type.

In particular, define

$$
\mathfrak C_{d,r}
=\mathbb C\otimes_S^{\mathbb L}
R\Gamma\left(P\otimes\mathbb L\Lambda^r\mathcal K_d\otimes P^*\right).
$$

Then the exact whole-ratio diagonal is

$$
\boxed{\quad
[p_\nu]\mathsf R_\xi p_\nu
=\frac1{z_\nu}\sum_{r\ge0}(-\xi)^r
\chi_{\mathfrak C_{d,r}}(g_\nu,g_\nu^{-1};q,u).
\quad}
$$

This is a global derived representation of the desired quantity. A norm estimate for these finite characters remains necessary.

## Polygraph model before the second Procesi factor

Let $R(d,r)$ be the coordinate ring of the polygraph with ordered base points $P_1,\ldots,P_d$ and selected points $Q_j=(a_j,b_j)\in\{P_1,\ldots,P_d\}$. Haiman's tensor theorem identifies $R\Gamma(P\otimes B^{\otimes r})$ with $R(d,r)$ in degree zero. Its zero-fiber version and Schur projectors give the finite positive module

$$
\operatorname{Frob}H^0\left(Z_d,P\otimes\Lambda^kB\otimes\operatorname{Sym}^{\ell}B\right)
=\Delta_{e_kh_\ell}\nabla e_d.
$$

These are [Haiman, Theorems 2.1–2.2 and Corollary 3.19](https://math.berkeley.edu/~mhaiman/ftp/vanishing/van.pdf). They describe one input of the operator. The same paper's Proposition 3.21 separates the dual-Procesi Euler-characteristic identity from a stronger vanishing statement; it does not supply a positive two-sided kernel.

Naturality of multiplication by $xy$ upgrades the tensor identity to the exact complex

$$
\boxed{\quad
R\Gamma\left(P\otimes\mathbb L\Lambda^r\mathcal K_d\right)
\simeq
\operatorname{Hom}_{S_r}\left(\operatorname{sgn}_r,
K^\bullet(a_1b_1,\ldots,a_rb_r;R(d,r))\right).
\quad}
$$

Here the Koszul complex has degree-$-\ell$ term $(qu)^\ell R(d,r)\otimes\Lambda^\ell\mathbb C^r$. The group simultaneously permutes the selected points and the Koszul generators. Its sign multiplicity gives exactly the $(\operatorname{sgn}_{r-\ell}\otimes\mathbf1_\ell)$ multiplicity in $R(d,r)$, with no extra factorial. On the punctual zero fiber, replace $R(d,r)$ by $R(d,r)/\mathfrak mR(d,r)$ and retain the whole Koszul complex.

The sequence $a_jb_j$ is not generally regular because selected points can coincide. Already at $d=1,r=2$ it is $(xy,xy)$. The sign summand has nonzero negative homology, namely $qu\,\mathbb C[x,y]/(xy)$ in degree $-1$. Replacing the derived complex by the ordinary quotient by the equations loses this contribution.

## Dimension diagnostic

Several elementary tests distinguish the useful object from larger absolute majorants.

* The generic fiber of the raw ordered tensor polygraph over the unordered distinct-point configuration has $d!d^\ell$ points. Its zero fiber has dimension at least this rank. Thus taking its absolute tensor mass before the $S_\ell$ symmetric projector gives normalized size at least $d^\ell$, which fails a bound $C^{d+\ell}$ when $\ell=d$.
* A raw fiber of $P\otimes E\otimes P^*$ has dimension $(d!)^2\operatorname{rank}E$. Dividing by $d!$ leaves a factorial already at $E=\mathcal O$. As an ungraded two-sided representation this fiber is a multiple of $\operatorname{Reg}\boxtimes\operatorname{Reg}^*$, not the regular bimodule. It cannot replace $\mathfrak C_E$.
* Keeping the exterior and symmetric projectors passes the pointwise rank test: $\operatorname{rank}(\Lambda^kB\otimes\operatorname{Sym}^\ell B)=\binom dk\binom{d+\ell-1}{\ell}\le2^{2d+\ell}$. This says nothing by itself about the global derived contraction.

The full incidence complex passes an even sharper fiber test. At a length-$d$ subscheme $Z$, let

$$
c_Z=\dim B_Z/(xy)B_Z=\dim\ker(m_{xy}:B_Z\to B_Z)\le d.
$$

As a complex of finite vector spaces, its derived fiber splits into an acyclic summand and $c_Z$ even plus $c_Z$ odd dimensions. Hence

$$
\sum_{r\ge0}\rho^r
\sum_i\dim H^i\left(\mathbb L\Lambda^r\mathcal K_d\otimes^{\mathbb L}\mathbb C_Z\right)
=\left(\frac{1+\rho}{1-\rho}\right)^{c_Z}
\le\left(\frac{1+\rho}{1-\rho}\right)^d.
$$

This is precisely exponential in $d$ for every fixed $\rho<1$. Global cohomology, the second Procesi factor, and the output derived fiber are not controlled by this pointwise estimate. At a monomial ideal, $c_Z=\lambda_1+\ell(\lambda)-1$, the number of multiplication-by-$xy$ chains; the same chains telescope the scalar eigenvalue ratio.

## Necessary character normalization

Suppose a finite bigraded bimodule complex has total Betti dimension at most $C^{d+r}d!$. The preceding character formula gives that bound divided by $z_\nu$, not by $d!$. It therefore proves the desired exponential estimate only for $\nu=(1^d)$ without additional information. This is a genuine logical obstruction: $d!$ copies of the trivial $S_d\times S_d$ representation have normalized total dimension one, but their power-sum diagonal at the single $d$-cycle is $(d-1)!$.

An exact resolution entirely by modules induced from the diagonal subgroup would have the favorable character normalization. However, every such character vanishes on pairs of different cycle types, so its operator would be diagonal in the power-sum basis. The actual ratio is not. For example, with $M=(1-q)(1-u)$,

$$
\Delta_{e_1}p_1^2
=\left(2-\frac M2\right)p_1^2+\frac M2p_2,
$$

and the coefficient of $p_2$ in $\mathsf R_\xi p_1^2$ is $-(1-qu)M\xi/2+O(\xi^2)$. Thus diagonal-induced representations could provide a majorant for matching-cycle characters, but cannot form the entire exact resolution.

One might instead try an unweighted Frobenius multiplicity estimate. Write

$$
H^i(\mathfrak C_{d,r})_{a,b}
=\bigoplus_{\alpha,\beta\vdash d}
m^{i,a,b}_{\alpha\beta}\,
V_\alpha\boxtimes V_\beta^*,
\qquad
\mathcal B_{d,r}=\sum_{i,a,b,\alpha,\beta}m^{i,a,b}_{\alpha\beta}.
$$

Character orthogonality gives $\sum_\alpha|\chi_\alpha(g_\nu)|^2=z_\nu$, so each product $|\chi_\alpha(g_\nu)\chi_\beta(g_\nu)|/z_\nu$ is at most one. Consequently

$$
\left\|[p_\nu]\mathsf R_\xi p_\nu\right\|_{\rho,1,1}
\le\sum_{r\ge0}\rho^r\mathcal B_{d,r}.
$$

This estimate takes absolute values only after the finite derived contractions and is valid uniformly in the cycle type. However, the seemingly useful bound

$$
\mathcal B_{d,r}\le C^d\binom{cd+r-1}{r}
$$

is impossible for fixed $C,c$. So is the bound $\mathcal B_{d,r}\le C^{d+r}$. The obstruction already occurs at $q=0$ and $r=d$.

Indeed, specialization at $q=0$ gives

$$
[\xi^d]\mathsf R_\xi\big|_{q=0}
=(-1)^d\Delta_{e_d}\big|_{q=0}
=(-1)^d\nabla\big|_{q=0}.
$$

Haiman's diagonal-coinvariant theorem identifies $\nabla e_d$ with the bigraded Frobenius character of the diagonal coinvariant ring; see [Haiman, Proposition 3.11](https://math.berkeley.edu/~mhaiman/ftp/vanishing/van.pdf). Taking one grading to zero leaves the ordinary coinvariant ring in the other set of variables. Forgetting its remaining grading gives the regular $S_d$ representation. Therefore

$$
\left.\nabla e_d\right|_{q=0,u=1}
=p_1^d
=\sum_{\lambda\vdash d} f^\lambda s_\lambda,
\qquad f^\lambda=\dim V_\lambda.
$$

The Hall adjunction and $\omega$ in the McKay relation only transpose or permute this Schur matrix column. Taking an Euler character and then specializing cannot increase the sum of absolute cohomological multiplicities. It follows that

$$
\boxed{\quad
\mathcal B_{d,d}\ge I_d:=\sum_{\lambda\vdash d}f^\lambda
\ge\sqrt{d!}.
\quad}
$$

The last inequality follows from $\sum_\lambda(f^\lambda)^2=d!$. Equivalently, $I_d$ counts involutions. In particular, for every fixed $\rho>0$,

$$
\sum_{r\ge0}\rho^r\mathcal B_{d,r}
\ge\rho^d\sqrt{d!}
=\exp\left(\tfrac12d\log d-O_\rho(d)\right).
$$

Thus even the correct derived contraction does not make the total Frobenius multiplicity an adequate norm. This is stronger than a failure to estimate it: the required exponential bound is false for this majorant.

The same example explains why the desired power-sum diagonal estimate can nevertheless survive. At $q=0$, for every $\nu\vdash d$,

$$
[\xi^d][p_\nu]\mathsf R_\xi p_\nu
=(-1)^{\ell(\nu)}
\frac{(u;u)_d}{z_\nu\prod_{m\in\nu}(1-u^m)}.
$$

The denominator cancels inside $(u;u)_d$, and the resulting polynomial has Wiener norm at most $3^{d-1}$; the complete matching argument is in [ward-hall-coefficient.md](ward-hall-coefficient.md). At $u=1$ this diagonal is zero unless $\nu=(1^d)$, when its absolute value is one. The superexponential Schur multiplicity therefore disappears only after the matching-cycle character contraction.

The representation and the polygraph Koszul model identify where the required cancellations can be preserved. The unresolved step is a direct exponential bound for the normalized matching-cycle Euler characters after the second Procesi contraction and the output derived fiber. Ordinary polygraph positivity, raw bundle rank, absolute localization, and total Frobenius multiplicity do not supply that step.
