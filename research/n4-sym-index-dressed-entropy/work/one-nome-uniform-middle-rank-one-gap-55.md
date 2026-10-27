# Uniform middle-height rank-one gap

Date: 2026-10-27. Batch 55, baseline `ba62baa`. The exploration entry and the current batch-54 profile were reread. The same fixed rational vector used by the outer support proof now gives the complete bound

$$
\boxed{
H(it)-6uu^*\le0.890015977188574\,I<\frac9{10}I,
\qquad \frac{43}{100}\le Y\le\frac{49}{100},
\quad t=\frac{Y}{\sqrt{1+Y^2}+1}.
}
\tag{1}
$$

Thus $A_d=I-H(d)+6uu^*$ has a uniform gap at least $1/10$ throughout this whole reference-height interval. It covers the actual current profile $\psi_{54}$ for every $r\ge9/20$, including its new joining annulus. Every physical source and every moment mode is retained, including mode one. Six whole-height interval matrix certificates prove (1); the result is not an extrapolation from point eigenvalues.

The [new outward script](one_nome_middle_rank_one_certificate_55.py) and [complete certificate data](one_nome_middle_rank_one_certificate_55.json) completed in about 0.60 seconds with one computation thread. A separate [reference-data module](one_nome_reference_physical_data_55.py) now exposes the full physical scalar, linear source, and finite operator block for positive-moment calculations, with their complete tails. The numerical gap and data interface do not themselves assert a negative center-support rate or close the remaining middle integral.

## Complete physical operator

Use the unchanged physical parameters

$$
p=e^{-13/170-5\pi i/102},\qquad q=p^{50},\qquad \xi=ie^{-13/10},
$$

and decompose

$$
f_m=-\frac{p^m}{1-p^m}+g_m,
\qquad
g_m=\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}-\frac{q^m}{1-q^m}.
\tag{2}
$$

The complete normalized quadratic operator at $d=it$ is

$$
H(d)=\operatorname{Re}V_p(d)+H_{\rm rem}(d),
\qquad
H_{\rm rem}(d)=\operatorname{Re}\sum_{m\ge1}\frac{g_m}{m}v_m(d)v_m(d)^T,
\tag{3}
$$

where $v_m(d)_k=\sqrt{k}[w^k]M_d(w)^m$. The real part is the entrywise real part of a complex symmetric matrix, and equals its Hermitian part.

Retain the exact rational direction

$$
10^8u=(99448633,2154414,-10207616,901492,554717,
-109245,-11785,4823,-590,209,7,-46,11,2,-2,0,\ldots).
\tag{4}
$$

The [complete vector inequality](one-nome-chiral-rank-one-certificate-51.md) remains

$$
\operatorname{Re}V_p(d)\le\frac12I
\tag{5}
$$

at every height in (1), because the same nested-circle condition holds for every $Y\le49/100$. Hence it suffices to give a uniform bound below $2I/5$ for $H_{\rm rem}-6uu^*$.

## Positive imaginary-reference coefficient

The [imaginary-reference data identity](one-nome-imaginary-reference-data-55.md) writes

$$
C_{mk}(it)=i^{m-k}P_{mk}(t),
\qquad
P_{mk}(t)=[z^k]\left(\frac{z+t}{1-tz}\right)^m.
\tag{6}
$$

Every coefficient of the polynomial $P_{mk}(t)$ is nonnegative. The exact recurrence is

$$
\boxed{
P_{m0}=t^m,\qquad
P_{mk}=tP_{m,k-1}+P_{m-1,k-1}+tP_{m-1,k},
}
\tag{7}
$$

with $P_{00}=1$ and $P_{0k}=0$ for $k>0$. It follows by multiplying the generating function by $1-tz$. The recurrence uses only positive addition and multiplication. In particular,

$$
P_{mk}([t_-,t_+])=[P_{mk}(t_-),P_{mk}(t_+)].
\tag{8}
$$

The code evaluates both endpoints with 256-bit Arb arithmetic and takes their outward union. Multiplication by the fixed phase in (6) gives an enclosure for every coefficient throughout the whole height patch. This avoids the cancellation and division occurring in the earlier complex recurrence.

For $J=64$ and source cutoff $L=100$, form the complete retained block

$$
H_{J,L}(Y)=\operatorname{Re}P_J
\left(\sum_{m=1}^{L}\frac{g_m}{m}v_m(it)v_m(it)^T\right)P_J.
\tag{9}
$$

The interval matrix encloses (9) simultaneously for every height in the patch. Interval $LDL^T$ elimination proves

$$
\boxed{
\frac{39}{100}I-H_{J,L}(Y)+6uu^*\succ0
}
\tag{10}
$$

on each accepted patch. Every pivot has a strictly positive lower bound. No floating-point eigensolver or fitted radial derivative is used.

## Uniform complete tail

Set $Y_+=49/100$, $t_+=Y_+/(\sqrt{1+Y_+^2}+1)$, $A_+=\sqrt{1+Y_+^2}$, and $B_+=A_++Y_+$. The exact Dirichlet norm of the nonconstant part of the $m$th power of a disk map is

$$
\nu_m(y,A)^2=m^2\sum_{j=0}^{m-1}\binom{m-1}{j}^{\!2}
\frac{y^{2(m-1-j)}A^{2j+2}}{j+1}.
\tag{11}
$$

Every term increases with $y,A$. All complete tails may therefore be evaluated once at the upper height, covering the full interval in (1).

For the omitted source orders, use

$$
|g_m|\le
\frac{3(|\xi|^m+|\xi|^{2m})}{(1-|p|^{L+1})(1-|q|^{L+1})}
+\frac{|q|^m}{1-|q|^{L+1}},\qquad m>L.
\tag{12}
$$

The bound $\nu_m(Y_+,A_+)\le mA_+B_+^{m-1}$ and the exact geometric first moment give a complete operator source tail less than

$$
\varepsilon_{\rm source}<1.274511016635\times10^{-13}.
\tag{13}
$$

For every omitted output mode, choose the coefficient contour radius $R=5/4$. The image of $R\mathbb D$ under $M_{it_+}$ has center modulus and radius

$$
Y_R=\frac{t_+(1+R^2)}{1-R^2t_+^2},\qquad
A_R=\frac{R(1+t_+^2)}{1-R^2t_+^2},\qquad B_R=Y_R+A_R.
\tag{14}
$$

The weighted Dirichlet estimate gives

$$
\|(I-P_J)v_m(it)\|\le R^{-J-1}\nu_m(Y_R,A_R),
$$

and therefore, including every source order,

$$
\begin{aligned}
\|H_{\rm rem}-P_JH_{\rm rem}P_J\|
&\le2R^{-J-1}\sum_{m\ge1}\frac{|g_m|}{m}
\nu_m(Y_+,A_+)\nu_m(Y_R,A_R)\\
&<1.597718844608\times10^{-5}=:\varepsilon_{\rm mode}^{\sharp}.
\end{aligned}
\tag{15}
$$

The first 100 terms use (11). Their remainder uses (12) and the convergent mixed ratio

$$
|\xi|B_+B_R<0.911853364153<1.
\tag{16}
$$

Consequently the retained finite block differs from the full remainder operator by at most $\varepsilon_{\rm source}+\varepsilon_{\rm mode}^{\sharp}$. The two errors have different roles: (13) restores the physical sources omitted inside the finite block, while (15) restores every output mode. Neither is inferred from a finite principal spectrum.

## A complete finite height cover

The accepted exact intervals and smallest certified pivot lower bounds are:

| Height interval | Smallest pivot lower bound |
| --- | ---: |
| $[43/100,89/200]$ | $0.1562633520792652$ |
| $[89/200,23/50]$ | $0.1290336235434126$ |
| $[23/50,187/400]$ | $0.15034904671533317$ |
| $[187/400,19/40]$ | $0.1369832833217697$ |
| $[19/40,193/400]$ | $0.12238427558664564$ |
| $[193/400,49/100]$ | $0.10632267203097981$ |

Their exact rational endpoints form a gap-free cover of $[43/100,49/100]$. The saved JSON contains all 64 pivot enclosures for every patch, and the script checks exact endpoint adjacency. Broader parent boxes that did not produce positive interval pivots were subdivided; those enclosure failures are not physical eigenvalue assertions.

Combining (5), (10), and the complete tails proves

$$
H(it)-6uu^*
\le\left(\frac12+\frac{39}{100}
+\varepsilon_{\rm source}+\varepsilon_{\rm mode}^{\sharp}\right)I
<0.890015977188574\,I,
$$

which is (1). The exact vector (4) has support through mode 15, so the finite compression does not omit any part of the subtracted rank-one operator.

## Actual middle profile

The current [earlier-plateau profile](one-nome-earlier-plateau-profile-54.md) agrees with $\psi_{45}$ from $r=0.45$ through $r=0.71$, joins smoothly to the fixed height $Y_0$ on $[0.71,0.75]$, and stays on that height thereafter. The old height is increasing and satisfies

$$
Y_{45}(9/20)\in
[0.43062806319809555,0.43062806319809566]
\subset(43/100,49/100).
\tag{17}
$$

Throughout the join, the actual phase lies between the old phase and the flat phase. Both have heights in the interval certified by (1). The same is true of the plateau. Thus every actual center with $r\ge9/20$ has the full reference gap (1).

For $c=M_a(it)$, the real Dirichlet unitary gives

$$
H(c)-6(U_au)(U_au)^*=U_a(H(it)-6uu^*)U_a^*\le\frac9{10}I.
\tag{18}
$$

This is an exact complete operator statement. It retains the original first-mode constraint after transport. It does not assert that analytic prefactors remain uniformly bounded as $a\to1$; compact middle intervals have the needed uniformity, while the outer proof already treats its endpoint separately.

## Stable physical data for a positive-moment trial

The [data module](one_nome_reference_physical_data_55.py) exposes four functions:

```python
reference_physical_data(height, order=24, p_cutoff=220,
                        source_cutoff=100, precision_bits=256)
reference_physical_blocks(height, order=24, p_cutoff=220,
                          source_cutoff=100, precision_bits=256)
support_basis(height_ball, order=24, p_cutoff=220,
              source_cutoff=100, precision_bits=256)
support_t_derivative(height_ball, order=24, p_cutoff=220,
                     source_cutoff=100, precision_bits=256)
```

The first returns serializable finite proposals for the full-mode block $H(d)$, $\tau(d)$, $\operatorname{Re}S(d)$, the rational direction $u$, and $A=I-H+6uu^*$. It records separate arithmetic input bounds for $H,A,u,\tau,S$ and complete physical source tails. The second returns Arb objects, the exact retained factor parameters, nonvector source coefficients, and analytic output-column data for a complete support certificate. Orders 24, 40, or 48 use the same formulas; mode one is included in every case.

The third returns `(block, analytic_jet)`, where the callable evaluates the retained analytic support basis on a whole angular interval and a whole input height interval. Its three rows contain the actual derivatives of orders zero, one, and two of

$$
\left(w,\ h_\tau(w),\ h_u(w),\
\left\{\Phi_k(w)-\frac{w^k}{\sqrt{k}}\right\}_{k=1}^{J}\right).
$$

There is no first-harmonic subtraction. The second derivative is not divided by $2!$, so the ordinary angular Taylor enclosure retains its factor $1/2$. The full $f_m$ series supplies the linear source. Each retained vector-column power difference is evaluated with its physical $p^n$ factor explicit. Coefficient-conjugate averaging is performed before contraction with a complex trial vector. The [circle-jet identity](one-nome-imaginary-reference-circle-jet-55.md) records the corresponding analytic formulas.

The convergent nonvector-source power uses binary integer powers directly: its value is $M^m-d^m$, first angular derivative is $mM^{m-1}M'$, and second derivative is $m(m-1)M^{m-2}(M')^2+mM^{m-1}M''$. This avoids a 100-step complex interval dependency chain. For a nested vector column, write $T^k-q^k=(T-q)R_k(T,q)$ and keep the explicit $p^n$ factor in $T-q$. The divided power is evaluated by cached doubling, $R_{2m}=R_m(T^m+q^m)$ and $R_{2m+1}=TR_{2m}+q^{2m}$, starting from $R_1=1$. Its angular derivatives use the closed power formulas and retain the same physical factor through $T'$ and $T''$. These implementation changes do not alter the API or any omitted-source value tail. The nonvector change passed a fresh 243-component whole-height containment check; the factored doubling additionally passed 162 component checks at an interior angle and at $\pi$.

The callable evaluates the retained head only. The complete scalar, operator, linear-function, and column value tails in `block['tails']` must be added by the caller; angular derivative tails of omitted physical sources are not asserted. Separate `nonvector_column_function_norm` and `vector_column_function_sup_circle` fields allow the nonvector error to be contracted with the Euclidean trial norm instead of the sum of its component moduli. A fresh interval API check on $Y\in[0.4657,0.489]$ enclosed all 243 returned value/derivative components at three contained heights. This was an implementation check, not a completed circle-support or radial-cover certificate.

The fourth function is independent of `support_basis` and returns `(data, derivative)` for first derivatives in $t=\operatorname{Im}d$, where $Y=2t/(1-t^2)$. The data keys `kernel_t_complex` and `scalar_t_complex` contain the retained complex $J\times J$ kernel derivative and scalar derivative. The callable returns `(tau_t, H_t_columns)` on a whole angular interval and the supplied whole height interval. Its columns include all output modes. For a fixed trial vector and multiplier, the scalar derivative and contracted support derivative can therefore be combined before taking an interval absolute value. This preserves cancellation in a parameter Taylor enclosure. The original complete physical value tails are added once after that enclosure; no derivative tail is needed or asserted because the differentiated physical families are exactly the retained ones.

Let $G_{j-1,j}=\sqrt{j(j-1)}$ and $G_{j+1,j}=-\sqrt{j(j+1)}$. The complex retained kernel obeys $K_t=i[G,K]/(1+t^2)$, with $H_t=\operatorname{Re}K_t$. A finite $J\times J$ derivative requires the adjacent row and column through $J+1$: if $v_i=K_{i,J+1}$, then

$$
(K_J)_t=\frac{i}{1+t^2}\left([G_J,K_J]
+\sqrt{J(J+1)}(e_Jv^T+ve_J^T)\right).
$$

The implementation includes these boundary terms. The [combined height Taylor note](one-nome-combined-height-taylor-55.md) records the full implication, exact scalar and source derivatives, and the independent centering-parameter enclosure. For the raw analytic column $F_j(w)=\sum_kK_{kj}w^k/\sqrt{k}$, it uses

$$
(F_j)_t=\frac{i}{1+t^2}\left((1-w^2)\partial_wF_j-K_{1j}
-\sqrt{j(j-1)}F_{j-1}+\sqrt{j(j+1)}F_{j+1}\right),
\qquad F_0=0.
$$

The conjugate physical branch has the opposite factor $i$, and averaging the two branches at the same $w$ produces coefficient-real $H_t$ columns. Each retained nested $p$ factor and each retained nonvector source satisfies this identity separately. An independent analytic sign audit passed. At $Y=0.47$, full-cutoff order-24 symmetric finite differences with step $10^{-12}$ in $t$ agreed with the scalar, kernel, source-function, and column derivatives to less than $4\times10^{-23}$ at angles $0.7$ and $1.53$. A separate whole-height/angle endpoint containment check passed for 1,202 derivative components. These are implementation checks, not additional center-suppression certificates.

The reference scalar and linear source admit the original full $f_m$ series:

$$
S(d)=\log(1-d^2)+\sum_{m\ge1}\frac{f_md^{2m}}m,
$$
$$
\sum_{k\ge1}\frac{\ell_k(d)w^k}{\sqrt{k}}
=-\log(1+dw)
+\sum_{m\ge1}\frac{f_md^m}{m}\bigl(M_d(w)^m-d^m\bigr),
\qquad \tau_k(d)=\operatorname{Re}\ell_k(d).
\tag{19}
$$

At the imaginary reference, $|d|B_+<0.374$, so these complete source series converge absolutely with small geometric tails. The quadratic $p$ family is instead evaluated through its complete nested factor representation. No divergent original quadratic Fourier series is used.

At this reference, the auxiliary decomposition has exactly

$$
B=0,\qquad
\sigma_\zeta=\operatorname{Re}S(d)-|\zeta|^2,
\qquad b_\zeta=\tau(d)+\sqrt6\,\zeta u.
\tag{20}
$$

The actual probability measure still obeys the rational centering condition $\int M_{-a}\,d\nu=0$; it is not replaced by a centered reference first moment. The [exact moment-body parametrization](one-nome-rational-center-moment-body-54.md) and its subsequent conditioning interface can impose that constraint in the positive-moment optimization.

The [sample data at $Y=47/100$, order 24](one_nome_reference_physical_data_55_y47d100_j24.json) were generated successfully. The complete physical operator tail is below $7.59\times10^{-7}$, the linear-source Dirichlet tail below $6.64\times10^{-50}$, and the scalar tail below $1.36\times10^{-137}$. These are source-tail bounds, not an assertion that a finite principal block captures all output moments of a support function. The companion imaginary-reference note supplies the full analytic output-tail formulas for a finite moment trial.

Reproduce the new calculations with

```sh
uv run research/n4-sym-index-dressed-entropy/work/one_nome_middle_rank_one_certificate_55.py
uv run research/n4-sym-index-dressed-entropy/work/one_nome_reference_physical_data_55.py --height 47/100 --order 24
```

The completed uniform gap removes the former height restriction $Y\ge0.482$ from the fixed-direction positive-moment route. A full signed or positive support bound for the remaining middle contribution is still separate work. No center suppression rate or complete physical pressure conclusion follows from the spectral gap alone.
