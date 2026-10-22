# Completed cofactor source and finite-rank compound identity

The complete baseline cofactor source admits a Gaussian completion whose source normalization has polynomial cost at the corner radii. In that normalization, every positive or negative alphabet letter changes the shifted hook matrix by rank one. Consequently a finite probe gives a finite sum of globally defined compound cofactors, retaining the exact baseline without division by its determinant.

The source-norm target is equivalent, up to explicit polynomial changes of its degree constant, to the same target for this completed source. The remaining averaged-compound norm is not proved here. The derivation awaits independent review.

## Gaussian completion

Use the baseline source from [the additive skew-cofactor expansion](corner-thermal-skew-cofactor-bound.md):

$$
\mathcal K_N(F,G)
=\mathbb E_{f^0}\mathscr D_N(T+F,W+G)
=\sum_{d\ge0}\sum_{\alpha,\beta\vdash d}
\mathcal B_{N;\alpha\beta}s_\alpha[F]s_\beta[G].
\tag{1}
$$

Put $h=tuw$ and, mode by mode, define

$$
\begin{aligned}
M_m&=(1-t^m)(1-u^m),&
 k_m&=1-f_m^0=\frac{M_m}{1-h^m},\\
R_m&=k_m^{-1}=\frac{1-h^m}{M_m},&
\Delta_m&=R_m-1,\\
Z_{\rm st}&=\prod_{m\ge1}R_m.
\end{aligned}
\tag{2}
$$

Multiplication of an alphabet by $R$ or $k$ means multiplication of its $m$-th power sum by $R_m$ or $k_m$. Let

$$
\Phi_N^\circ(F,G)
=\operatorname{Exp}[-FG]\mathscr D_N(F,G).
$$

Gaussian completion gives the exact identity

$$
\boxed{
\mathcal K_N(F,G)
=Z_{\rm st}\operatorname{Exp}[RFG]
\mathbb E_\Delta
\Phi_N^\circ(T+RF,W+RG).
}
\tag{3}
$$

For one normalized mode, this is the elementary formula

$$
\mathbb E_f\!\left[e^{(x+F)(y+G)}g(x+F,y+G)\right]
=\frac{e^{FG/(1-f)}}{1-f}
\mathbb E_{f/(1-f)}
 g\!\left(x+\frac F{1-f},y+\frac G{1-f}\right).
\tag{4}
$$

It follows by applying both sides to $g=e^{ax+by}$ and comparing coefficients. Applying (4) in every mode proves (3).

Define the completed source

$$
\boxed{
\widehat{\mathcal K}_N(A,B)
=Z_{\rm st}^{-1}\operatorname{Exp}[-kAB]
 \mathcal K_N(kA,kB)
=\mathbb E_\Delta\Phi_N^\circ(T+A,W+B).
}
\tag{5}
$$

At $A=B=0$, its value is the exact signed baseline $Z_{\rm st}^{-1}\mathcal I_N^U(0)$. Equations (3) and (5) do not replace the Gaussian pairing by a positive measure.

## Rank-one alphabet update

Use the shifted hook matrix and the formal determinant from [the Frobenius dressing calculation](ward-node-frobenius-dressing.md):

$$
\mathsf H_N(F)_{ab}=(-1)^a s_{(a\mid b+N)}[F],
\qquad
\Phi_N^\circ(F,G)
=\det\!\left(I-\mathsf H_N(F)\mathsf H_N(G)\right).
\tag{6}
$$

For an ordinary letter $z$, the complete updates are

$$
\boxed{
\begin{aligned}
\mathsf H_N(F+[z])_{ab}-\mathsf H_N(F)_{ab}
&=z(-1)^a h_a[F+[z]]e_{b+N}[F],\\
\mathsf H_N(F-[z])_{ab}-\mathsf H_N(F)_{ab}
&=-z(-1)^a h_a[F]e_{b+N}[F-[z]].
\end{aligned}
}
\tag{7}
$$

Each right side is an outer product, so each update has rank at most one. The negative letter is plethystic subtraction: $p_m[F-[z]]=p_m[F]-z^m$.

For a proof, write $\mathcal H_F(y)=\sum_jh_j[F]y^j$. The complete unshifted graph has generating function

$$
\frac{\mathcal H_F(y)/\mathcal H_F(x)-1}{y-x}.
\tag{8}
$$

Adding $[z]$ changes (8) by

$$
 z\frac{\mathcal H_F(y)}{1-zy}\frac1{\mathcal H_F(x)},
\tag{9}
$$

and subtracting $[z]$ changes it by

$$
-z\mathcal H_F(y)
 \frac1{(1-zx)\mathcal H_F(x)}.
\tag{10}
$$

Extracting the hook coefficient, shifting the leg by $N$, and including the row sign in (6) gives (7). In particular, the coherent subtraction in (8) has already been included.

Let $A$ contain $m$ signed letters and $B$ contain $n$ signed letters. Applying (7) successively gives exact factorizations

$$
\begin{aligned}
\mathsf H_N(T+A)&=P+UV^{\mathsf T},&P&=\mathsf H_N(T),\\
\mathsf H_N(W+B)&=Q+XY^{\mathsf T},&Q&=\mathsf H_N(W),
\end{aligned}
\tag{11}
$$

where $U,V$ have $m$ columns and $X,Y$ have $n$ columns. Their columns are the explicit vectors in (7), evaluated at the preceding partially shifted alphabet, with the signed letter absorbed into the first vector. No estimate or cancellation has been used to obtain (11).

## Global compound expansion

Set

$$
A_0=I-PQ,
\qquad
C=[\,U,\ PX\,],
\qquad
D^{\mathsf T}=
\begin{bmatrix}
 V^{\mathsf T}(Q+XY^{\mathsf T})\\
 Y^{\mathsf T}
\end{bmatrix}.
\tag{12}
$$

Then the complete perturbed determinant matrix is

$$
I-(P+UV^{\mathsf T})(Q+XY^{\mathsf T})
=A_0-CD^{\mathsf T}.
\tag{13}
$$

Thus its update has rank at most $m+n$, independently of $N$.

For a subset $I\subseteq\{1,\ldots,m+n\}$ with $j=|I|$, define the compound cofactor by a bordered determinant:

$$
\mathfrak C_I(A_0;C,D)
=\det\begin{pmatrix}
 A_0&C_I\\
 -D_I^{\mathsf T}&0_{j\times j}
\end{pmatrix}.
\tag{14}
$$

For $I=\varnothing$, this means $\det A_0$. If $A_0$ is invertible, (14) equals

$$
\det A_0\,
\det(D_I^{\mathsf T}A_0^{-1}C_I).
\tag{15}
$$

Equation (14), however, is defined polynomially even when $A_0$ is singular. It is equivalently the contraction of the two exterior column products with the complementary-minor compound of $A_0$.

The matrix determinant lemma, first for invertible finite matrices and then by polynomial continuation, gives

$$
\det(A_0-CD^{\mathsf T})
=\sum_{I\subseteq\{1,\ldots,m+n\}}
 (-1)^{|I|}\mathfrak C_I(A_0;C,D).
\tag{16}
$$

For the hook matrices, interpret these determinants by finite index truncation and then coefficientwise stabilization. The hook degrees increase with their indices, so each fixed source and physical coefficient involves only finitely many indices. Averaging (16) therefore proves the global formula

$$
\boxed{
\widehat{\mathcal K}_N(A,B)
=\sum_{I\subseteq\{1,\ldots,m+n\}}
 (-1)^{|I|}\mathbb E_\Delta
 \mathfrak C_I(A_0;C,D).
}
\tag{17}
$$

There are at most $2^{m+n}$ complete averaged compounds. The empty subset is the exact baseline. Every nonempty term contains a source update. Formula (17) retains all baseline holes inside its compounds and makes no pointwise inverse or nonvanishing-baseline assumption.

## Polynomial norm transfer

Write $\widehat b_{N,d}$ for the sum of the joint coefficient norms of all degree-$(d,d)$ Schur entries of $\widehat{\mathcal K}_N$, and $b_{N,d}$ for the analogous sum for $\mathcal K_N$ in (1). At independent radii $Q,U,W<1$, put $H=QUW$ and

$$
K=\frac{1+H}{(1-Q)(1-U)},
\qquad
K_0=\frac4{1-H}.
\tag{18}
$$

These bounds hold in every mode:

$$
\|R_m\|_{Q,U,W}\le K,
\qquad
\|k_m\|_{Q,U,W}\le K_0.
\tag{19}
$$

Both $K,K_0\ge1$. At the target radii, $K=O(\theta^{2\kappa})$ and $K_0=O(\theta)$.

The following elementary estimates keep the normalization cost explicit. In degree $d$, plethystic substitution by $R$ is diagonal in normalized power sums. Passing to the Schur basis through the orthogonal character matrix shows that its entry-majorant operator norm is at most $p(d)K^d$. Its maximum column sum is at most $p(d)^{3/2}K^d$. Therefore applying it in both source alphabets multiplies total Schur entry mass by at most

$$
p(d)^3K^{2d}\le(8K^2)^d.
\tag{20}
$$

The degree-$(j,j)$ coefficient matrix of $\operatorname{Exp}[RFG]$ has total entry norm at most

$$
p(j)^2K^j\le(4K)^j.
\tag{21}
$$

For the final Schur multiplication, let $|\alpha|=k$, $|\mu|=d-k$. The induction and restriction dimension identities imply

$$
\sum_\lambda(c_{\alpha\mu}^{\lambda})^2
\le\binom dk.
\tag{22}
$$

Indeed, $f^\lambda\ge c_{\alpha\mu}^{\lambda}f^\alpha f^\mu$ under restriction, while $\sum_\lambda c_{\alpha\mu}^{\lambda}f^\lambda=\binom dkf^\alpha f^\mu$ under induction. Cauchy–Schwarz now bounds the total Littlewood–Richardson mass in the two source factors by

$$
p(d)\binom dk\le2^d\binom dk.
\tag{23}
$$

Suppose, as an additional hypothesis, that for all $d\ge0$,

$$
\widehat b_{N,d}
\le A_{\theta,N}\widehat J_\theta^d
\binom{N^2+d-1}{d}.
\tag{24}
$$

Applying (20)–(23) to (3), and using the monotonicity of the last binomial in its degree, gives

$$
\boxed{
 b_{N,d}
\le\|Z_{\rm st}\|_{Q,U,W}A_{\theta,N}
 \left(16K^2\widehat J_\theta+8K\right)^d
 \binom{N^2+d-1}{d}.
}
\tag{25}
$$

Conversely, (5) gives the same implication from an estimate with $b_{N,d}$ and degree constant $J_\theta$ to an estimate with $\widehat b_{N,d}$, with

$$
A_{\theta,N}\mapsto
\|Z_{\rm st}^{-1}\|_{Q,U,W}A_{\theta,N},
\qquad
J_\theta\mapsto16K_0^2J_\theta+8K_0.
\tag{26}
$$

For the reverse Cauchy factor $\operatorname{Exp}[-kAB]$, the sign change is diagonal in the power-sum basis and does not change the majorant estimate used in (21).

The scalar norms of $Z_{\rm st}$ and its inverse are finite at every strict physical radius tuple and independent of $N$. Thus (25)–(26) preserve a common subquadratic rank prefactor and polynomial dependence of the degree constant on $\theta$. The target baseline estimate is quantitatively equivalent in the two source normalizations.

The polynomial-base condition is sufficient but stronger than necessary for the pressure criterion. Since the normalization factors above contribute only $O(\log\theta)$ to the logarithm of the degree constant, they also preserve a bound

$$
\log\widehat J_\theta
\le\frac{A}{1-QUW}+O(\log\theta)
=\frac{A}{c}\theta+O(\log\theta).
\tag{27}
$$

If an actual averaged-compound estimate supplied an explicit constant $A<c<\pi^2$, the transferred thermal constant would satisfy $C_\theta e^{-\theta}=o(\theta^{-1})$, which is enough for the fixed-radius pressure criterion. No bound of the form (27) is proved here.

## Remaining averaged compound estimate

Equations (7), (17), and (25) are exact global identities and a quantitative normalization result. They do not establish (24). In particular, averaging a compound in (14) is not the same operation as taking a compound of the averaged baseline matrix, and a bound on the scalar empty-subset term does not bound the nonempty averaged compounds.

A sufficient next estimate is precisely (24), with $\limsup_NN^{-2}\log A_{\theta,N}\le0$ and $\widehat J_\theta$ polynomial. It may be proved after extracting the complete degree-$(d,d)$ coefficient from (17); bounding every averaged compound separately would be a stronger sufficient route. The finite count $2^{m+n}$ alone does not control these contractions or the passage from finite probes to all degree-$d$ Schur entries.

No additional identity reducing the averaged compounds in (17) to unmarked scalar traces at shifted rank has been established here. Their baseline Gaussian contraction remains the unresolved analytic step. Through (25) and the thermal Gram transfer, a bound of the stated form would imply the coefficient estimate in the positive-pressure criterion.
