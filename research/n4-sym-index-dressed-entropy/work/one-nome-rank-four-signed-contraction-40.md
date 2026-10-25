# Rank-four signed contraction and the spectral-moment obstruction

Date: 2026-10-25. The full rank-four physical period is the cube trace of an explicit operator built from both convolution and multiplication by the Fourier coefficients of the pair weight. It admits a finite-matrix approximation with a rigorous signed truncation bound. The rank-three scalar spectral moments do not close under particle addition: two strictly positive, even, analytic pair weights with identical convolution spectra have different rank-four periods. The first missing datum is an explicit additive-triple contraction.

The entry was reread in full. This is a new exact Fourier derivation and algebraic certificate, awaiting separate review. The formulas apply to the actual physical pair weight and retain its complex phases. The isospectral counterexample is an obstruction to a general moment-only closure; it is not a counterexample to the entropy proposition or to a possible special identity of the elliptic gamma weight.

## Full physical Fourier flow

Let $W$ be the even period-one physical pair weight, and write

$$
W(z)=\sum_{k\in\mathbb Z}b_ke^{2\pi ikz},\qquad b_{-k}=b_k.
\tag{1}
$$

For the physical parameters, the original horizontal contour has a pole-free neighborhood, so the coefficients decay exponentially. In particular $b\in\ell^1(\mathbb Z)$ and all sums below converge absolutely. Define the unprefactored anchored integral

$$
J_N=\int_{\mathbb T^{N-1}}\prod_{1\le i<j\le N}W(z_i-z_j)\,d^{N-1}z,
\qquad z_N=0.
\tag{2}
$$

The complete SU index is $\mathcal I_N=\mathcal C^{N-1}J_N/N!$ in the established normalization. No Bethe root or family contribution is omitted in (2).

Assign an integer $k_{ij}$ to each edge $i<j$. Integrating the Fourier exponential imposes the divergence condition

$$
\sum_{j>i}k_{ij}-\sum_{j<i}k_{ji}=0
$$

at every vertex. One condition is redundant. Thus the full period is a signed integer-flow sum with $(N-1)(N-2)/2$ free flow variables. At $N=3$ this gives $J_3=\sum_kb_k^3$.

At $N=4$, choose the three internal edge flows $x=k_{12}$, $y=k_{13}$, $z=k_{23}$. The anchor-edge flows are $-x-y,x-z,y+z$. Replacing $(x,y,z)$ by $(a,-b,c)$ and using evenness proves

$$
\boxed{J_4=\sum_{a,b,c\in\mathbb Z}
b_ab_bb_c\,b_{a-b}b_{a-c}b_{b-c}.}
\tag{3}
$$

This is an exact expression for the fully integrated physical rank-four period, including all spectator integration. It contains six complex factors; no absolute value has been inserted.

## Signed operator trace

On $\ell^2(\mathbb Z)$, let $C_b$ be convolution by $b$ and let $M_b$ multiply by $b$:

$$
(C_bv)_a=\sum_b b_{a-b}v_b,\qquad
(M_bv)_a=b_av_a.
$$

Set $A_b=C_bM_b$. Its matrix is $(A_b)_{ab}=b_{a-b}b_b$. Since $M_b$ is trace class and $C_b$ is bounded, $A_b$ is trace class. Expanding its cube gives

$$
\boxed{J_4=\operatorname{Tr}(A_b^3),\qquad A_b=C_bM_b.}
\tag{4}
$$

The Fourier transform identifies $C_b$ with multiplication by $W$, so $\|C_b\|_{\mathrm{op}}=\|W\|_\infty$. The multiplication operator has Schatten norm $\|M_b\|_{S_p}=\|b\|_{\ell^p}$. These give two rigorous bounds:

$$
\boxed{|J_4|\le\|W\|_\infty^3\sum_k|b_k|^3,}
\tag{5}
$$

$$
\boxed{|J_4|\le\|W\|_\infty\|b\|_\infty\|b\|_2^4.}
\tag{6}
$$

For (6), the Hilbert--Schmidt norm is exact:

$$
\|A_b\|_{S_2}^2
=\sum_{a,b}|b_{a-b}|^2|b_b|^2=\|b\|_2^4,
$$

and $|\operatorname{Tr}(A_b^3)|\le\|A_b\|_{\mathrm{op}}\|A_b\|_{S_2}^2$. The operator need not be normal or positive; no such hypothesis enters (4)--(6).

The structural change from rank three is explicit. Rank three uses only the eigenvalues $b_k$ of a single convolution operator. Rank four uses the ordered pair $(C_b,M_b)$, whose interaction remembers where those eigenvalues occur in the additive lattice.

## First additive correction

Partition the four integer positions $0,a,b,c$ in (3) by their coincidences. The result is

$$
\boxed{
\begin{aligned}
J_4={}&b_0^6
+4b_0^3\sum_{m\ne0}b_m^3
+3b_0^2\sum_{m\ne0}b_m^4\\
&+6b_0\sum_{\substack{r,s\ne0\\r\ne s}}
b_r^2b_s^2b_{r-s}
+R_{\mathrm{distinct}},
\end{aligned}}
\tag{7}
$$

where $R_{\mathrm{distinct}}$ is the sum in (3) restricted to nonzero, pairwise distinct $a,b,c$. The first three terms are spectral-moment data. The fourth term is an additive-triple contraction, and the last term records four distinct positions. The coefficient six in the fourth term combines the three possibilities for a duplicated anchor position and the three possibilities for a duplicated nonzero position, related by an additive change of variables.

Consequently the first non-moment datum appears at degree five in the nonzero Fourier modes. It is not a subtle large-rank effect: it is already present in the complete rank-four physical contraction.

## Exact isospectral obstruction

Consider the even entire pair weights

$$
W_A(z)=c+2t\bigl(\cos2\pi z+\cos4\pi z\bigr),
$$

$$
W_B(z)=c+2t\bigl(\cos2\pi z+\cos6\pi z\bigr),
\qquad c>4t>0.
\tag{8}
$$

Both are strictly positive on the real contour. Their convolution spectra are identical: one eigenvalue $c$, four eigenvalues $t$, and all other eigenvalues zero. Thus every signed spectral moment and every Schatten norm of the convolution operator agrees. In particular, both have $J_3=c^3+4t^3$.

Nevertheless (7) gives

$$
J_4[W_A]=c^6+16c^3t^3+12c^2t^4+36ct^5,
$$

$$
J_4[W_B]=c^6+16c^3t^3+12c^2t^4,
\qquad
\boxed{J_4[W_A]-J_4[W_B]=36ct^5\ne0.}
\tag{9}
$$

The difference is exactly the additive-triple term. The support $\{\pm1,\pm2\}$ has six ordered nonzero pairs $(r,s)$ with $r-s$ still in the support; $\{\pm1,\pm3\}$ has none. Neither support admits four distinct positions with all pair differences in the support, so $R_{\mathrm{distinct}}=0$ in both examples.

Equation (9) rules out any universal reconstruction of the next full period from the complete list of convolution spectral moments alone. It remains compatible with a more structured recursion retaining labeled Fourier charges, or with additional identities specific to the physical gamma kernel. It identifies the datum such a recursion must preserve.

## Certified finite-matrix approximation

Let $c_k=b_k\mathbf1_{|k|\le K}$ and $W_c(z)=\sum c_ke^{2\pi ikz}$. The truncated period is exactly the finite matrix trace

$$
J_4[c]=\operatorname{Tr}\left[(c_{a-b}c_b)_{-K\le a,b\le K}^{\,3}\right].
\tag{10}
$$

Every mode retained in (10) keeps its complex phase. Put

$$
R_b=\|W\|_\infty\|b\|_3,qquad
R_c=\|W_c\|_\infty\|c\|_3,
$$

$$
\Delta_K=\|b-c\|_1\|b\|_3+
\|W_c\|_\infty\|b-c\|_3.
\tag{11}
$$

The exact operator difference is

$$
A_b-A_c=C_{b-c}M_b+C_cM_{b-c},
$$

so $\|A_b-A_c\|_{S_3}\le\Delta_K$. Telescoping the cube inside the trace and applying Schatten Hölder proves

$$
\boxed{|J_4[b]-J_4[c]|
\le\Delta_K\left(R_b^2+R_bR_c+R_c^2\right).}
\tag{12}
$$

This turns rigorous Fourier coefficient balls and a tail estimate into a rigorous full rank-four period. It does not require resolving individual Bethe families or bounding a sum of separate residue magnitudes.

For example, if $|W(z)|\le B_\rho$ on $|\operatorname{Im}z|\le\rho$, put $r=e^{-2\pi\rho}$. The standard shifted Fourier contour gives $|b_k|\le B_\rho r^{|k|}$ and hence explicit tails

$$
\|b-c\|_1\le\frac{2B_\rho r^{K+1}}{1-r},
\qquad
\|b-c\|_3\le
B_\rho r^{K+1}\left(\frac2{1-r^3}\right)^{1/3}.
\tag{13}
$$

Combining (10)--(13) gives a convergent signed evaluation of the complete physical period once the physical pair coefficient enclosure is supplied. The present note derives that certification route; it does not supply a numerical enclosure for the actual elliptic-gamma coefficients.

## Exact certificate and scope

The [certificate](one_nome_rank_four_contraction_40.py) verifies (3), (4), and (7) by exact arithmetic for both polynomial families in (8), and for a finite even coefficient sequence with genuinely complex and negative entries. The [saved output](one_nome_rank_four_contraction_40.json) records the exact isospectral difference and the signed complex contraction. It was run using

```sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/one_nome_rank_four_contraction_40.py
```

The complete-graph flow dimension grows from one at rank three to three at rank four and six at rank five. The new operator (4) captures the first increase exactly, while (9) shows why retaining only unlabeled spectral moments cannot support a general higher-rank induction. A successful large-rank estimate must preserve further additive charge data or exploit a physical identity that controls their complete signed contraction.
