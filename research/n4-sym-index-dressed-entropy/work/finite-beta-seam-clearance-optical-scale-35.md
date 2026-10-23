# Seam clearance and optical scale on the corrected contour

Date: 2026-10-23. A fixed rotated projection of the exact coarse contour is strictly increasing through every translated seam. This gives a quantitative vector-divisor guard for actual uniformly sampled particles, independent of their lift colors. The full optical coupling has a simpler scalar form than its original quotient suggests: the modular coefficient of the endpoint logarithm cancels from its leading behavior. An explicit endpoint interval lies in the word-independent weak-coupling strip.

The force of the uncorrected sampled particles separates into the scalar endpoint quadrature defect, the explicit color force, and a uniformly small smooth-source quadrature error. A direct infinite-lattice optical join and a bounded acoustic profile cancel these two defects. After a slowly growing cutoff, their superposition gives actual finite-particle configurations whose complete force tends to zero at every fixed signed particle label near every seam, at each fixed coarse stage. The vector guard survives. This is a local endpoint result; it supplies neither a global stationary configuration nor an inverse for the entire varying-contour problem. The new deductions await separate independent review.

## Contour and rotated coordinate

Use the authoritative [complete-source coarse contour](finite-beta-exact-coarse-contour-correction-34.md), retaining $\delta_N=\beta/N^2$. Write $\epsilon=1/M$, $M\ge4$, and extend its inverse cumulative parametrization by

$$
y(t+1)=y(t)+1,
\qquad
F_M(x)=\frac{p+y(t)}M,
\quad x=\frac{p+t}M,
\quad p\in\mathbb Z,
\quad0\le t\le1.
\tag{1}
$$

Thus $F_M(x+1)=F_M(x)+1$. The endpoint derivatives agree and vanish, so the extension is $C^1$. It is analytic inside each open stage interval. On that interval,

$$
F_M'(x)=y'(t)=\rho(y(t))^{-1}.
\tag{2}
$$

Let $L(y)=\log(2\sin\pi y)$ on the parallelogram specified in the coarse theorem, and put $L_-=\max(-\operatorname{Re}L,0)$. The established bounds imply

$$
\operatorname{Re}(e^{-i\pi/4}\rho)
\ge\frac13+\frac\epsilon8L_-;
\qquad
|\rho|\le4+\epsilon L_-.
\tag{3}
$$

The second bound follows directly from the logarithmic form and its full-source remainder estimate. Therefore

$$
\boxed{
\frac{d}{dt}\operatorname{Re}(e^{i\pi/4}y(t))
=\frac{\operatorname{Re}(e^{-i\pi/4}\rho)}{|\rho|^2}
\ge\frac1{48(1+\epsilon L_-)}>0
\quad(0<t<1).
}
\tag{4}
$$

This fixed rotated projection, rather than the ordinary real projection, is the useful global order. It is preserved by the full physical source even when the limiting endpoint tangent is slightly rotated.

## Quantitative gap through a seam

Let $s=\min(t,1-t)$. The cumulative inverse bound in the coarse theorem gives

$$
|y(t)|\ge\frac{t}{8[1+\epsilon\log(1/t)]},
\qquad 0<t<1,
\tag{5}
$$

and the reflected estimate for $|1-y(t)|$. To verify (5), insert $d=t/[8(1+\epsilon\log(1/t))]$ into
$t\le |y|[4+2\epsilon\log(2/|y|)]$. The right side at this $d$ is strictly less than $t$, and the displayed function of $d$ is increasing on the relevant interval.

The sine lower bound used in the coarse theorem now yields

$$
L_-(y(t))
\le\log8+\frac54\log\frac1s.
$$

Apply (5) and its reflected version, and use the smaller $s$ in both lower bounds. Since $\epsilon\le1/4$, (4) consequently implies

$$
\boxed{
\frac{d}{dt}\operatorname{Re}(e^{i\pi/4}y(t))
\ge\frac1{96[1+\epsilon\log(1/s)]}.
}
\tag{6}
$$

This estimate includes the logarithmic loss at both endpoints. It is not a positive lower bound on the derivative at the seam itself.

Consider a physical parameter interval of length $d\le1/2$. Its length in the periodically extended $t$ coordinate is $\ell=Md$. In at least half of this interval, the distance to an integer is at least $\min(\ell,1)/12$. Indeed, an interval of length at most one meets at most two seam neighborhoods; an interval of length at least one meets at most $\ell+2$, and the same elementary measure bound applies. Integrating the positive projection in (6) gives

$$
\boxed{
|F_M(x+d)-F_M(x)|
\ge\frac{d}{192\left[1+M^{-1}
\log\dfrac{12}{\min(1,Md)}\right]}.
}
\tag{7}
$$

Positivity of the projection permits the same lower bound on any longer parameter interval by retaining a subinterval of length $d$. For two parameters $x_i,x_j$, let $d_{ij}=\operatorname{dist}(x_i-x_j,\mathbb Z)>0$. Periodicity in (1) therefore proves the all-translate statement

$$
\boxed{
\min_{m\in\mathbb Z}|F_M(x_i)-F_M(x_j)-m|
\ge\frac{d_{ij}}{192\left[1+M^{-1}
\log\dfrac{12}{\min(1,Md_{ij})}\right]}.
}
\tag{8}
$$

Assign arbitrary integer lift colors $e_j$, and subtract the common mean to obtain trace-zero particles $r_j=F_M(x_j)-e_j-\bar r$. Neither operation changes the minimum in (8). In particular, for the uniform midpoint parameters $x_j=(j+1/2)/N$, $N\ge M$,

$$
\boxed{
\min_{i\ne j,\,m\in\mathbb Z}|r_i-r_j-m|
\ge d_{N,M}:=
\frac1{192N[1+M^{-1}\log(12N/M)]}.
}
\tag{9}
$$

This is an actual finite-particle divisor guard, including pairs on opposite sides of a stage boundary and the global integer seam. A further displacement with maximum norm at most $d_{N,M}/4$ preserves at least half of this guard. Common trace recentering remains harmless.

## Exact optical coupling

The coarse source moments are denoted by $A_l=\int_0^1e^{2\pi ily}\rho(y)dy$, and $c_l=C_{lM}(\delta_N)$. Define

$$
\mathfrak a(y)=1+2M\sum_{l\ge1}lc_lA_l\cos(2\pi ly).
\tag{10}
$$

The exact $M$-fold symmetry of the coarse law gives

$$
\mathfrak a(y)=1+\frac{\omega(Y)}{2\pi i},
\qquad
\omega(Y)=\int h_{\delta_N}'(Y-r)\,d\mu_{M,N}^{\mathrm{corr}}(r),
\quad Y=\frac{p+y}M.
\tag{11}
$$

The logarithmic coefficient in the density has exactly the same factor. In the notation of the coarse theorem,

$$
\rho(y)=1+b(y)-\frac{i\epsilon}{\pi}\mathfrak a(y)L(y).
\tag{12}
$$

Its estimates give $|\mathfrak a-1|\le K_M$ and $|b|\le K_M$, with
$K_M=100\,400^{-M}/(1-5\,400^{-M})^2\le\epsilon^2/1000$. Hence, on the entire contour domain,

$$
\Sigma(y):=\frac{1+b(y)}{\mathfrak a(y)},
\qquad |\Sigma(y)-1|\le3K_M.
$$

The required colored-cell coupling from the [optical matching equation](finite-beta-acoustic-microcell-assembly-34.md) is therefore exactly

$$
\boxed{
\lambda(y)=\frac{\mathfrak a(y)}{\rho(y)}
=\left[\Sigma(y)-\frac{i\epsilon}{\pi}L(y)\right]^{-1}.
}
\tag{13}
$$

All physical modular modes and the original regulator are retained in (10)–(13). The simplification is algebraic, not a bare-kernel substitution.

Let $\gamma$ be the endpoint logarithmic coefficient from the coarse theorem. Then $\mathfrak a(0)=\gamma/\epsilon$, and

$$
\boxed{
\lambda(t)\sim\frac{i\pi}{\epsilon\log t}
=-\frac{i\pi M}{\log(1/t)}
\quad(t\downarrow0).
}
\tag{14}
$$

The coefficient $\gamma$ has canceled. In contrast, the physical spacing factor remains $y'(t)\sim i\pi/(\gamma\log t)$. This distinction matters when scaling a local cell and its inverse.

The denominator in (13) has real part

$$
\operatorname{Re}\Sigma(y)+\frac\epsilon\pi\operatorname{Arg}(2\sin\pi y)
\in(1-\epsilon-3K_M,\,1+\epsilon+3K_M)
\subset(0,4/3).
\tag{15}
$$

In particular $\operatorname{Re}\lambda>0$. For an integer cell period $l\ge2$, put

$$
T_{M,l}=\exp(-24M\sqrt l).
$$

If $s=\min(t,1-t)\le T_{M,l}$, the inverse cumulative estimate $|y(t)|\le3t$ near the left endpoint and reflection near the right endpoint imply
$L_-\ge\log(1/s)-\log30$. Equations (13)–(15) then give

$$
\boxed{
0<\operatorname{Re}\lambda(t)
\le\frac{16\pi^2M^2}{3\log^2(1/s)}
<\frac4{27l}<\frac1{6l}.
}
\tag{16}
$$

For example, the stage period $l=4M$ enters this strip for $s\le e^{-48M^{3/2}}$. This supplies an explicit endpoint region for the [word-independent strip-cell theorem](finite-beta-cell-imaginary-axis-strip-35.md). Its local microscopic inverse must still be scaled by the complex tangent $y'$; real-interval coercivity does not transfer unchanged to the whole contour.

## Actual sampled force

For clarity, take $N=MK$ and a common color period $l\mid K$ such that $l x_p$ is integral in every block. In block $p$, choose an $l$-periodic binary word of mean $x_p$, and set

$$
t_j=\frac{j+1/2}{K},
\qquad
Y_{p,j}=\frac{p+y(t_j)}M,
\qquad
r_{p,j}^{0}=Y_{p,j}-e_{p,j},
\quad0\le j<K.
\tag{17}
$$

These particles have trace zero: reflection pairs the values $y(t_j)$ to sum to $K/2$, and the color counts equal $Kx_p$. Their vector guard is (9).

The cotangent addition identity gives the exact finite sum reduction

$$
\frac{2\pi}{N}\sum_{(q,b)\ne(p,j)}
\cot\pi(r_{p,j}^{0}-r_{q,b}^{0})
=\frac{2\pi}{K}\sum_{b\ne j}
\cot\pi(y(t_j)-y(t_b)).
\tag{18}
$$

The omitted same-index images cancel in pairs. Thus the singular quadrature problem is exactly one-dimensional in the endpoint parameter, not a new $M$-block singular sum.

The full Gaussian and modular source have a controlled ordinary quadrature error. The bound $|y'|\le3$ follows from (3), and every fixed source derivative is uniformly bounded on the common physical strip. Within each block, the color discrepancy has a finite bound $D_l$, and its total is zero. Summation by parts for the color discrepancy and the midpoint rule for the two smooth color functions prove

$$
\max_i\left|
\frac1N\sum_j S_{\delta_N}(r_i-r_j^0)
-\int S_{\delta_N}(r_i-r)\,d\mu_{M,N}^{\mathrm{corr}}(r)
\right|
\le\frac{C(1+D_l)}N.
\tag{19}
$$

The constant can be taken uniform in $M\ge4$, $N\ge2$ on a fixed smaller source strip. For balanced words, $D_l$ can be bounded independently of the period. No modular tail is omitted.

The [pointwise continuation of the coarse equation](finite-beta-varying-coupling-cell-continuation-35.md) sets its color-averaged force to zero on the contour. Since the smooth force at fixed folded $Y$ is affine in the actual lift, (18)–(19) give the particlewise decomposition

$$
\boxed{
f_{p,j}(r^0)
=\Delta_K(t_j)
+2\pi i\mathfrak a(y(t_j))(x_p-e_{p,j})
+O\!\left(\frac{1+D_l}{N}\right),
}
\tag{20}
$$

where

$$
\Delta_K(t_j)=
\frac{2\pi}{K}\sum_{b\ne j}\cot\pi(y(t_j)-y(t_b))
-2\pi\operatorname{PV}\int_0^1
\cot\pi(y(t_j)-y(t))\,dt.
\tag{21}
$$

Equation (20) isolates the actual optical force. Its coefficient does not become small at a seam even though $\lambda$ tends to zero: the microscopic cotangent response is simultaneously amplified by $\rho$.

## Endpoint displacement scale

Fix a stage and a signed half-index $a\in\mathbb Z+1/2$ near a seam. The corresponding parameter is $|a|/K$ on the appropriate side. Put $C_M=-i\pi/\gamma$. The endpoint expansion gives, with a logarithmically corrected scale $\Lambda_K=\log K+\log\log K+O_M(1)$,

$$
\frac{y(a/K)}M
\sim\frac{C_M a}{N\Lambda_K},
\qquad
h_K:=\frac1{N\rho(y(1/(2K)))}
\sim\frac{C_M}{N\Lambda_K},
\qquad
\lambda_K\sim-\frac{i\pi}{\epsilon\Lambda_K}.
\tag{22}
$$

The odd extension is used for negative signed indices. All quantities may retain their $N$ dependence through $\delta_N$; the estimates are uniform over its allowed range at a fixed stage.

For a fixed cell word, let $v$ be its derivative at $\lambda=0$ in a trace-zero gauge. The linearized cell equation is

$$
J_0v+2\pi i(x_p-e)=0.
\tag{23}
$$

Its leading physical optical displacement is

$$
\boxed{
\delta r^{\mathrm{opt}}=h_K\lambda_Kv
\sim-\frac{\pi^2}{\epsilon\gamma N\Lambda_K^2}v.
}
\tag{24}
$$

It is one logarithm smaller than the local gap, but its cotangent response is order one and cancels the second term of (20) in the frozen local model. A linear cell correction leaves a frozen nonlinear remainder $O_{M,l}(1/\Lambda_K)$; an exact strip cell removes that particular remainder. Neither assertion removes the scalar quadrature defect $\Delta_K$ or joins two different words by itself.

The [endpoint quadrature calculation](finite-beta-endpoint-quadrature-inner-correction-35.md) proves

$$
\Delta_K(a)+\frac2{C_M}H(a)\longrightarrow0,
\qquad
H(1/2)=1.26085312122\ldots,
\tag{25}
$$

uniformly in the original regulators at a fixed stage. It also constructs a bounded real odd profile $\mathfrak h$ on $\mathbb Z+1/2$ satisfying

$$
\sum_{b\ne a}\frac{\mathfrak h(a)-\mathfrak h(b)}{(a-b)^2}
=-H(a),
\qquad
\mathfrak h(a)\longrightarrow-\frac14\operatorname{sgn}(a).
\tag{26}
$$

Its physical correction scale is $C_M/(N\Lambda_K^2)$, distinct from the coefficient $1/(\epsilon\gamma)$ in the optical displacement (24). The two mechanisms have the same logarithmic order at a fixed stage, but cancel different terms in (20).

## Direct optical join

The two words on opposite sides of a seam need not be the same. Identify their particle labels with $a\in\mathbb Z+1/2$, and set

$$
c_a=
\begin{cases}
x_p-e_a,&a>0,\\
x_{p-1}-e_a,&a<0,
\end{cases}
\tag{27}
$$

with cyclic block labels at the global seam. Each tail is periodic with zero mean. Hence $c=\Delta R$ has a bounded real discrete primitive, even when the periods or words differ.

The [infinite optical join](finite-beta-infinite-optical-join-35.md) supplies a purely imaginary sequence $V^{(p)}$, anchored at one label, satisfying

$$
\begin{aligned}
(\mathcal AV^{(p)})_a
&:=2\sum_{b\ne a}\frac{V^{(p)}_a-V^{(p)}_b}{(a-b)^2}
=2\pi i c_a,\\
|V^{(p)}_a|&\le C_{M,l}\log(2+|a|),
\qquad
\|\Delta V^{(p)}\|_\infty
\le\pi\mathfrak c\,\operatorname{osc}R,
\quad \mathfrak c<0.494.
\end{aligned}
\tag{28}
$$

The lattice sum is absolutely convergent. The theorem uses an explicit potential kernel and does not assume an inverse for a joined finite array. In particular, different words introduce no missing seam delta function or constant optical force.

## Combined finite-particle correction

Fix $M$ and the words in (17), and let $K\to\infty$ through even multiples of their common period. In the following formulas, all density and source coefficients retain their actual $\delta_N$. Use the reference point $t_*=1/(2K)$ and define

$$
s_K=\frac1{N\rho(y(t_*))},
\qquad
\lambda_K=\frac{\mathfrak a(y(t_*))}{\rho(y(t_*))},
\qquad
d_K=\frac{Ns_K^2}{C_M}.
\tag{29}
$$

Thus $s_K$ is the $h_K$ in (22); the different letter avoids confusion with the bounded acoustic profile. Let $\chi$ be a fixed even smooth cutoff, equal to one on $[-1,1]$ and zero outside $[-2,2]$, and set $R_K=(\log K)^{1/4}$. In the disjoint window around seam $p$, move the actual particles by

$$
\boxed{
\delta r_{p,a}
=\chi(a/R_K)
\left[s_K\lambda_K V^{(p)}_a+d_K\mathfrak h(a)\right].
}
\tag{30}
$$

Apply these changes at all the finitely many seams and subtract their common mean. The resulting array remains trace zero. The common subtraction does not change any pair force or divisor distance.

For every fixed signed half-label $a$ near any seam $p$, the complete normalized physical force satisfies

$$
\boxed{
f_{p,a}(r^0+\delta r-\overline{\delta r})
\longrightarrow0
\quad(K\to\infty,\ M\text{ fixed}).
}
\tag{31}
$$

At sufficiently large $K$, the whole corrected array retains the global vector-divisor lower bound $d_{N,M}/2$. This conclusion concerns actual particle positions and their nonlinear force. It is not merely cancellation of a finite collection of moments.

Here is the proof. First, (22), (28), and (29) imply

$$
\|\delta r\|_\infty
\le C_{M,l}|s_K|
\frac{1+\log R_K}{\log K}
=o(d_{N,M}).
\tag{32}
$$

The last comparison uses $|s_K|\asymp_M1/(N\log K)$ and (9). Hence every straight segment used to evaluate the nonlinear force stays off all vector divisors. The additional height tends to zero and stays in the original common source strip.

For fixed signed labels $a,b$ near a seam, the actual uncorrected gaps obey

$$
\frac{r_a^0-r_b^0\pmod{\mathbb Z}}{s_K}
\longrightarrow a-b.
\tag{33}
$$

The representative in (33) is the small folded difference, so the integer colors have disappeared. For all remaining labels, (8)–(9) give the uniform domination

$$
\operatorname{dist}(r_a^0-r_b^0,\mathbb Z)
\ge c_M|s_K|\,d_{ab},
\tag{34}
$$

where $d_{ab}$ is their positive circular index distance. This follows by comparing the logarithmic denominator in (8) with $\log K$; it is bounded above by $1+M^{-1}\log(12K)$. The constant is independent of $K$ at the fixed stage. Thus the first cotangent variation admits a summable bound proportional to $\log(2+d_{ab})/d_{ab}^2$ for the optical part and to $d_{ab}^{-2}$ for the acoustic part.

Using (33), dominated convergence, and the fact that the cutoff tends to one at every fixed label, the optical force change is

$$
\delta f_a^{\mathrm{opt}}
=-\frac{\lambda_K}{Ns_K}(\mathcal AV^{(p)})_a+o(1)
=-2\pi i\mathfrak a(y(t_*))c_a+o(1).
\tag{35}
$$

It cancels the optical term in (20), since $\mathfrak a(y(t_a))-\mathfrak a(y(t_*))\to0$. The same argument, with (26), gives

$$
\delta f_a^{\mathrm{ac}}
=-\frac{d_K}{Ns_K^2}(\mathcal A\mathfrak h)_a+o(1)
=\frac2{C_M}H(a)+o(1).
\tag{36}
$$

This cancels (25). The coefficients $\mathfrak a$ and $C_M$ in these equations may depend on $N$; their established uniform bounds are sufficient for the displayed $o(1)$ statements.

The quadratic and mixed cotangent remainder also tends to zero. At a fixed target, (28), (30), and (34) bound it by

$$
\begin{aligned}
\frac{C_{M,l}}{N|s_K|}
\sum_{b\ne a}
\frac{\left[|\lambda_K|\log(2+d_{ab})
+|Ns_K/C_M|\right]^2}{d_{ab}^3}
&=O_{M,l}\!\left(\frac1{\log K}\right).
\end{aligned}
\tag{37}
$$

Here $1/(N|s_K|)=O_M(\log K)$, while both $|\lambda_K|$ and $|Ns_K/C_M|$ are $O_M(1/\log K)$. The finite number of other seam windows contributes only tails of the same summable bounds. The complete smooth force changes by $O(\|\delta r\|_\infty)$, since its first derivative is uniformly bounded on the protected source strip. Together with (19), (20), and (25), these facts prove (31).

This argument joins distinct optical words directly in the endpoint scaling limit. It does not infer a global inverse from the local strip-cell theorem, and it does not require the two sides to share an exact finite-period cell.

## Scope

The rotated projection proves genuine all-seam divisor clearance for the quantile particles and protects the explicit local corrections. The exact scalar coupling identifies a quantitative endpoint region where regular word-independent local cells are available. More directly, the bounded-discrepancy optical join and universal acoustic profile give the complete particlewise limit (31) for every fixed finite set of seam labels.

A bound for a frozen local cell is not a coercive inverse for cells placed along a changing complex tangent. The result here is also not uniform over arbitrary growing label ranges or stages. An actual global construction must control the remaining interior particles, the overlap between its interior cell description and this endpoint scaling, and an inverse in a compatible norm. These local results do not establish exact finite-rank stationarity, a physical-cycle contribution, or the signed entropy assertion.
