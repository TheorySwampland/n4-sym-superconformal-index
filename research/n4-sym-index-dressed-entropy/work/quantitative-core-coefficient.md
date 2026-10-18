# Quantitative coefficient at the scalar onset

Date: 2026-10-18. The amplitude estimate in [source-amplitude.md](source-amplitude.md) permits direct coefficient extraction through the scalar onset. Two conjugate saddles can cancel at a prescribed lattice point, but shifting the first scalar charge by one avoids this cancellation uniformly. The result is an individual exact signed coefficient of size at least $c_\beta N^{-3}e^{(N^2-1)S}$ within bounded lattice distance of the formal core charge. These new deductions await independent review. They concern the ordinary maximizing core and its onset, not a scalar-dressed charge beyond it.

## Statement

Fix a sufficiently small temperature $\beta>0$. Use the four independent logarithmic radii $b=(b_1,b_2,b_3,b_p)$, with $b_q=b_1+b_2+b_3-b_p$. Let $K_\beta$ be a sufficiently small compact tube of the path

$$
b^\eta=\beta(\eta,1-\eta/2,1-\eta/2,1),
\qquad 0\le\eta\le2/3,
\tag{1}
$$

restricted to $b_1\ge0$. The other four decay rates have a common positive lower bound proportional to $\beta$. Choose this compact set inside a slightly larger such tube. The finite-dimensional conclusions of [scalar-onset.md, equations (17)–(20)](scalar-onset.md) hold throughout the larger tube: the dominant phase has a unique nondegenerate maximum in either conjugate chart, and its geometric maximizing core is unique. Define

$$
w_*(b)=\frac{\theta_*(b)+ib}{2\pi},\qquad
P(b)=\operatorname{Re}\mathcal F(w_*(b)),\qquad
\alpha(b)=-\nabla_bP(b),
$$

$$
S(b)=P(b)+b\cdot\alpha(b),\qquad
\mathcal F(w)=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
\quad \tau=\Delta_1+\Delta_2+\Delta_3-\sigma-1.
\tag{2}
$$

At $b_1=0$ these are the continuous formal boundary values. Write the exact index as $I_N(z)=\sum_{a\in\mathbb Z^4}c_N(a)z^a$, and set $L=N^2-1$.

There are constants $C_\beta,c_\beta>0$ and $N_\beta$ such that, for every $b\in K_\beta$ and $N\ge N_\beta$, some $a_N\in\mathbb Z^4$ satisfies

$$
\boxed{
\|a_N-L\alpha(b)\|_\infty\le C_\beta,
\qquad
|c_N(a_N)|\ge c_\beta N^{-3}e^{L S(b)}.
}
\tag{3}
$$

In fact, one may take $a_N$ to be either the coordinatewise nearest integer to $L\alpha(b)$ or that integer plus $e_1$. Enlarging $C_\beta$ accommodates the fixed choice in a rounding tie. This conclusion holds at every sufficiently large rank, without a subsequence or a divisibility requirement.

## A physical contour for every boundary target

For $b\in K_\beta$, use the nearby physical radius

$$
\widetilde b_N=b+\bigl(\max(b_1,\beta N^{-2})-b_1\bigr)e_1.
\tag{4}
$$

Then all five physical decays are positive, $\|\widetilde b_N-b\|\le\beta N^{-2}$, and the balanced $q$ decay increases by the same amount as the first decay. The slightly larger tube contains these contours. Their first scalar radius obeys

$$
1-|x_{1,N}|\ge c_\beta N^{-2}.
\tag{5}
$$

Consequently the sparse condition of source-amplitude (17) and its diffuse counterpart hold uniformly for $b\in K_\beta$ once $N$ is sufficiently large. In either surviving physical phase box, that note gives

$$
I_N(e^{-\widetilde b_N+i\theta})
=N\exp\!\left[L\mathcal F\left(\frac{\theta+i\widetilde b_N}{2\pi}\right)\right]
\bigl(1+r_N(\theta)\bigr),
$$

$$
|r_N(\theta)|\le \varepsilon_\beta+C_\beta e^{-c_\beta N},
\qquad \varepsilon_\beta\le C_D e^{-\gamma/\beta}.
\tag{6}
$$

The conjugate chart uses the conjugate action. All constants are uniform on the fixed real phase boxes and on the clipped radius family. No derivative estimate for $r_N$ is used below. In particular, its complex domain may narrow as the first decay approaches zero.

The scalar-regular diffuse and phase-exterior estimates in scalar-onset.md give a strict gap outside the two fixed surviving boxes. More explicitly, the only scalar pole cost there is $O_\beta(N\log(N/(1-|x_{1,N}|)))=O_\beta(N\log N)$, whereas the fixed phase gap is a positive multiple of $N^2$. After increasing $N_\beta$,

$$
\sup_{\theta\text{ outside the two boxes}}
|I_N(e^{-\widetilde b_N+i\theta})|
\le \exp\!\left[L\bigl(P(\widetilde b_N)-\delta_\beta\bigr)\right]
\tag{7}
$$

for a fixed $\delta_\beta>0$. Inside each box the formal maximum is unique and nondegenerate. Thus the part outside a smaller fixed neighborhood of its maximizer also has an exponential gap, now using (6).

## Gaussian phase condition

Put $\widetilde\theta=\theta_*(\widetilde b_N)$ and define the complex Hessian in physical phase coordinates by

$$
H(b)=-\frac1{4\pi^2}\,\partial_w^2\mathcal F(w_*(b)).
\tag{8}
$$

It is symmetric and $\operatorname{Re}H(b)$ is positive definite. The Gaussian integral is therefore

$$
\int_{\mathbb R^4}e^{-u^THu/2}\,du
=(2\pi)^2(\det H)^{-1/2},
\tag{9}
$$

where the square-root branch is defined by continuous continuation from positive real symmetric matrices. The ratio of the modulus of this integral to the integral of its modulus is

$$
\kappa(b)=
\left(\frac{\det(\operatorname{Re}H(b))}{|\det H(b)|}\right)^{1/2}>0.
\tag{10}
$$

The lower bound for $\kappa$ can be chosen independently of sufficiently small $\beta$. To see this without comparing badly scaled physical entries, use two electric phase variables $x_1,x_2$ and the scaled angular phases $U,V$. Put $h=\beta/(2\pi)$, write $\sigma=ht_p(U+i)$ and $\tau=ht_q(V+i)$, and use balancing for the third electric phase. The leading action is

$$
h^2\mathcal F\longrightarrow
-\frac{\pi i\,x_1x_2(1-x_1-x_2)}{t_pt_q(U+i)(V+i)}.
\tag{11}
$$

Its maximizer is $x_1=x_2=1/3$, $U=V=-1/\sqrt3$. The limiting negative Hessian is block diagonal. Up to positive real factors, its electric block has phase $\pi/6$ and its angular block has phase $-\pi/6$; each block is a positive definite real $2\times2$ matrix times that phase. Hence

$$
\kappa(b)=\frac34+O(\beta)
\tag{12}
$$

uniformly on the compact ratio tube. The real change of phase coordinates leaves (10) unchanged because its determinant appears squared in both determinants. In particular we may arrange $\kappa(b)\ge1/2$ by first shrinking the fixed tube if necessary and then taking $\beta$ sufficiently small. The exponentially small $\varepsilon_\beta$ in (6) can therefore be made smaller than the fixed Gaussian phase margin.

## Exact coefficient extraction

Let $k_N$ be the coordinatewise nearest integer to $L\alpha(b)$. For $q\in\{0,1\}$, set $a=k_N+qe_1$. Smoothness of the charge map on the larger compact tube and (4) imply

$$
\|a-L\alpha(\widetilde b_N)\|\le C_\beta.
\tag{13}
$$

Write $\widetilde P=P(\widetilde b_N)$ and $\widetilde F=\mathcal F(w_*(\widetilde b_N))$. Expanding the formal phase at its maximizer, using the physical saddle equation $\partial_\theta\mathcal F=i\alpha$, and changing variables $\theta-\widetilde\theta=L^{-1/2}u$, gives for the minus-box contribution to the coefficient

$$
\frac{N L^{-2}}{(2\pi)^2}
e^{\widetilde b_N\cdot a+L\widetilde F-i a\cdot\widetilde\theta}
\left[(\det H(\widetilde b_N))^{-1/2}+E_{N,a}\right],
\tag{14}
$$

where

$$
|E_{N,a}|
\le
\left[\varepsilon_\beta+o_{\beta}(1)\right]
\bigl[\det\operatorname{Re}H(\widetilde b_N)\bigr]^{-1/2}.
\tag{15}
$$

The $o_\beta(1)$ is uniform for $b\in K_\beta$ and both choices of $q$. This is the ordinary finite-dimensional Gaussian expansion for the analytic formal action. Its bounded charge offset in (13) changes the scaled linear term by $O_\beta(L^{-1/2})$. The error involving $r_N$ is bounded directly in modulus by (6) times the real Gaussian integral. Dominated convergence, the uniform negative real Hessian, and the fixed local phase gap justify (15). Thus (14) does not presume convergence or differentiability of the normalized amplitude.

The exact index has real coefficients. The opposite phase box contributes the complex conjugate of (14), and (7) is exponentially smaller. Define

$$
D_N=(\det H(\widetilde b_N))^{-1/2},
\qquad
\phi_{N,a}=L\operatorname{Im}\widetilde F-a\cdot\widetilde\theta+\arg D_N.
\tag{16}
$$

Combining the two boxes yields

$$
\begin{aligned}
c_N(a)
={}&\frac{2NL^{-2}}{(2\pi)^2}
e^{\widetilde b_N\cdot a+L\widetilde P}|D_N|\\
&\times\left[
\cos\phi_{N,a}
+O\!\left(\frac{\varepsilon_\beta+o_\beta(1)}{\kappa(\widetilde b_N)}\right)
\right].
\end{aligned}
\tag{17}
$$

The constant in the displayed error can be taken uniformly on the compact tube. One may instead retain the explicit upper bound from (15) if desired.

## A bounded shift prevents cancellation

For every real $\phi,\vartheta$,

$$
\max\{|\cos\phi|,|\cos(\phi-\vartheta)|\}
\ge\left(\frac{1-|\cos\vartheta|}{2}\right)^{1/2}.
\tag{18}
$$

Indeed, the sum of their squares is $1+\cos(2\phi-\vartheta)\cos\vartheta$. In the present phase box $\widetilde\theta_1$ stays near $2\pi/3$, uniformly through the scalar onset. Hence the right side of (18) is bounded below by a fixed $c_0>0$.

Changing $a=k_N$ to $a=k_N+e_1$ subtracts exactly $\widetilde\theta_1$ from the phase (16), while $D_N$ is unchanged. Choose $\beta$ so small that the fixed amplitude error in (17) is at most $c_0/4$, and then increase $N_\beta$ so that its remaining error is at most $c_0/4$. At least one of these two lattice points therefore satisfies

$$
|c_N(a)|\ge c_\beta N^{-3}
\exp\!\left[L P(\widetilde b_N)+\widetilde b_N\cdot a\right].
\tag{19}
$$

Finally, put $d_N=a-L\alpha(b)$, which is uniformly bounded. Taylor expansion and $\nabla P(b)=-\alpha(b)$ give

$$
\begin{aligned}
L P(\widetilde b_N)+\widetilde b_N\cdot a-LS(b)
={}&L\left[P(\widetilde b_N)-P(b)
+(\widetilde b_N-b)\cdot\alpha(b)\right]
+\widetilde b_N\cdot d_N\\
={}&O_\beta(L\|\widetilde b_N-b\|^2)+O_\beta(1)
=O_\beta(1).
\end{aligned}
\tag{20}
$$

Absorbing this bounded quantity into the constant proves (3).

## Consequence and limit

For the symmetric scalar onset of scalar-onset (36),

$$
\alpha_0=\left(\frac{s^3}{2},\frac{s^3-s}{2},\frac{s^3-s}{2},0\right),
\qquad
\beta=\frac\pi{\sqrt{(s+1)(3s-1)}},
\tag{21}
$$

with $s$ sufficiently large, (3) gives an exact coefficient within bounded distance of $(N^2-1)\alpha_0$ and

$$
\log|c_N(a_N)|\ge (N^2-1)S_0-3\log N-O_\beta(1).
\tag{22}
$$

Thus the known onset rate has an explicit quantitative coefficient witness. The same proof applies to the adjacent ordinary core family, uniformly on the stated compact set. The pair of candidate charges is needed to handle the two conjugate saddle phases; neither candidate is asserted to work at every rank by itself.

This result does not identify a retained scalar-cycle functional with the ordinary index. Such a functional may contain additional signed insertions or analytic-cycle subtraction. Its nonzero amplitude and its domination over other roots or higher-cycle terms remain separate questions. In particular (22) alone does not transport the lower bound to $\alpha_0+a e_1$ for any fixed $a>0$.
