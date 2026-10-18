# Ward trace with a complete insertion block

The thermal commutator identity can be inverted for an entire raising operator, before splitting it into individual cell insertions. This gives one scalar denominator for every number of marks, with a coefficient bound independent of the Macdonald parameters and of the background partition. In the shuffle representation, this is a single symmetric dressing of the complete raising kernel. The paired raising and lowering matrix elements remain unbounded; this note does not prove convergence of the full physical activity expansion. The derivations below await independent review.

## Convention

Retain the operator and modified Macdonald convention of [ward-physical-firstmark.md](ward-physical-firstmark.md). Write

$$
a=qu,\qquad
R_\lambda=\prod_{\square\in\lambda}r(\chi_\square),
\qquad
r(v)=\frac{1-\xi v}{1-a\xi v},
\qquad
\chi_{(i,j)}=q^{j-1}u^{i-1}.
$$

Let $\mathsf R$ be diagonal with eigenvalues $R_\lambda$, put $W=h^D\mathsf R$, and define

$$
\Phi(B)=\operatorname{Tr}(WB).
$$

Every identity is initially formal in $h,\xi$ over $\mathbb Q(q,u)$. In each homogeneous degree the trace is finite. The diagonal operator $\mathsf R$ is invertible as a formal series in $\xi$.

## Whole-block thermal identity

Let $X$ raise homogeneous degree by $b\geq1$ and let $Y$ lower degree by $b$. Define

$$
\boxed{
\mathcal A_X
=\frac{\operatorname{Ad}_W}{1-\operatorname{Ad}_W}X
=\sum_{j\geq1}h^{bj}\mathsf R^jX\mathsf R^{-j}.
}
\tag{1}
$$

The inverse in (1) is an $h$-adic inverse, not an inverse on all bounded operators. Then

$$
\boxed{\Phi(XY)=\Phi([Y,\mathcal A_X]).}
\tag{2}
$$

For a direct proof, let $\mu$ have degree $d$ and $\lambda$ degree $d+b$. Set $w_\lambda=h^{|\lambda|}R_\lambda$. The matrix element of $\mathcal A_X$ is

$$
(\mathcal A_X)_{\lambda\mu}
=\frac{w_\lambda/w_\mu}{1-w_\lambda/w_\mu}X_{\lambda\mu}.
$$

The contribution of this pair to the right side of (2) is therefore

$$
(w_\mu-w_\lambda)
Y_{\mu\lambda}(\mathcal A_X)_{\lambda\mu}
=w_\lambda X_{\lambda\mu}Y_{\mu\lambda},
$$

which is its contribution to the left side. This proof never separates the two transition coefficients.

For multiplication by a symmetric function of degree $b$, only $\mu\subseteq\lambda$ occur. Thus, with $S=\lambda\setminus\mu$,

$$
\boxed{
(\mathcal A_X)_{\lambda\mu}
=g_b(S)X_{\lambda\mu},\qquad
g_b(S)=\frac{h^b\prod_{\square\in S}r(\chi_\square)}
{1-h^b\prod_{\square\in S}r(\chi_\square)}.
}
\tag{3}
$$

In particular, $X=p_1^b$ uses one denominator in (3). It does not use a product of $b$ one-cell denominators.

## Uniform scalar multiplier

Use the joint absolute coefficient norm at radii $\rho$ for $\xi$, $H$ for $h$, and $Q,U\leq1$ for $q,u$. Cell weights have nonnegative exponents and norm at most one. Hence

$$
\|r(\chi)\|\leq K_\rho:=\frac{1+\rho}{1-\rho},\qquad 0<\rho<1.
$$

Whenever $H K_\rho<1$, the complete multiplier satisfies

$$
\boxed{
\|g_b(S)\|
\leq\frac{(HK_\rho)^b}{1-(HK_\rho)^b},
\qquad
\|h^{-b}g_b(S)\|
\leq\frac{K_\rho^b}{1-(HK_\rho)^b}.
}
\tag{4}
$$

These bounds are uniform in the skew shape and its location. The sufficient radius condition is

$$
\rho<\frac{1-H}{1+H},
$$

which has no dependence on $Q,U$.

Distinctness of the skew cells gives a stronger version with one global prefactor. For $Q,U<1$, put

$$
L_{\rm grid}(\rho,Q,U)
=\prod_{i,j\geq0}
\frac{1+\rho Q^jU^i}{1-\rho QU Q^jU^i}<\infty.
$$

Every skew set $S$ is a subset of this quadrant, so

$$
\left\|\prod_{\chi\in S}r(\chi)\right\|
\leq\min\{K_\rho^b,L_{\rm grid}\}.
$$

In the geometric expansion of $g_b$, bound one copy of this product by $L_{\rm grid}$ and the remaining copies by $K_\rho^b$. It follows that

$$
\boxed{
\|g_b(S)\|
\leq\frac{L_{\rm grid}H^b}{1-(HK_\rho)^b}
\leq\frac{L_{\rm grid}H^b}{1-HK_\rho}.
}
\tag{4a}
$$

Thus the scalar dressing itself retains the exact thermal base $H^b$, with only one prefactor depending on the tangential radii. Neither (4) nor (4a) asserts a norm for an unpaired Pieri coefficient.

## Shuffle representation

[Neguț, Section 3.5, equation (3.13)](https://arxiv.org/pdf/1407.5303) describes the action of a shuffle element on the modified Macdonald basis by evaluation at the contents of the added skew diagram, followed by a common background factor. Conjugating by a diagonal content product therefore multiplies the shuffle kernel by that same product over the shuffle variables.

Consequently, if $\mathcal X(z_1,\ldots,z_b)$ is the shuffle kernel representing $X$, then (1) is represented by

$$
\boxed{
\mathcal X(z_1,\ldots,z_b)
\frac{h^b\displaystyle\prod_{i=1}^b r(z_i)}
{1-h^b\displaystyle\prod_{i=1}^b r(z_i)}.
}
\tag{5}
$$

This statement is independent of the scalar normalization used to identify $X$ with its shuffle kernel. Formally expand the last factor in $h,\xi$: at every order its dressing is symmetric and polynomial in the shuffle variables, so the equality is a coefficientwise assertion in the completed shuffle representation. Formula (5) preserves the symmetrization of the entire block. Replacing it by products of one-cell bounds would discard that structure.

## Exact paired target

For $X=p_1^b$ and $Y=\partial_{p_1}^b$, put

$$
\beta_{\lambda\mu}^{(b)}
=(p_1^b)_{\lambda\mu}(\partial_{p_1}^b)_{\mu\lambda}.
$$

The diagonal entry of the commutator in (2) is exactly

$$
\Gamma_b(\lambda)
=\sum_{\nu\supset\lambda\atop|\nu\setminus\lambda|=b}
g_b(\nu\setminus\lambda)\beta_{\nu\lambda}^{(b)}
-\sum_{\mu\subset\lambda\atop|\lambda\setminus\mu|=b}
g_b(\lambda\setminus\mu)\beta_{\lambda\mu}^{(b)}.
\tag{6}
$$

Thus

$$
\operatorname{Tr}(h^D p_1^b\partial_{p_1}^b\mathsf R)
=\sum_\lambda h^{|\lambda|}R_\lambda\Gamma_b(\lambda).
\tag{7}
$$

Both sums in (6) are finite for fixed $\lambda,b$. Their individual rational terms can have Macdonald normalization poles. The complete trace in (7), or a representation that preserves its cancellation, is the object to estimate. For $b>1$, $[\partial_{p_1}^b,\mathcal A_{p_1^b}]$ has not been shown to be diagonal as an operator. Only its diagonal enters (7).

## Two-mark comparison

The failure of a naive Wick reduction can be seen without computing any basis change. Write $p=p_1$, $\partial=\partial_{p_1}$ and

$$
A=\mathcal A_p,\qquad
C=[\partial,A],\qquad
U=[C,A],\qquad
B=[p,A].
$$

The one-mark commutator $C$ is diagonal by the current formula in [ward-physical-firstmark.md](ward-physical-firstmark.md). Applying (2) repeatedly gives

$$
\boxed{
\Phi(p^2\partial^2)
=2\Phi(C^2)+2\Phi(U\partial)
+\Phi([\partial,U])+\Phi(B\partial^2).
}
\tag{8}
$$

Indeed, expand $[p\partial^2,A]$ and use $\Phi(pZ)=\Phi([Z,A])$. Jacobi gives

$$
[\partial,B]=[p,C],\qquad
[[\partial,C],A]=[\partial,U].
$$

The last term of (8) is a genuine two-cell current. Keeping only $2\Phi(C^2)$ does not give the second factorial moment.

There is also a useful exact conjugation. With

$$
t_*=-\frac{\xi(h-a)}{1-h},\qquad
\mathsf Q=\Delta_\xi\Delta_{t_*}^{-1},
$$

one has

$$
A=\frac{h}{1-h}\mathsf Qp\mathsf Q^{-1}.
\tag{9}
$$

Its cell multiplier is $h(1-\xi\chi)/[(1-h)+(h-a)\xi\chi]$. Although powers of $A$ are easy to conjugate using (9), they are different from $\mathcal A_{p^b}$ in (1).

## All-mode activity criterion

The same block formula applies to every finitely supported multi-index $\gamma=(\gamma_1,\gamma_2,\ldots)$. Put

$$
b=\sum_{m\geq1}m\gamma_m,\qquad
p^\gamma=\prod_{m\geq1}p_m^{\gamma_m},\qquad
\partial^\gamma=\prod_{m\geq1}\partial_{p_m}^{\gamma_m},\qquad
\gamma!=\prod_{m\geq1}\gamma_m!.
$$

For $A_m=h^m+\delta_m$, the exact occupation expansion is

$$
\operatorname{Tr}(\Psi_A\mathsf R)
=\sum_\gamma\frac{\delta^\gamma}{\gamma!}
h^{-b}\Phi(p^\gamma\partial^\gamma).
\tag{10}
$$

Each trace in (10) is divisible by $h^b$. Formula (2) replaces it by the single paired commutator $\Phi([\partial^\gamma,\mathcal A_{p^\gamma}])$, with the same bound (4) for its scalar dressing.

Here is a precise sufficient estimate that remains open. Suppose, for some $C=C(\rho,H)\geq1$ independent of $Q,U<1$, there were one common prefactor $K_0=K_0(\rho,Q,U,H)$ such that

$$
\boxed{
\left\|h^{-b}\Phi([\partial^\gamma,\mathcal A_{p^\gamma}])\right\|
\leq K_0 C^b\gamma!
\quad\text{for every nonzero }\gamma.
}
\tag{11}
$$

Then (10) would converge whenever

$$
\sup_m C^m\|\delta_m\|<1,
\qquad
\sum_{m\geq1}C^m\|\delta_m\|<\infty.
$$

For the physical activity,

$$
\delta_m=(1-h^m)\frac{s^m-z^m}{1-z^m},\qquad
\|\delta_m\|\leq
\frac{(1+H^m)(S^m+Z^m)}{1-Z^m}.
$$

For example, $S,Z\leq1/(8C)$ would satisfy these two conditions uniformly in the tangential radii. This illustrates why (11) would give the desired fixed positive transverse neighborhood. A prefactor raised to the number of marks, or a bound of order $\exp(O(b^2))$, would not establish it. Neither the scalar multiplier estimate (4) nor the shuffle identity (5) proves (11).

## Double-shuffle normal ordering

There is an exact algebraic reduction of the paired block to smaller paired blocks and Cartan insertions. [Neguț, Section 4.1](https://arxiv.org/pdf/1209.3349) defines the Drinfeld double by the cross relation

$$
\sum a_1^-b_2^+\,(a_2,b_1)
=\sum b_1^+a_2^-\,(b_2,a_1),
\tag{12}
$$

where $\Delta(a)=\sum a_1\otimes a_2$. His Proposition 4.3 gives the shuffle coproduct, and equations (4.6)–(4.7) give its pairing as a normal-ordered contour integral. These formulas retain the full shuffle element instead of choosing a basis of separate Pieri paths.

The filtration consequence can be proved directly from the current relations. In the convention of [Tsymbaliuk, Section 2.1.1, relations (t4)–(t6)](https://www.math.purdue.edu/~otsymbal/Papers/JapanLectureNotes.pdf),

$$
\beta_1[e(z),f(w)]
=\delta(\gamma w/z)\psi^+(\gamma^{1/2}w)
-\delta(\gamma z/w)\psi^-(\gamma^{1/2}z),
\tag{13}
$$

and moving a Cartan current $\psi^\pm$ through $e$ or $f$ multiplies by a scalar rational function. The central parameter $\gamma$ here is unrelated to the occupation multi-index above. These relations are used at generic parameters, with their prescribed formal expansions; a boundary coefficient estimate requires cancellation before specialization.

Consider a word of $b$ lowering currents followed by $b$ raising currents. Process the rightmost remaining lowering current and move it to the right. At each raising current, either interchange the two, or use one of the two Cartan terms in (13). In a contraction branch, move the resulting Cartan current to the far left using its scalar exchange relation. Continue with the next lowering current. This deterministic algorithm preserves the relative order of the surviving raising currents and of the surviving lowering currents.

Each branch is specified by a partial matching between the original lowering and raising positions and a choice of $+$ or $-$ at every matched pair. A matching of size $r$ leaves $b-r$ raising and $b-r$ lowering currents, multiplied by Cartan currents and scalar exchange factors. The branch with no contraction is exactly the opposite ordered product. It cancels in the commutator. Therefore

$$
\boxed{
[\text{lowering block of size }b,\text{raising block of size }b]
\in\sum_{r=1}^b
\mathcal H\,\mathcal U^+_{b-r}\mathcal U^-_{b-r},
}
\tag{14}
$$

with completed scalar coefficients. Here $\mathcal H$ is the Cartan algebra and $\mathcal U^\pm_j$ records the number of surviving currents, not their horizontal Fourier degree. At $r=b$ the term is Cartan; for $r<b$ it retains a genuine paired operator. Thus (14) does not identify the full degree-zero algebra with the Cartan algebra.

The same conclusion applies coefficientwise after inserting the symmetric dressing (5). It is a reduction of the number of remaining current pairs. It does not by itself provide a norm on the completed coefficients.

## Number of contraction branches

The above algorithm has at most

$$
N_b=\sum_{r=1}^b2^r\binom br^2r!
\tag{15}
$$

branches. This counts only choices of contractions, not the coefficient expansion of their rational kernels. Setting $\ell=b-r$ gives the useful estimate

$$
\begin{aligned}
N_b
&\leq 2^b b!\sum_{\ell=0}^b
\frac{b!}{(b-\ell)!\,2^\ell(\ell!)^2}\\
&\leq 2^b b!\sum_{\ell\geq0}
\frac{(b/2)^\ell}{(\ell!)^2}
\leq 2^b b!\exp(\sqrt{2b}).
\end{aligned}
\tag{16}
$$

The final inequality follows by comparing with the even terms of $\exp(2\sqrt{x})$ at $x=b/2$, using $\binom{2\ell}{\ell}\leq4^\ell$. Thus the combinatorial branching fits a bound of the form $b!C^b$. For the repeated first-mode insertion this factorial is canceled by the occupation factorial in (10). For general modes, $b!$ can be much larger than $\gamma!$; (16) alone does not establish the all-mode estimate (11).

## Kernel estimate still required

The remaining issue is not the scalar denominator (3) or the number of matching branches. A branch contains Cartan factors, exchange factors, the symmetrized raising kernel, and the normal-order pairing measure. Separately bounding $O(b^2)$ exchange factors gives $\exp(O(b^2))$ even when every individual factor has a uniform bound. That estimate is too large for a positive first-mode activity radius.

A useful next result would control the combined matching kernel by $C^b$, up to one common background prefactor, before summing matchings or expanding the Cartan product. Two separated contour radii can keep opposite-current ratios away from poles; they do not settle collisions among variables within a same-sign shuffle block. An exact Cauchy or shuffle determinant, or a bound for the combined interaction that is linear in $b$, is still needed. The partial-matching reduction also produces Cartan-decorated lower blocks, so an induction must control that enlarged class rather than only the undecorated traces in (11). No such closed estimate is claimed here.

The complete skew block does retain a useful distinction between unmarked and active cells. Directly from (3),

$$
g_b(S)=\frac{h^b}{1-h^b}
+\sum_{j\geq1}h^{bj}
\sum_{\varnothing\ne T\subseteq S}
\prod_{\chi\in T}\bigl(r(\chi)^j-1\bigr),
\tag{17}
$$

and

$$
r(\chi)^j-1
=-\frac{(1-a)\xi\chi}{1-a\xi\chi}
\sum_{\ell=0}^{j-1}r(\chi)^\ell.
\tag{18}
$$

Every active cell in (17) thus supplies a factor $\xi\chi$, and the cells of $T$ are distinct within the original monotone skew block. Distinct content sums can in principle be bounded by elementary-symmetric sums over the whole quadrant, whose generating product has only one radius-dependent prefactor. However, $|T|$ may equal one for arbitrarily large $b$: a factor $\xi\chi$ is not supplied by every contraction. To use (17), the unmarked thermal part and its contractions must first be summed exactly. Preservation of distinct-cell suppression through the combined normal-order pairing remains unproved.
