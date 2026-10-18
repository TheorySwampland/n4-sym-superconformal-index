# Hook invariant complex for the Ward trace

The full hook character contraction can be taken as an exact invariant functor on the derived Procesi bimodule of [ward-procesi.md](ward-procesi.md). This preserves the desired character cancellation before applying a norm and avoids the known overestimate from counting every bimodule multiplicity. It supplies an exact geometric target, not a coefficient bound. Even after the hook projection, the elementary Koszul term ranks have a factorial loss at grand degree zero; hypercohomology must be taken first.

## Exact invariant contraction

Let $G=S_d$, let $V_d=\mathbb C^d$ be its permutation representation, and let $V_d^0$ be the standard representation. For $0\le b\le d-1$, put

$$
W_{d,b}=\Lambda^bV_d^0\cong S^{(d-b,1^b)},
\qquad \dim W_{d,b}=\binom{d-1}{b}.
$$

Retain exactly the objects of [ward-procesi.md](ward-procesi.md): $H_d=\operatorname{Hilb}^d(\mathbb A^2)$, tautological bundle $B$, Procesi bundle $P$, polynomial ring $S=\mathbb C[x_1,y_1,\ldots,x_d,y_d]$, and

$$
\mathcal K_d=[quB\xrightarrow{m_{xy}}B],
\qquad E_{d,r}=\mathbb L\Lambda^r\mathcal K_d,
$$

$$
\mathfrak C_{d,r}
=\mathbb C\otimes_S^{\mathbb L}
R\Gamma(H_d,P\otimes E_{d,r}\otimes P^*).
\tag{1}
$$

This is a finite bigraded complex of $G\times G$ representations. Use the conjugation action $g\cdot c=gcg^{-1}$ on the bimodule, equivalently ordinary diagonal restriction when the right factor is written as a dual representation. In the character formula, evaluating the second factor at $g^{-1}$ instead of $g$ makes no difference because their symmetric-group cycle types agree. Define the finite complex

$$
\mathfrak T_{d,b,r}
=\bigl(\mathfrak C_{d,r}\otimes W_{d,b}\bigr)^G.
\tag{2}
$$

Write $\chi_{q,u}$ for the torus Euler character of a finite complex. Then the full Ward hook trace is

$$
\boxed{\quad
X_{d,b}(\xi;q,u)
=\sum_{r\ge0}(-\xi)^r\chi_{q,u}(\mathfrak T_{d,b,r}).
\quad}
\tag{3}
$$

Indeed, the matching-cycle formula in the Procesi note gives

$$
[p_\nu]\mathsf R_\xi p_\nu
=\frac1{z_\nu}\sum_{r\ge0}(-\xi)^r
\chi_{\mathfrak C_{d,r}}(g_\nu,g_\nu^{-1};q,u).
$$

Multiplying by the hook character and summing over conjugacy classes is exactly the finite-group average

$$
\frac1{d!}\sum_{g\in G}
\chi_{W_{d,b}}(g)
\chi_{\mathfrak C_{d,r}}(g,g^{-1};q,u)
=\chi_{q,u}\bigl((\mathfrak C_{d,r}\otimes W_{d,b})^G\bigr).
$$

The characters are real and self-dual. In characteristic zero, invariants are exact, so this equality holds for complexes and commutes with their cohomology. There is no further factor $z_\nu^{-1}$ or $d!^{-1}$ in (3).

For $\Lambda_zV=\sum_k z^k\Lambda^kV$, one has $\Lambda_zV_d=(1+z)\Lambda_zV_d^0$. Therefore the complete source with $c_m=h^m(1-(-z)^m)$ has the exact expression

$$
\boxed{\quad
\operatorname{Tr}_{\Lambda}(\Psi_c\mathsf R_\xi)
=1+\sum_{d\ge1}h^d\sum_{r\ge0}(-\xi)^r
\chi_{q,u}\bigl((\mathfrak C_{d,r}\otimes\Lambda_zV_d)^G\bigr).
\quad}
\tag{4}
$$

Its right side is $1+(1+z)\sum_{d\ge1,b\ge0}h^dz^bX_{d,b}$. The determinant identity $\det(1+zg\mid V_d)=\prod_{m\ge1}(1-(-z)^m)^{N_m(g)}$ also proves the source normalization directly. Equations (3)–(4) retain every grand coefficient; they are formal identities, without a convergence assertion in $h$.

## Global complex and rank obstruction

Let

$$
Q_d=K_S^\bullet(x_1,y_1,\ldots,x_d,y_d;P),
\qquad
F_{d,b}=(Q_d\otimes P^*\otimes W_{d,b})^G.
$$

The output derived fiber and exact invariants give

$$
\boxed{\qquad
\mathfrak T_{d,b,r}
\simeq R\Gamma(H_d,F_{d,b}\otimes E_{d,r}).
\qquad}
\tag{5}
$$

The cohomology of $F_{d,b}$ has proper support on the punctual Hilbert–Chow fiber, as for the unprojected complex in [ward-procesi-growth.md](ward-procesi-growth.md). Thus (5) is a compactly supported hypercohomology problem. The exterior-power incidence complex and the output Koszul differential both remain present.

There is an exact factorial obstruction to estimating its individual vector-bundle terms. At every point of $H_d$, the ungraded fiber of $P$ is the regular $G$-representation. Hence, for any finite $G$-representation $W$,

$$
\dim(P\otimes P^*\otimes W)^G=d!\,\dim W.
\tag{6}
$$

This follows from $\chi_P(g)\chi_{P^*}(g)=(d!)^2\mathbf1_{g=e}$. The degree-$-k$ Koszul term carries $\Lambda^k(V_d\oplus V_d)$, after forgetting its torus weights. Consequently, already for $r=0$,

$$
\boxed{\quad
\sum_{k=0}^{2d}\operatorname{rank}
\bigl(Q_d^{-k}\otimes P^*\otimes W_{d,b}\bigr)^G
=d!\,4^d\binom{d-1}{b}.
\quad}
\tag{7}
$$

This is the total fiber rank of the invariant Koszul terms, not the dimension of their hypercohomology. By contrast, $\mathfrak C_{d,0}=\mathbb CG$ is the regular bimodule, so its conjugation representation gives

$$
\dim\mathfrak T_{d,b,0}
=\sum_{\nu\vdash d}\chi^{(d-b,1^b)}(\nu)
\le p(d)\binom{d-1}{b}.
\tag{8}
$$

Thus the hook projection does not repair an absolute term-rank bound: such a bound is factorially too large even at $\xi^0$. The known superexponential lower bound on the total bimodule multiplicity does not, however, imply the same lower bound for (2); the hook invariant functor is a smaller contraction. A usable estimate must address its hypercohomology, or its Euler character directly, before taking absolute values. Ordinary tautological vanishing does not remove the second Procesi factor and output Koszul complex in (5).

## Why an ordinary tautological genus is different

The hook character operator is not multiplication by an exterior tautological class under McKay. In degree two, in the ordered Schur basis $s_2,s_{11}$,

$$
\mathsf K_{(1,1)}=
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\Delta_{e_1}=
\begin{pmatrix}1&1\\-qu&1+q+u\end{pmatrix}.
\tag{9}
$$

These matrices do not commute. All tensor-by-class operators on the same Hilbert scheme commute; the adjunction and diagonal involution in the McKay relation preserve this commutation test. Therefore replacing the hook functor by multiplication with $\Lambda^b(B-1)$, or applying an ordinary tautological genus formula on that basis, is invalid.

For a direct trace check, the two modified Macdonald spectral weights of $\mathsf K_{(1,1)}$ are $\pm(1-qu)/(q-u)$. Their cancellation gives

$$
X_{2,1}(\xi;q,u)
=-\frac{\xi(1-\xi)(1-qu)^2}
{(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2)}.
\tag{10}
$$

The regular trace (10) must not be estimated through the individual resonance poles. The invariant complex (2) retains precisely this contraction, but no uniform full-$\xi$, degree-dependent coefficient bound for it is proved here.
