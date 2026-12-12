# Signed vacuum control inside each resonance window

## Result

Continue with the exact finite-rank vacuum inputs and notation of [the positive dispersion identity](dispersion.md). Let $q_E$ be the actual vacuum weights of the normalized Hermitian cubic and let $q_n^0$ be the free weights at the same rank. Suppress $N$ in the subscripts. For even $n\ge0$ set $I_n=[n-1,n+1)\cap[0,\infty)$. Then for some finite absolute constants $C,k$,
$$
\boxed{\begin{aligned}
\left|\sum_{E\in I_n}q_E-q_n^0\right|
+\left|\sum_{E\in I_n}q_E(E-n)\right|
   &\le C(1+n)^k/c_N,\\
\sum_n (1+n)^{-14}\sum_{E\in I_n}q_E(E-n)^2
   &\le C/c_N .
\end{aligned}}
\tag{1}
$$
In particular a common thermal multiplier on a split vacuum resonance costs $1/c_N$ in the branch difference, even if the splitting is of order $1/\sqrt{c_N}$. Control of the actual thermal multiplier and its variation is separate. The proof below is a paper derivation awaiting review.

The second inequality follows directly from the positive moment by comparing $|1-e^{i\pi E}|$ with $|E-n|$ on $I_n$. The signed first moment requires more. We derive a dispersion representation that evaluates the *correlator* and then recover the moments. This avoids assuming a convergent genus series or treating nearly degenerate operators one by one.

## Evaluation kernel

Retain the rows, matrices $M,J$, and actions $\mathcal C,\mathcal U$ of the dispersion note. Fix $\zeta\in(0,1)$, initially different from $1/2$, and a constant real test row $h$. There are real rational rows $P,Q$ with at most simple poles at the six images of $\zeta$ under the permutations of $0,1,\infty$ such that
$$
\begin{gathered}
\mathcal C P=P,\quad (1+\mathcal U+\mathcal C\mathcal U)P=0,
\quad \mathcal C Q=\mathcal U Q=-Q,\\
P_S(0)=P_T(0)=Q_A(0)=0,\qquad
w(z)=P(z)+Q(z)\log[z/(z-1)]=O(z^2)\quad(z\to\infty),\\
\operatorname{Res}_{z=\zeta} Q=h,\qquad
\operatorname{Res}_{z=p} P=-\log|p/(p-1)|\operatorname{Res}_{z=p} Q
\quad\text{at every image }p .
\end{gathered}
\tag{2}
$$

To construct them work with rational rows growing no faster than degree eight at infinity. This space with the indicated poles is preserved by both actions, which generate $S_3$. Antisymmetrize $h/(z-\zeta)$ by the **sum** of the six signed group images to get $Q$. Only the identity contributes at $\zeta$. For $P$, give a row the displayed principal parts, then project by $(1+\mathcal C)/2-\frac16\sum_g g$ with the sum over the six actions. The principal parts are unchanged. Indeed $-\log|z/(z-1)|\,Q(z)$ on the real axis satisfies both required row equations by the two log identities used in forming the contour. Thus its residues satisfy those linear equations modulo polynomials. This gives both rows up to polynomial corrections.

Here is the finite linear algebra justifying the corrections.

* In polynomial rows of degree at most eight satisfying the first line of (2), the space of pairs $(P,Q)$ has dimension 13. Imposing the three endpoint zeros gives dimension 10 and further imposing the decay of $w$ gives dimension 3. The exact matrices and rank checks are in [check_kernel_space.py](check_kernel_space.py). For example the action on powers in degree indices $i,j=0,\ldots,8$ is $(-1)^i\binom ji$ for $\mathcal C$, $(-1)^i\binom{8-j}{i-j}$ for $\mathcal U$, with the indicated right matrix factors and out-of-range binomials zero.
* The first drop of three allows arbitrary endpoint correction. Then the degree-eight term of $P$ vanishes. In fact at zero the trace equation gives $P(0)(1+J)+P_8JM=0$, with $P_8$ the coefficient at infinity. The rational principal parts contribute no degree-eight term. The log is $O(1/z)$ at infinity. Thus only degrees three through seven have to be canceled.
* On those degrees $w(1-z)M=w(z)$ allows at most seven parameters, as seen in powers of $z-1/2$. Even powers have two components and odd powers one. The second drop of seven proves that arbitrary allowed tails can be canceled. Take fixed linear right inverses in these corrections. No matrix inversion depending on $\zeta$ is necessary.

Consequently $w$ has removable singularities at both exterior cuts and only two boundary poles with imaginary residues on the interior interval, using the upper boundary of the log. The interior residues are $-i\pi h$ at $\zeta$ and $-i\pi hM$ at $1-\zeta$.

## Evaluating the correlation

Use $K(x)=(1-x)^8w(-x/(1-x))J$ and let $m_i^{\zeta,h}$ be the moments (6) of the dispersion note with this new kernel. The contour proof there, now including small clockwise upper detours of the two interior poles, gives
$$
h f(\zeta)=-\pi^{-2}\sum_{i,\nu}
       (b_{i,\nu}-b^0_{i,\nu})m_i^{\zeta,h}(\nu).
\tag{3}
$$
Indeed the two half residues contribute $-2\pi^2 h f(\zeta)$. Away from them the real part of the weight is locally regular on the interior interval, so deleting the detour bases does not change its limiting integral. The two exterior poles on each side were removed in (2).

For every fixed $\zeta,h$ the evaluation moments are dominated by a constant times the positive moments $m_i$ of the dispersion note. For explicit control, use $k(y)=(1-y)(1+y)^{17}K(4y/(1+y)^2)$ there. At one it vanishes to order at least 13 since $w$ has growth at most two. At zero, $k_S,k_T=O(y(1+|\log y|))$ and $k_A=O(1)$. Indeed $Q_S(0)=Q_T(0)=0$ automatically from the $\mathcal U$ equation. Moreover the power-log expansion of $k_S$ has no term of degree two. To check this, extend the logs in the expansion by using $\log|y|$ at negative $y$. Replacing $y$ by $-y$ sends $x$ to $-x/(1-x)$. Thus
$$
k(-y)+k(y)J=-(1-y)(1+y)^{17} K(1-x) M J
=O(y^6).
$$
This uses the real-axis form of (5) of the dispersion note. Hence $(y\partial_y-1)^2 k_S=O(y^3(1+|\log y|))$ near zero, and is $O((1-y)^{11})$ near one. On compact interior intervals all kernels and their needed derivatives are bounded. Compare with the strictly positive kernels and nonzero leading coefficients in (8)–(9) of the dispersion note. The pointwise comparisons imply
$$
|m_i^{\zeta,h}(\nu)|\le C_{\zeta,h}\,m_i(\nu)
\tag{4}
$$
including the removable limits at six, eight and nine. In particular a possibly order-one raw $A$ weight at nine costs zero on both sides. Equations (3), (4) and the positive sum rule at both couplings give $h f(\zeta)=O_{\zeta,h}(1/c_N)$.

### Complex domain and growth of the comparison constant

Let $\mathcal D=\mathbb C\setminus((-\infty,0]\cup[1,\infty))$. For each image $p=g(\zeta)$, the real function $\log|p/(p-1)|$ on the seed interval is a signed linear combination of $\log\zeta$ and $\log(1-\zeta)$. Continue that combination on $\mathcal D$. Use the additive construction above even when orbit points coincide. It depends holomorphically on $\zeta$, with no division by a difference between orbit points. If an exterior orbit pole approaches the negative integration ray at a seed point, its residue cancels using that same local logarithm, so evaluation on the ray is removable also as a function of the parameter. These properties give locally uniform kernel estimates on $\mathcal D$, including at $\zeta=1/2$. Thus (3) holds there by normal convergence and uniqueness. It gives
$$
|f(\zeta)|\le C_{\mathcal K}/c_N\qquad(\zeta\in\mathcal K\Subset\mathcal D).
\tag{5}
$$

For nonreal $\zeta$, one can take $C_{\zeta,h}$ in (4) bounded by a fixed power of $B=2+|\zeta|+|\Im\zeta|^{-1}$ times a constant for fixed $h$. We detail the uniformity needed for coefficient extraction. Each orbit point, inverse modulus, residue, continued log and polynomial correction is bounded by a power of $B$. Every orbit point has $|\Im p|=|\Im\zeta|/|c\zeta+d|^2$ for a real unimodular representative of its Möbius map with determinant $\pm1$. Thus its distance from the integration line is at least an inverse power of $B$. In disks at zero and infinity of radius $B^{-k_0}$ in the respective coordinates $z,1/z$, for some fixed sufficiently large $k_0$, the rational coefficients are regular after removal of polynomial parts. Their Taylor bounds of any fixed order cost powers of $B$, by Cauchy's inequality. This proves the preceding endpoint estimates with polynomial constants on smaller disks, using the exact cancellations at zero and infinity. In the remaining interval $y,1-y$ are bounded below by inverse powers of $B$. Differentiating rational functions and the real log at most twice costs only powers of $B$. The positive comparison kernels have inverse bounds by powers of $B$ there, by their endpoint asymptotics and strict interior positivity. This proves the growth assertion.

## Extracting the moments

Write $X(y)$ and $X^0(y)$ for the physical identical-scalar vacuum sums. For nonreal $|y|<1$, with the principal logarithm, (3)–(5) imply
$$
|X(y)-X^0(y)|\le
\frac{C}{c_N}\big[(1-|y|)|\Im y|\big]^{-k_1}.
\tag{6}
$$
Indeed $\zeta=4y/(1+y)^2$ has $|\Im\zeta|=4|\Im y|(1-|y|^2)/|1+y|^4$ and the full correlator only restores polynomial factors in $\zeta$ and fixed polarizations. Equation (5) gives a rank-independent bound with the same $1/c_N$ on compact Euclidean subintervals. With (2) of the vacuum note this proves diagonal vacuum factorization at rate $O(1/c_N)$, since the normalized free connected graphs are themselves $O(1/c_N)$.

Define ordinary even power series $A(y)=\sum a_n y^n$ and $B_1(y)=\sum b_n' y^n$ for the two signed quantities inside the absolute values on the first line of (1), respectively. Their convergence in $|y|<1$ follows from the vacuum shell estimate. For $1/4\le|y|<1$, expanding $e^{(E-n)\log y}$ to order one gives
$$
X(y)-X^0(y)=A(y)+(\log y) B_1(y)
 +O\big(c_N^{-1}(1-|y|)^{-14}\big).
$$
The constant is uniform since $|\log y|\le\log 4+\pi$ and the quadratic remainder is controlled by the second inequality of (1). At $y$ and $-y$ the ordinary even series agree while the principal logarithms differ by $\pm i\pi$. Applying (6) at both points gives the same type of estimate for $A$ and $B_1$ with a possibly larger fixed exponent.

These two functions are holomorphic across the diameter. For $1/2\le|y|<1$ apply the sub-mean inequality to the log modulus on the circle of radius $r=(1-|y|)/4$ centered at $y$. The mean of $\log|\Im y+r\sin\theta|$ is at least $\log(r/2)$, by factoring the associated quadratic on the unit circle and using Jensen's formula. The two points on the diameter, if present, do not affect the integral. It follows that
$$
|A(y)|+|B_1(y)|\le C c_N^{-1}(1-|y|)^{-k}
$$
for some finite $k$. Cauchy estimates at $|y|=1-1/(n+2)$ give (1). In particular on each fixed compact part of the logarithmic radial cover with $0<|y|<1$ the diagonal difference is $O(1/c_N)$ by the same Taylor expansion. This statement concerns a vacuum four-point function.

## Application to a thermal multiplier

In the notation of the original thermal problem, put $d_E=a_{E,N}/q_E$ where $q_E>0$. The numerator here is the dimension-grouped thermal OPE coefficient. If $q_E=0$ the thermal coefficient is zero by the radial pairing. The ratio includes the geometric factors of the centered pair and is not an individual one-point function. For any chosen constants $\mu_n$ and a finite set of complete windows define
$$
V_n=\sum_{E\in I_n}q_E|d_E-\mu_n|^2 .
$$
With $u=-z_b$ on the physical branch, (1) and Cauchy–Schwarz give
$$
\begin{aligned}
\left|\sum_n\sum_{E\in I_n} a_{E,N}u^E(e^{i\pi E}-1)\right|
&\le \frac C{c_N}\sum_n (1+n)^{k'}r_b^n|\mu_n|\\
&\quad+\frac C{\sqrt{c_N}}
\left[\sum_n(1+n)^{14} r_b^{2n} V_n\right]^{1/2}.
\end{aligned}
\tag{7}
$$
For the common part use $u^E(e^{i\pi E}-1)=u^n[i\pi(E-n)+O((E-n)^2)]$, uniformly in the window. For the remainder use $|e^{i\pi E}-1|\le\pi|E-n|$. Here $k'=\max(k,14)$. The estimate passes to the dimension-ordered limit over successive complete windows whenever its right hand side is bounded. If $d_E$ varies by at most $L_n|E-n|$ from $\mu_n$, the second term can instead be bounded by $C c_N^{-1}\sum_n (1+n)^{14}r_b^n L_n$.

This gives a stronger comparison for smooth *physical* thermal multipliers and permits large individual coefficients. No such regularity is implied by degeneracy of the planar spectrum. In particular rotation of nearly degenerate states can move their thermal overlaps in opposite directions. Neither (1) nor the finite-rank KMS condition proves the required bounds on the window means or variances.
