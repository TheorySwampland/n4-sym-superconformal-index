# Hall two-cell source

The complete two-cell Hopf source on the Hall axis has a joint coefficient bound of order $\mathcal Z(H)/(1-H)$, including every fugacity coefficient and complex $h,u$. The proof first sums the Hall–Littlewood extension terms, then reindexes one thermal current. Every fugacity coefficient of degree at least two consequently has a bounded expression in nonnegative powers of $u$; the first coefficient has an explicit thermal formula. This closes the source estimate at degree two, not at arbitrary source degree. The derivation has not undergone independent review.

## Operator and norm

Set the original tangential parameter $q=0$, put $t=u^{-1}$, and work in the ordinary Hall–Littlewood frame:

$$
R_\xi P_\lambda(X;0,t)=r_{\ell(\lambda)}P_\lambda(X;0,t),\qquad
r_L=(\xi;u)_L,\qquad r_\infty=(\xi;u)_\infty.
$$

The power-sum diagonal conjugation from the modified frame commutes with every plethystic activity operator, so the hook trace is unchanged. Write $m_{a,b}$ and $\Delta_{a,b}$ for multiplication and the bidegree-$(a,b)$ component of the ordinary symmetric-function coproduct. For a degree-preserving operator $R$, define

$$
\begin{aligned}
A_n(h;R)&=\sum_{d\geq0}h^d\operatorname{Tr}_{\Lambda_d}
\bigl(\Delta_{d,n}R_{d+n}m_{d,n}\bigr),\\
C_n(h;R)&=\sum_{d\geq0}h^d\operatorname{Tr}_{\Lambda_d}
\bigl((R_d\otimes I)\Delta_{d,n}m_{d,n}\bigr),\\
E_n(h;R)&=A_n(h;R)-C_n(h;R),\qquad
\mathfrak E_n=E_n(h;R_\xi/r_\infty).
\end{aligned}
\tag{1}
$$

These definitions are algebraic and do not select a scalar product. Hall–Littlewood orthogonality will compute the trace; the final operator estimate uses the ordinary positive Hall norm. In degree two, the ordered basis $(p_2,p_1^2)$ is orthogonal with both squared norms equal to $2$. Its matrix therefore remains unchanged upon passage to the orthonormal basis $(p_2,p_1^2)/\sqrt2$, and the sum of the absolute values of its four entries bounds its operator norm.

For a matrix series $M$, use the joint coefficient norm

$$
\|M\|^{\mathrm{ent}}_{\rho,H,U}
=\sum_{i,j}\sum_{N,d,a\geq0}
\rho^N H^d U^a
\left|[\xi^Nh^du^a]M_{ij}\right|,
\qquad 0\leq\rho,U<1,\quad 0<H<1.
\tag{2}
$$

Put $\delta=1-H$, $\mathcal Z(H)=(H;H)_\infty^{-1}$, and $K(U)=(U;U)_\infty^{-1}$. The result is

$$
\boxed{
\|\mathfrak E_2\|^{\mathrm{ent}}_{\rho,H,U}
\leq
\frac{(9+5U)\rho+60\rho^2K(U)/(1-\rho)}{(1-U)^2}
\frac{\mathcal Z(H)}{1-H}.
}
\tag{3}
$$

The raw source $E_2(h;R_\xi)$ satisfies the same bound multiplied by $(-\rho;U)_\infty$. Thus (3) controls the full coefficient norm in $h$, not only evaluation at real $h$.

For transfer to the original modified Ward frame, let $\mathcal T p_m=T_mp_m$ with $T_m=(1-u^{-m})^{-1}=-u^m/(1-u^m)$. Then $R^{\mathrm{mod}}=\mathcal T R^{\mathrm{ord}}\mathcal T^{-1}$. Since $\mathcal T$ is a Hopf algebra automorphism, the same conjugation holds for $A_n,C_n,E_n$ on $\Lambda_n$. In degree two the common factor $u^2$ cancels, and

$$
\frac{T_2}{T_1^2}=-\frac{1-u}{1+u},\qquad
\frac{T_1^2}{T_2}=-\frac{1+u}{1-u}.
$$

These multiply the upper-right and lower-left matrix entries, respectively. Each has Wiener norm $(1+U)/(1-U)$. Therefore the modified-frame version of (3) acquires at most this additional factor; the power of $1-H$ is unchanged. Equality of the hook traces does not assert equality of these operator norms.

## Thermal current

For a partition $\kappa$, write $m_j=m_j(\kappa)$, $m=m_1$, $n=m_2$, and $L=\ell(\kappa)$. Define

$$
J_\kappa(t)=\sum_{j\geq3}(1-t^{m_j+1})(1-t^{m_{j-1}}).
$$

For any function $f(L,m)$, the exact identity is

$$
\boxed{
(1-h)\sum_\kappa h^{|\kappa|}f(L,m)J_\kappa(t)
=(1-t)\sum_\kappa h^{|\kappa|}f(L,m)(1-t^n).
}
\tag{4}
$$

To prove it, call the $j$th summand $A_j$ and put
$B_j=(1-t^{m_j})(1-t^{m_{j-1}+1})$.
Moving one part of size $j-1$ to size $j$ increases $|\kappa|$ by one and preserves $L,m$. Reindexing therefore gives $\sum h^{|\kappa|}fB_j=h\sum h^{|\kappa|}fA_j$. The difference telescopes:

$$
\sum_{j\geq3}(A_j-B_j)
=(1-t)\sum_{j\geq3}(t^{m_j}-t^{m_{j-1}})
=(1-t)(1-t^n).
$$

Each fixed coefficient of $h$ involves finitely many partitions and currents, so this proof is formal and does not require absolute convergence of separate Laurent terms in $u$.

## Extension sum

Let $\alpha=1-t$, $\beta=1-t^2$, and $a_j=1-t^j$. Use the degree-two Hall–Littlewood basis

$$
x=P_{(2)}=\frac{(1+t)p_2+(1-t)p_1^2}{2},
\qquad y=P_{(1,1)}=\frac{p_1^2-p_2}{2}.
$$

Write $\Delta_jr_L=r_{L+j}-r_L$. The source bilinear form in the Macdonald metric has entries

$$
\begin{aligned}
\langle E_2x,x\rangle_{0,t}
&=\sum_\kappa h^{|\kappa|}\frac{\Delta_1r_L}{\alpha^2}
\bigl(a_{n+1}+a_{m+1}J_\kappa\bigr),\\
\langle E_2x,y\rangle_{0,t}
&=\sum_\kappa h^{|\kappa|}\frac{\Delta_1r_L}{\alpha^3}
\bigl(a_ma_{n+1}+a_{m+1}J_\kappa\bigr),\\
\langle E_2y,y\rangle_{0,t}
&=\sum_\kappa h^{|\kappa|}
\left[
\frac{\Delta_1r_L}{\alpha^4}
\bigl(a_m^2a_{n+1}+a_{m+1}J_\kappa\bigr)
+\frac{\Delta_2r_L\,a_{m+1}a_{m+2}}{\alpha^2\beta^2}
\right].
\end{aligned}
\tag{5}
$$

Here and in (5), $E_2$ is the raw source for $R_\xi$. For completeness, multiplication by $x=q_2/(1-t)$ adds a horizontal two-strip; multiplication by $y=e_2$ adds a vertical two-strip. A length-changing horizontal strip either adds a part $2$, or adds a part $1$ and moves one part $j-1$ to $j$, with $j\geq3$. A vertical strip additionally permits two new parts $1$. The respective products of the two Pieri coefficients and the norm ratio $b_\kappa(0,t)/b_\lambda(0,t)$ give exactly (5). In the mixed term, adding a part $2$ has the extra factor $a_m/\alpha$; in the vertical-square term it has $(a_m/\alpha)^2$. Two new parts $1$ give $a_{m+1}a_{m+2}/(\alpha^2\beta^2)$. Thus all extensions, including the two possible increases in length, remain combined.

Apply (4) to each occurrence of $a_{m+1}J_\kappa$. Passing from $(x,y)$ to $(p_2,p_1^2)$ cancels the current completely in the $p_2,p_2$ and mixed entries. Only the $p_1^2,p_1^2$ entry retains one factor $(1-h)^{-1}$. The conversion from bilinear entries to operator entries uses

$$
\langle p_2,p_2\rangle_{0,t}=\frac2\beta,
\qquad
\langle p_1^2,p_1^2\rangle_{0,t}=\frac2{\alpha^2}.
$$

## Fugacity coefficient of degree at least two

The complete normalization has the expansion

$$
\frac{r_L}{r_\infty}
=\frac1{(\xi u^L;u)_\infty}
=\sum_{N\geq0}\frac{\xi^Nu^{NL}}{(u;u)_N}.
\tag{6}
$$

Consequently, the coefficient of $\Delta_jr_L/r_\infty$ is $u^{NL}(u^{Nj}-1)/(u;u)_N$. Fix $N\geq2$ and, for each $\kappa$, set

$$
\begin{gathered}
D=1-u,\quad S=1+u,\quad s=u^N,\quad
B=1-u^{n+1},\quad
C=(1-u^{m+1})(1-u^{m+2}),\\
V=2u^{m+1}-S,\qquad
e=NL-2m-n-1,\\
P_0=S^2B-(1+s)u^nC,\qquad
P_1=SVB+(1+s)u^nC,\qquad
P_2=-V^2B+(1+s)u^nC,\qquad Q_i=u^eP_i.
\end{gathered}
\tag{7}
$$

Equations (4)–(6) give the complete matrix in the ordered basis $(p_2,p_1^2)$:

$$
\boxed{
[\xi^N]\mathfrak E_2
=\sum_\kappa\frac{h^{|\kappa|}}{(u;u)_{N-1}}
\begin{pmatrix}
-\dfrac{Q_0}{2DS}&\dfrac{Q_1}{2D^2}\\[6pt]
-\dfrac{Q_1}{2DS}&
-\dfrac{Q_2}{2D^2}
+\dfrac{2u^{NL-m-n}(1-u^{m+1})(1-u^n)}{D(1-h)}
\end{pmatrix}.
}
\tag{8}
$$

This is a representation of the thermally summed source after (4), rather than a claim about each original fixed-$\kappa$ summand.

All powers in (8) are physical powers of $u$. Indeed, putting $R=L-m-n\geq0$ gives

$$
e=(N-2)m+(N-1)n+NR-1\geq-1.
$$

If $e=-1$, then $n=R=0$, and every $P_i$ has zero constant term. Thus $Q_i$ is polynomial also in this case. Uniformly in $\kappa,N$, its absolute coefficient sum at $u=1$ satisfies

$$
\|Q_0\|_1\leq16,\qquad
\|Q_1\|_1\leq24,\qquad
\|Q_2\|_1\leq40.
\tag{9}
$$

These bounds follow directly from (7): the coefficient sums of $S,V,B,C,1+s$ are at most $2,4,2,4,2$, respectively. Multiplication by a monomial, or division by $u$ when the constant coefficient vanishes, does not change the absolute coefficient sum. The current term also has a nonnegative exponent, since $NL-m-n\geq0$.

The four local entries in (8) therefore have total coefficient norm at most $52K(U)/(1-U)^2$ for each $\kappa,N$. The remaining current term costs at most $8K(U)/((1-U)(1-H))$. Summing $H^{|\kappa|}$ and then $\rho^N$, $N\geq2$, proves

$$
\boxed{
\left\|\sum_{N\geq2}\xi^N[\xi^N]\mathfrak E_2\right\|^{\mathrm{ent}}_{\rho,H,U}
\leq
\frac{60\rho^2K(U)}{(1-\rho)(1-U)^2}
\frac{\mathcal Z(H)}{1-H}.
}
\tag{10}
$$

No individual Hall–Littlewood projector or fixed-length boundary was bounded before the extension sum.

## First fugacity coefficient

In the ordinary Hall–Littlewood frame, the zero mode with eigenvalue $u^{\ell(\lambda)}$ is

$$
D_0^{\mathrm{ord}}f[X]
=\operatorname{CT}_w\Omega[(1-u)wX]f[X-1/w].
\tag{11}
$$

The alphabets $1-u$ and $-1/w$ in (11) are plethystic. For example, the latter shifts $p_m[X]$ by $-w^{-m}$. Equation (11) follows from the usual modified zero mode by the power-sum diagonal conjugation and a rescaling of $w$. From (6),

$$
[\xi](R_\xi/r_\infty)=\frac{D_0^{\mathrm{ord}}}{1-u},\qquad
\mathcal Z_u^+(h):=\sum_\lambda h^{|\lambda|}u^{\ell(\lambda)}
=\prod_{r\geq1}(1-uh^r)^{-1}.
$$

For a direct source calculation, use the ordinary Hall creation and translation operators $P_B=\Omega[XB]$ and $T_Af[X]=f[X+A]$. Thermal oscillator tracing and normal ordering give the source kernel

$$
\mathcal Z_u^+(h)\Omega\!\left[\frac{AB}{1-h}\right]
\sum_{r\geq1}(1-h^r)
h_r\!\left[\frac{(1-u)A}{1-h}\right]
h_r\!\left[\frac{-B}{1-h}\right].
\tag{12}
$$

Extracting source bidegree $(2,2)$ and dividing by $1-u$ gives

$$
\boxed{
[\xi]\mathfrak E_2
=\mathcal Z_u^+(h)
\begin{pmatrix}
-\dfrac{1+u}{2(1-h^2)}&\dfrac{1+u}{2(1-h)^2}\\[6pt]
-\dfrac{1-u}{2(1-h)^2}&
\dfrac{(1-u)(1+h)}{2(1-h)^3}-\dfrac2{(1-h)^2}
\end{pmatrix}.
}
\tag{13}
$$

The first two factors of the vacuum ratio suffice to absorb the extra thermal denominators:

$$
\frac{\mathcal Z_U^+(H)}{\mathcal Z(H)}
=\prod_{r\geq1}\frac{1-H^r}{1-UH^r}
\leq\frac{(1-H)(1-H^2)}{(1-UH)(1-UH^2)}
\leq\frac{2(1-H)^2}{(1-U)^2}.
\tag{14}
$$

All scalar majorants here have nonnegative coefficients. Taking the entry norm in (13), then using (14), proves

$$
\|\xi[\xi]\mathfrak E_2\|^{\mathrm{ent}}_{\rho,H,U}
\leq\frac{(9+5U)\rho}{(1-U)^2}\frac{\mathcal Z(H)}{1-H}.
\tag{15}
$$

The zeroth fugacity coefficient of the source vanishes. Equations (10) and (15) prove (3).

## Recursion consequence

For $\mathcal L_{n,k}(T)=m_{n-k,k}(I\otimes T)\Delta_{n-k,k}$, Hopf normal ordering and graded trace cyclicity give

$$
(1-h^n)A_n(h;R)
=E_n(h;R)+\sum_{k<n}h^k\mathcal L_{n,k}(A_k(h;R)).
\tag{16}
$$

In the ordinary Hall norm, $\|\mathcal L_{n,k}(T)\|\leq\binom nk\|T\|$. The one-cell source has the exact expression

$$
\mathfrak E_1
=-\xi\sum_\kappa h^{|\kappa|}
\frac{u^{L-m_1}(1-u^{m_1+1})}{(1-u)(\xi u^L;u)_\infty},
$$

and hence joint coefficient norm at most $\rho\mathcal Z(H)/((1-U)(\rho;U)_\infty)$. Also $\|A_0(h;R_\xi/r_\infty)\|\leq\mathcal Z(H)/(\rho;U)_\infty$. Substituting these estimates and (3) into (16) gives a full joint coefficient bound

$$
\|A_2(h;R_\xi/r_\infty)\|_{\rho,H,U}
\leq C(\rho,U)\frac{\mathcal Z(H)}{(1-H)^2}.
$$

The mechanism needed for a higher-degree extension is now explicit: sum the full extension polynomial before estimating it, convert thermal currents into boundary terms, and treat the finitely many fugacity degrees below the source degree separately. This note proves that mechanism through degree two. It does not establish an exponential bound in arbitrary source degree.
