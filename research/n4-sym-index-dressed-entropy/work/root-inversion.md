# Root rank inversion

The full nonresonant sample determinant has an exact relation between the interior and exterior rank-fugacity regions. Its Gaussian contraction exchanges the two physical nonscalar fugacities and supplies every exterior rank coefficient, extending the boundary value in [root-lower.md](root-lower.md). The result preserves the complex phase. It does not identify the exterior coefficients with the interior coefficients whose large-rank growth is required.

## Sample identity

Use the analytic-annulus assumptions and notation of [fermion-root.md](fermion-root.md), with $\zeta=e^{-2\pi i/5}$ and $a_m=b_m=0$ when $5\mid m$. Write

$$
K=D_\zeta BA,\qquad C=X_-X_+,\qquad L=C^{-1}KC=D_\zeta+E,
$$

and denote the resulting relative determinant by $F_\zeta(s;a,b)$. It is holomorphic off the five possible vacuum singularities $s^5=-1$, and at $s=\infty$. Then

$$
\boxed{
F_\zeta(s;a,b)
=\exp\left[\sum_{5\nmid m}\frac{m a_mb_m}{1-\zeta^m}\right]
F_{\zeta^{-1}}\left(s^{-1};(-a_m)_m,(-\zeta^{-m}b_m)_m\right).}
\tag{1}
$$

Initially take $s\ne0$ away from the vacuum singularities. Set $D=D_\zeta$, $\zeta'=\zeta^{-1}$, $a'_m=-a_m$ and $b'_m=-\zeta^{-m}b_m$. The corresponding kernel satisfies

$$
K'=D^{-1}B'A'=AK^{-1}A^{-1}.
\tag{2}
$$

Indeed $K^{-1}=A^{-1}B^{-1}D^{-1}$ and $DB^{-1}D^{-1}=B'$. The triangular conjugators for the primed model satisfy

$$
X'_-=X_-,\qquad X'_+=AX_+,\qquad C'=X_-AX_+.
$$

Consequently

$$
L'=(C')^{-1}K'C'=G^{-1}L^{-1}G,
\qquad
G=C^{-1}A^{-1}C'
=X_+^{-1}X_-^{-1}A^{-1}X_-AX_+.
\tag{3}
$$

The commutator of an analytic and a coanalytic annulus symbol is trace class. Hence $G-I$ is trace class; $G$ is also bounded and invertible. There is therefore no determinant anomaly in replacing $L'$ by $L^{-1}$ in a relative determinant with reference $D^{-1}$. More explicitly, if $R=I+s^{-1}D^{-1}$, the extra factor is $G^{-1}RGR^{-1}$, whose Fredholm determinant is one because $G=I+\text{trace class}$.

Inversion of the relative determinant now gives

$$
\begin{aligned}
F_\zeta(s;a,b)
&=\det\bigl[(I+sL)(I+sD)^{-1}\bigr]\\
&=\det(LD^{-1})\,
\det\bigl[(I+s^{-1}L^{-1})(I+s^{-1}D^{-1})^{-1}\bigr]\\
&=F_\zeta(\infty;a,b)F_{\zeta^{-1}}(s^{-1};a',b').
\end{aligned}
$$

The exact boundary value in root-lower.md is the exponential in (1). This proves (1), including at zeros of either determinant by continuity. The formulas use the relative Fredholm determinant only; a determinant of the bare non-trace-class operator $K$ is unnecessary.

## Exterior Gaussian coefficient

Take geometric nonresonant couplings $\gamma_m$, put

$$
h_m=\frac{\gamma_m}{1-\zeta^m},\qquad
a_m=\sqrt{\gamma_m/m}\,\xi_m,\qquad
b_m=\sqrt{\gamma_m/m}\,\overline{\xi_m},
$$

and assume

$$
\operatorname{Re}h_m<1\quad\hbox{for every }m,
\qquad \sum_m|h_m|R^{2m}<\infty
\quad\hbox{for some }R>1.
\tag{4}
$$

The same complex square root is used in $a_m,b_m$. Define an exterior coefficient by extracting the coefficient before taking the Gaussian expectation:

$$
E_N(\gamma):=
\mathbb E\,[u^N]F_\zeta(u^{-1};a,b),\qquad N\ge0.
\tag{5}
$$

The coefficient at $u=0$ is legitimate because each sample determinant is holomorphic at $s=\infty$. Let

$$
Z(h)=\prod_{5\nmid m}(1-h_m)^{-1},\qquad
\gamma'_m=\frac{\zeta^{-m}\gamma_m}{1-h_m},\qquad
h'_m=\frac{\gamma'_m}{1-\zeta^{-m}}=\frac{h_m}{h_m-1}.
\tag{6}
$$

Then every fixed exterior coefficient has the exact ordinary Gaussian formula

$$
\boxed{E_N(\gamma)=Z(h)\,Q_N(\zeta^{-1};\gamma').}
\tag{7}
$$

Here $Q_N$ is the interior normalized rank coefficient of fermion-root.md, with scalar root $\zeta^{-1}$ and the transformed coupling. In particular $E_0=Z(h)$, recovering the known boundary value. Both $Z(h)$ and the transformed geometric coupling sequence are well defined: (4), geometric decay, and the finitely many remaining low modes imply $\inf_m\operatorname{Re}(1-h_m)>0$.

To prove (7), apply (1) before extracting $u^N$. The prefactor is $\exp[\sum_mh_m|\xi_m|^2]$. For finitely many modes, angular Gaussian integration retains equal powers of $\xi_m$ and $\overline{\xi_m}$ separately, while

$$
\int_0^\infty e^{-(1-h_m)x}x^k\,dx
=\frac{k!}{(1-h_m)^{k+1}}
$$

changes the primed covariance from $\zeta^{-m}\gamma_m/m$ to $\gamma'_m/m$ and contributes the factor $(1-h_m)^{-1}$. This argument applies to the entire fixed-rank sample coefficient: the sample cycle estimate in fermion-root.md bounds it, for each fixed $N$, by an exponential linear in an annulus norm of the field. Its absolute power series is bounded by the same type of estimate after replacing field coefficients by their absolute values. The positive quadratic decay $\operatorname{Re}(1-h_m)>0$ therefore justifies the integration and the complex covariance rescaling.

For infinitely many modes, choose $1<R_1<R$ and use the norm $\sum_mR_1^m\sqrt{|\gamma_m|/m}|\xi_m|$. This norm has finite exponential moments of every fixed order under both the original and tilted absolute Gaussian measures. Geometric decay and the uniform positive lower bound on $\operatorname{Re}(1-h_m)$ give a common integrable bound, so finite-mode truncation proves (7) by dominated convergence. No Gaussian expectation of the entire grand-rank function, and no interchange of that expectation with an infinite rank sum, is needed.

## Physical exchange

At the benchmark let

$$
r=e^{-\pi/\sqrt{15}},\qquad
p=re^{\pi i/5},\qquad z=re^{-3\pi i/5},\qquad
h_m=1-\frac{(1-z^m)^2}{(1-p^m)^2}.
$$

The resonant values vanish. The interval estimates in root-lower.md establish (4), and the inversion gives

$$
\boxed{
h'_m=1-\frac{(1-p^m)^2}{(1-z^m)^2},\qquad
Z(h)=\left[\frac{(p;p)_\infty}{(z;z)_\infty}\right]^2.}
\tag{8}
$$

Thus the transformation exchanges $p,z$ and reverses the scalar root. It preserves the balancing equation: $\zeta z^2=p^2$ becomes $\zeta^{-1}p^2=z^2$.

The transformed first coupling is approximately

$$
\gamma'_1=0.9799532296-0.7010533494i.
$$

The exact phase-sensitive estimate of [root-gaussian-entropy.md](root-gaussian-entropy.md), whose proof is unchanged at the conjugate scalar root, implies

$$
\limsup_{N\to\infty}\frac1{N^2}\log(1+|E_N(\gamma)|)
\le\sum_{5\nmid m}\frac{(\operatorname{Re}\gamma'_m)_+}{m}.
\tag{9}
$$

Ordinary numerical evaluation of the sum gives approximately $1.32527324993$; this decimal is not an interval certificate. Its exact symbolic expression in (9) is the proved upper. The value is smaller than the original interior majorant $3.531896315$, but the two bounds apply to different coefficient sequences: (9) gives no bound on the original interior $Q_N(\zeta;\gamma)$. The transformed first coupling still has positive real part, so the zero-rate region does not apply.

## One-mode reflection

For one mode write $w=ab$. Entire dependence and common gauge rotation reduce the sample function to $F_\zeta(s,w)$, and (1) becomes

$$
F_\zeta(s,w)=e^{w/(1-\zeta)}F_{\zeta^{-1}}(s^{-1},w/\zeta).
\tag{10}
$$

Coefficient conjugation gives $\overline{F_\zeta(s,w)}=F_{\zeta^{-1}}(\overline s,\overline w)$. Hence, on $|s|=1$ away from the vacuum singularities and on the field ray $w/\zeta=\overline w$, equivalently $\arg w=-\pi/5$ modulo $\pi$,

$$
F_\zeta(s,w)=e^{w/(1-\zeta)}\overline{F_\zeta(s,w)}.
\tag{11}
$$

The exponent is purely imaginary on this ray, so $e^{-w/[2(1-\zeta)]}F_\zeta(s,w)$ is real. Its sign is not controlled. For the physical first coupling, the required Gaussian radial rotation is approximately $-0.23659$ radians and is within the exact allowable sector of root-gaussian-entropy.md. Equation (11) nevertheless does not control the rank integral: the unit circle passes through all five possible vacuum singularities, and the real boundary value can change sign. It also does not constitute a reflection statement for the complete higher-mode physical measure.

The inversion therefore supplies an exact signed connection and a new exterior coefficient representation. A uniform connection through the rank contour near the vacuum singularities, or a direct signed estimate on the finite-$\beta$ macroscopic field annulus, remains necessary for the target lower bound.
