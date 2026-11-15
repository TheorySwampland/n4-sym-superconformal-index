# Global Gaussian caloron branch difference

## Current status

The global contour reduction is complete for the specified leading Gaussian weighted-reference insertion. An explicit nonsingular contour reaches the physical comparison point $-z_b=(1-i)/2$. The moving center roots identify the inherited paired-divisor cycle as the only finite-modulus inside/outside collision on the prescribed arc. Its contribution was evaluated in [caloron-inserted-cycle.md](caloron-inserted-cycle.md).

The resumed [angular proof](caloron-angle-divisor.md) covers all four channels, and the [joint-corner estimate](caloron-joint-corner.md) assembles the full integrable size/center envelope. The [global cycle theorem](caloron-global-cycle.md) supplies the remaining passage, with a necessary correction to the originally proposed formula: an additional zero-size boundary term is retained. It is $O(\sqrt N)$ and cannot cancel the exponential paired period. This note fixes the reference convention and comparison geometry; the linked theorem gives the complete proof. No result extrapolates the Gaussian approximation to $\lambda_N=\sqrt N$.

## Specified reference germ

Remove the common classical fugacity $e^{-8\pi^2/g_{\rm YM}^2+i\theta_{\rm YM}}$ from the positive-charge, charged-ordering Gaussian coefficient. Let $\mathcal T_N(z;a_0,r,y)$ be the actual normalized Grassmann/Wick insertion, including its thermal partition subtraction, with $y=\pi^2\rho^2/\beta^2$. Set
\[
z_\star=\frac12,\qquad
\mathcal C(z)=\frac1{4\sin^2(\pi z)},\qquad
a=\frac{2\pi r}{\beta}.
\tag{1}
\]
The dimensionless free propagator $\mathcal C$ is used only in the infrared reference weight. Define
\[
\overline{\mathcal T}_N(z;a,y)
=\int_{\Gamma_z}\frac{da_0}{\beta}\,
\mathcal T_N(z;a_0,r,y),
\tag{2}
\]
where $\Gamma_z$ is the real period for real physical $z$, and is continued with the physical germ otherwise. The size-integrated reference is
\[
\begin{aligned}
\mathcal F_N(z)
={}&\frac5{9\sqrt\pi}
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}
\int_0^\infty dy\,b(y)W_N(y)
\int_0^\infty a^2da\,\Bigg[
\overline{\mathcal T}_N(z;a,y)\\
&\hspace{3cm}
-\frac{\mathcal C(z)^2}{\mathcal C(z_\star)^2}
\overline{\mathcal T}_N(z_\star;a,y)
\Bigg],
\end{aligned}
\tag{3}
\]
with
\[
W_N(y)=(1+2y)^{2N}e^{-4Ny},\qquad
b(y)=\frac{y^5e^{4\Delta B(y)}}{(1+y/2)^4(1+2y)^4},
\quad \Delta B(y)=B_a(\sqrt y)-B_p(\sqrt y).
\tag{4}
\]
The normalization follows from [caloron-residue-weight.md](caloron-residue-weight.md). At each fixed positive size the center subtraction converges by [caloron-infrared-difference.md](caloron-infrared-difference.md): both nonintegrable tails are proportional to $\mathcal C(z)^2$, and their remainder is $O(a^{-4})$. The joint-corner theorem now justifies the unrestricted size integral in (3).

The corrected exact identity for this specified Gaussian germ is
\[
\boxed{
\mathcal F_N^\gamma(z_b)
=\mathcal F_N(-z_b)+\mathcal V_{N,+-}^{\rm pair,0}(z_b)+\mathcal B_N(z_b).
}
\tag{5}
\]
The superscript $0$ removes the same fugacity from the evaluated paired-cycle period. The reference contributes no period because $\mathcal C(z)^2$ is single-valued and $\mathcal C(-z_b)^2=\mathcal C(z_b)^2$. The boundary differential formula for $\mathcal B_N$ is equation (11) of [caloron-global-cycle.md](caloron-global-cycle.md), which proves (5) and $|\mathcal B_N(z_b)|\leq C\sqrt N$. Its vanishing is not assumed.

## Physical comparison contour

Let
\[
\tau_s=\frac\beta2(1-is),\quad 0\leq s\leq1,\qquad
\Gamma_s:\ 0\longrightarrow\tau_s\longrightarrow\beta.
\tag{6}
\]
This broken line deforms the real period and has length at most $\sqrt2\beta$. For either insertion $t=0,\tau_s$, every point on its periodic graph and every image obey
\[
|\operatorname{Im}(t-a_0)|
\leq|\operatorname{Re}(t-a_0-n\beta)|.
\tag{7}
\]
Writing $u_n=\operatorname{Re}(t-a_0-n\beta)$ and $q_n=r^2+(t-a_0-n\beta)^2$ gives
\[
\operatorname{Re}q_n\geq r^2,\qquad
|q_n|\geq\frac12(r^2+u_n^2),\qquad
\operatorname{Re}\Pi
=1+\rho^2\operatorname{Re}\sum_nq_n^{-1}\geq1.
\tag{8}
\]
Thus no actual caloron pole crosses this homotopy at real positive size. Bare $q_n=0$ at the insertion vertices are removable core-coordinate singularities.

Near either vertex put $R=\rho^2$ and $S_{\rm reg}=\sum_{n\ne0}q_n^{-1}$. The regular denominator is
\[
d=q_0\Pi=R+q_0(1+RS_{\rm reg}).
\]
The nonzero-image remainder is bounded locally. Since $\operatorname{Re}q_0\geq0$, $|R+q_0|\geq(R+|q_0|)/\sqrt2$; consequently for sufficiently small core neighborhood and size,
\[
|d|\geq c(R+r^2+u^2),\qquad c>0.
\tag{9}
\]
The complex reference therefore has the same local ultraviolet powers as a real Euclidean reference, with rank-independent constants. Substitution into an undeformed real-center endpoint integral would not establish this result.

The infrared subtraction transfers as well: its divergent coefficients are independent of center time, $\int_{\Gamma_s}da_0=\beta$, and the uniform far-center remainder applies on this bounded complex contour. This contour creates no new fixed-size infrared ambiguity or rank factor.

## Moving root and relative cycle

Set
\[
C=\cosh a+\frac{2y}{a}\sinh a=\cosh\chi,\quad \chi\geq a,\qquad
w=e^{i\theta},\quad \theta=\frac{2\pi a_0}{\beta}-\pi z.
\tag{10}
\]
For $D_\pm=C-\cos(\theta\mp\pi z)$ the center roots are
\[
w_\pm^{\rm in}=e^{\pm i\pi z-\chi},\qquad
w_\pm^{\rm out}=e^{\pm i\pi z+\chi}.
\tag{11}
\]
At real physical $z$ the unit circle separates the indicated roots; those labels are transported with the germ. The only moving inside/outside collision compatible with the prescribed upper arc is
\[
w_-^{\rm in}=w_+^{\rm out},\qquad
z=\frac{i\chi}{\pi},\qquad C=\cos\pi z.
\tag{12}
\]
The opposite collision requires the lower half-plane. Nonzero integer thermal translates lie outside the arc. Collisions of the two inside roots require $z\in\mathbb Z$, also absent. The same-divisor collision $\chi=0$ is the fixed zero-size/origin boundary.

At fixed $a$, the change $y\mapsto C$ turns (12) into the moving size pole $C=c(z)=\cos\pi z$. It enters the positive range for $0\leq a\leq\operatorname{arcosh}c$. Transporting the relative boundary at $y=0$ gives
\[
a=v\operatorname{arcosh}c=-i\pi zv,\qquad 0\leq v\leq1.
\tag{13}
\]
At the endpoint this is exactly the actual paired cycle previously evaluated. Its sign is the inherited $-2\pi i$ size residue. Analytic numerators and higher pole multiplicities change the form, not the oriented crossing number.

Fixed $w=0$ or $w=\infty$ poles in an intermediate Laurent representation do not cross at finite moduli. The complete [angular classification](caloron-angle-divisor.md) proves that the only finite-angle poles in all four channels are the four caloron roots, with order at most $5-r_c$ at each insertion for $r_c$ cross contractions. The subtracted bracket is $O(w)$ at zero and $O(w^{-1})$ at infinity, so the center one-form has no additional endpoint pole. Apparent $\tau=\mp2ir+n\beta$ poles in completed formulas are removable.

For the mean-profile channels, explicit off-axis ADHM rows reduce every remaining contraction to finite cotangent/cosecant divided differences. The regular ADHM frame and normal convergence prove bare-image cancellation. This classification combines with the joint-corner estimate to permit the moduli limits. The zero-size relative face still contributes when higher-order poles meet it; this is the boundary term retained in (5).

## Reference bound

The normalized finite-degree Gaussian insertion has largest coefficient rank degree zero before the common measure, by the moment/color grading in the residue-weight note. Fixed-order moduli derivatives preserve those degrees. The common Gamma ratio is $O(\sqrt N)$.

For $y\geq0$ and $N\geq3$, $W_N\leq1$ and $W_N\leq W_3$. The determinant analysis gives
\[
\Delta B(y)=\frac y2+O(y^2)\quad(y\to0),\qquad
\Delta B(y)=\log y+\kappa_B+O(y^{-1})\quad(y\to\infty).
\tag{14}
\]
Thus $b(y)$ is comparable to $y^5$ near zero and to $y$ at infinity. The factor $W_3$ absorbs any fixed polynomial large-size envelope.

At bounded center, the regular patch gives a direct ultraviolet count. A term with $4k$ external spectator coordinates has restored size factor $y^{5+k}$. Near one insertion the other stays separated, and
\[
\int_{|x|<\varepsilon}\frac{d^4x}{(y+|x|^2)^p}
=
\begin{cases}
O(y^{2-p}),&p>2,\\
O(1+|\log y|),&p=2,\\
O(1),&p<2.
\end{cases}
\tag{15}
\]
Pole order five occurs only in the classical channel, where $k\geq1$; the one-contraction channel has order at most four and $k\geq0$. The worst bounded-center restored density is therefore $O(y^3)$, up to harmless logarithms. Estimate (9) transfers this count to the complex comparison. The size-integrability note gives the more detailed bounds.

The joint-corner theorem establishes an $N$-independent envelope for the entire weighted-reference center integral:
\[
\begin{aligned}
&\int_0^\infty a^2da\,
\left|
\overline{\mathcal T}_N(-z_b;a,y)
-\frac{\mathcal C(-z_b)^2}{\mathcal C(z_\star)^2}
\overline{\mathcal T}_N(z_\star;a,y)
\right|
\leq E(y),\\
&\hspace{1cm}
\int_0^\infty b(y)W_3(y)E(y)\,dy<\infty,
\end{aligned}
\tag{16}
\]
uniformly for $N\geq3$, with far-center domination uniform on bounded complex-time contour families. It implies
\[
|\mathcal F_N(-z_b)|\leq C\sqrt N.
\tag{17}
\]
The missing simultaneous corner at the earlier quota stop is now controlled by $E(y)\leq Cy^{-2}(1+|\log y|)$ at small $y$ and $E(y)\leq C(1+y)^{15}$ at large $y$. The small-size density is thus bounded by $Cy^3(1+|\log y|)$ and is integrable. The physical comparison bound (17) is established. Compact relative-boundary differentiation requires the additional analysis in the global cycle theorem.

## Gaussian conclusion and remaining transfer

The global cycle theorem proves (5) with the zero-size term included. The reference has no period, the only moving finite root collision contributes (13), and the other controlled moduli boundaries supply no extra period. Both (17) and $\mathcal B_N=O(\sqrt N)$ are polynomial and cannot cancel
\[
\mathcal V_{N,+-}^{\rm pair,0}(z_b)
=\mathcal D_*N^5e^{Nh_0}[1+O(N^{-1})],\qquad
\mathcal D_*\ne0,\quad
\operatorname{Re}h_0=3.666947407326\ldots.
\tag{18}
\]
The coefficient is explicit in the inserted-cycle note.

This establishes an asymptotic theorem for the specified **leading Gaussian weighted-reference coefficient**, subject to separate review. Restoring the action changes its rate to $N[\operatorname{Re}h_0-8\pi^2/\lambda]$. It does not provide a uniform remainder at increasing 't Hooft coupling, identify the screened correlator with the subtraction, or decide problem 117.

The remaining research task for this route is the screened, coupling-dependent thermal insertion and a controlled exact remainder. The known strong-coupling D-instanton potential changes the rank rate, so the completed Gaussian theorem cannot be extrapolated by substituting the target sequence.
