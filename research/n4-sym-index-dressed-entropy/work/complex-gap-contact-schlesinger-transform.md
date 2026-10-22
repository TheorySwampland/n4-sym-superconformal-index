# Elementary Schlesinger transform for the actual contact function

Date: 2026-10-22. The contact function of the actual marked all-nilpotent branch is an adjacent isomonodromic tau function. There is an explicit rational gauge at the two fixed poles \(0,1\), with no limiting argument in the residue eigenvalues, for which

$$
\boxed{\widehat\tau=C\,\tau_{\mathrm{iso}}\sqrt{-\Sigma'}=C\,\mathcal F,\qquad C\ne0.}
\tag{1}
$$

The rational gauge preserves the full marked monodromy tuple. Its auxiliary logarithmic extension has residue eigenvalues \(\{-1,0\}\) at \(0\), \(\{0,1\}\) at \(1\), and nilpotent residues at \(m,\infty\). The resonant logarithmic terms are retained explicitly below. A further scalar gauge restores trace zero and changes the monodromy signs at \(0,1\).

The multiplier in (1) is precisely the one-dimensional characteristic determinant in the primary-source elementary Schlesinger formula. This identifies the required insertion in a Fredholm realization. No positive kernel, explicit bordered minor for the generic hypergeometric block operator, or contact exclusion is established here. The derivation awaits independent review.

## Fixed marked branch

Use the actual connection, sigma function, and marking in [the Painlevé contact construction](complex-gap-actual-pvi-contact.md). The finite monodromy tuple has

$$
\operatorname{tr}(M_0M_1)=3,\qquad
\operatorname{tr}(M_0M_m)=3,\qquad
\operatorname{tr}(M_1M_m)=1,
\tag{2}
$$

and all four local monodromies are nonidentity unipotents. The lower-lip anchor and its prescribed continuation select the actual branch; none of the calculations below changes its marking.

On a regular canonical chart write

$$
\partial_tY=A(t;m)Y,
\qquad
A(t;m)=\frac{A_0}t+\frac{A_1}{t-1}+\frac{A_m}{t-m},
\qquad A_\infty=-A_0-A_1-A_m.
\tag{3}
$$

All four residues are nonzero nilpotent and traceless. The Schlesinger time equation is

$$
\partial_mY=-\frac{A_m}{t-m}Y.
\tag{4}
$$

Set \(d=m(m-1)\), and use

$$
\mathcal H=\frac{\operatorname{tr}(A_mA_0)}m+
\frac{\operatorname{tr}(A_mA_1)}{m-1},
\qquad \Sigma=d\mathcal H,
\qquad \frac{\tau_{\mathrm{iso}}'}{\tau_{\mathrm{iso}}}=\mathcal H.
\tag{5}
$$

The exact trace identity is

$$
-\Sigma'=\operatorname{tr}(A_0A_1).
\tag{6}
$$

The [contact-divisor construction](complex-gap-tau-contact-count.md) establishes that \(\mathcal F=\tau_{\mathrm{iso}}\sqrt{-\Sigma'}\) is holomorphic on the principal modulus domain, has a simple zero at each actual contact, and is nonzero at each original canonical bundle jump.

## Residue line and characteristic coefficient

Let

$$
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Locally choose spinor factorizations

$$
A_0=p_0p_0^{\mathsf T}\Omega,\qquad
A_1=p_1p_1^{\mathsf T}\Omega,
\tag{7}
$$

and transport their signs by

$$
p_0'=\frac{A_mp_0}{m},\qquad
p_1'=\frac{A_mp_1}{m-1}.
\tag{8}
$$

These equations differentiate (7) into the required Schlesinger equations because \(A_m^{\mathsf T}\Omega=-\Omega A_m\). Define

$$
w=p_0^{\mathsf T}\Omega p_1=\det(p_0,p_1).
\tag{9}
$$

Then

$$
-\Sigma'=-w^2,
\qquad
w'=\frac{p_0^{\mathsf T}\Omega A_mp_1}{d}.
\tag{10}
$$

Thus \(\sqrt{-\Sigma'}=\pm iw\). Sign choices in (7) change \(w\) by a constant sign and do not affect the deformation or the contact divisor.

On \(w\ne0\), put

$$
P=\frac{p_1p_0^{\mathsf T}\Omega}{w}
=\frac{A_1A_0}{\operatorname{tr}(A_0A_1)}
=-\frac{A_1A_0}{\Sigma'},\qquad Q=I-P.
\tag{11}
$$

The residue formula makes the gauge independent of the spinor sign choices. This is a rank-one projector with

$$
P^2=P,\quad Pp_0=0,\quad Pp_1=p_1,\quad
\frac{w'}w=\frac{\operatorname{tr}(A_mP)}d.
\tag{12}
$$

Differentiating (11), or using \(PA_mP=\operatorname{tr}(A_mP)P\), gives the useful exact identity

$$
\boxed{P'=\frac{QA_mP}{m-1}-\frac{PA_mQ}{m}.}
\tag{13}
$$

## Rational gauge and its local exponent

Define

$$
\boxed{
R(t)=I-\frac Pt=Q+\frac{t-1}{t}P,
\qquad
R(t)^{-1}=I+\frac P{t-1},
\qquad
\det R(t)=\frac{t-1}{t}.
}
\tag{14}
$$

For \(\widehat Y=RY\), the transformed connection is

$$
\widehat A=RAR^{-1}+\partial_tR\,R^{-1}.
\tag{15}
$$

It is Fuchsian at the same four poles. To check this without a semisimple-exponent assumption, write \(B_0\) and \(B_1\) for the regular parts of \(A\) at \(0\) and \(1\). The relations

$$
PA_0=0,\quad A_0P=A_0,\qquad
PA_1=A_1,\quad A_1P=0
$$

remove the possible double poles. The transformed residues are

$$
\widehat A_0=-P-PB_0Q,\qquad
\widehat A_1=P+QB_1P,\qquad
\widehat A_m=R(m)A_mR(m)^{-1},\qquad
\widehat A_\infty=A_\infty.
\tag{16}
$$

In particular \(\widehat A_0^2=-\widehat A_0\) and \(\widehat A_1^2=\widehat A_1\), with traces \(-1,+1\), respectively. Their spectra are exactly

$$
\operatorname{spec}(\widehat A_0)=\{-1,0\},\qquad
\operatorname{spec}(\widehat A_1)=\{0,1\}.
\tag{17}
$$

Equation (13) also gives

$$
R\left(-\frac{A_m}{t-m}\right)R^{-1}
+\partial_mR\,R^{-1}
=-\frac{\widehat A_m}{t-m}.
\tag{18}
$$

Thus the transformed residues satisfy the Schlesinger equations with the same moving pole. Since \(R\) is rational and single-valued in \(t\), and \(R(\infty)=I\), the full marked monodromy representation is preserved, up to the common basis convention for its matrices. No peripheral loop has been braided.

### Resonant logarithm

The integer differences in (17) do not make the local monodromy identity. Choose the original local form

$$
Y=G_j(t)(I+E_{12}\log(t-j))C_j,
\qquad G_j(j)\in SL_2(\mathbb C),
\qquad p_j=G_j(j)e_1,
\quad j=0,1.
\tag{19}
$$

At \(0\), the matrix \(\widehat G_0=RG_0\operatorname{diag}(1,t)\) is holomorphic and invertible: the possible pole in its first column vanishes because \(Pp_0=0\), and its determinant is \(t-1\). Hence

$$
\widehat Y=\widehat G_0(t)\,
t^{\operatorname{diag}(0,-1)}
(I+E_{12}\log t)C_0.
\tag{20}
$$

At \(1\), putting \(s=t-1\), the matrix \(\widehat G_1=RG_1\operatorname{diag}(s^{-1},1)\) is holomorphic and invertible: the first column of \(RG_1\) vanishes at \(s=0\), and its determinant after this division is \(1/t\). Thus

$$
\widehat Y=\widehat G_1(t)\,
s^{\operatorname{diag}(1,0)}
(I+E_{12}\log s)C_1.
\tag{21}
$$

These forms retain exactly the original nontrivial logarithmic monodromy. The integer exponent matrix does not commute with \(E_{12}\); the nilpotent logarithm contributes through the regular coefficient of the transformed resonant connection. Replacing the local data by \(\exp(2\pi i\widehat A_j)\) alone would lose that logarithm and give the wrong representation.

## Exact tau multiplier

Let \(\widehat{\mathcal H}\) denote the Schlesinger Hamiltonian of (15). For a Fuchsian matrix, this Hamiltonian is the residue at \(t=m\) of \(\tfrac12\operatorname{tr}A(t)^2\). Equation (14) gives

$$
R^{-1}\partial_tR=\frac{P}{t(t-1)}.
$$

By cyclicity of the trace,

$$
\frac12\operatorname{tr}\widehat A^2-
\frac12\operatorname{tr}A^2
=\operatorname{tr}\bigl(A R^{-1}\partial_tR\bigr)
+\frac12\operatorname{tr}\bigl(R^{-1}\partial_tR\bigr)^2.
\tag{22}
$$

The second term has no pole at the moving point. Taking the residue and using (12) proves

$$
\boxed{
\widehat{\mathcal H}-\mathcal H
=\frac{\operatorname{tr}(A_mP)}{m(m-1)}
=\frac{w'}w.
}
\tag{23}
$$

Consequently

$$
\widehat\tau=C_0\tau_{\mathrm{iso}}w
=C\mathcal F.
\tag{24}
$$

Both constants are nonzero and independent of \(m\). The locations \(0,1\) of the elementary transformation are fixed, so there is no additional modulus-dependent elementary factor in (24).

The equality is initially established where the original canonical chart is regular and \(w\ne0\). The holomorphic continuation of \(\mathcal F\) extends the transformed tau function through the original bundle divisor. The contact-divisor theorem therefore has a concrete interpretation: the actual contact set is the Malgrange divisor of this particular auxiliary logarithmic extension. The original and shifted extensions have different prescribed local exponents. Their tau divisors are disjoint at ordinary moduli; an original canonical bundle jump does not produce a zero of \(\widehat\tau\).

## Primary-source characteristic determinant

In the local normalization (19),

$$
\bigl(G_0(0)^{-1}G_1(1)\bigr)_{21}
=p_0^{\mathsf T}\Omega p_1=w.
\tag{25}
$$

The general elementary Schlesinger formula uses the one-dimensional characteristic determinant

$$
\mathcal G\left\{\begin{matrix}\xi&\eta\\i&j\end{matrix}\right\}
=\frac{\bigl(\Gamma(\xi)^{-1}\Gamma(\eta)\bigr)_{ij}}{\xi-\eta}.
\tag{26}
$$

Its tau multiplier is this determinant, up to normalization. See [Bertola, Theorem 2.1 and equation (2.51)](https://arxiv.org/pdf/0902.4716#page=14), with the [corrigendum](https://arxiv.org/pdf/1601.04790), and [Bertola–Cafasso, Example 2.1 and Theorem 2.2](https://arxiv.org/pdf/1401.4752#page=5). In the present problem the insertion is exactly

$$
\boxed{(\xi,\eta;i,j)=(0,1;2,1),\qquad \mathcal G=-w.}
\tag{27}
$$

The logarithmic endpoints can be surrounded by small circles and their prescribed principal factors removed inside those circles. This gives a bounded Riemann–Hilbert problem whose interior analytic values at \(0,1\) are the regular factors in (19). The inserted points then lie off the jump contour, as required by the characteristic-matrix theorem. The construction retains the Jordan logarithm; it does not replace a nonidentity unipotent monodromy by a diagonal matrix with equal eigenvalues. The direct calculation (22)–(24) independently fixes the physical Hamiltonian normalization of the resulting tau ratio.

Thus (24) is the precise adjacent-tau identity needed for the contact observable. If a matched Fredholm realization gives

$$
\tau_{\mathrm{iso}}=c\,g(m)\det(I-K_m),
$$

with an explicit nonvanishing elementary factor \(g\), then its required insertion is

$$
\mathcal F=c'\,g(m)\det(I-K_m)\,
\bigl(G_0(0)^{-1}G_1(1)\bigr)_{21}.
\tag{28}
$$

The factor multiplying the determinant is a cross-cusp off-diagonal characteristic coefficient. To write (28) as a bordered minor of a particular generic block kernel, one must reconstruct these two dressed regular frames from that kernel with the actual marking and logarithmic normalization. Those kernel-specific vectors and evaluation maps are not computed here. For example, once such a reconstruction yields \(w=c_0+\ell(I-K_m)^{-1}v\), the corresponding exact border is

$$
\det(I-K_m)w
=\det\begin{pmatrix}I-K_m&-v\\\ell&c_0\end{pmatrix}.
\tag{29}
$$

Equation (29) is conditional on that reconstruction, rather than an asserted formula for unspecified vectors. Positivity of the original Fredholm determinant by itself gives no sign or nonvanishing theorem for the cross-cusp coefficient in (28).

## Trace-free convention and marking

The rational gauge (14) gives a \(GL_2\) connection with unchanged monodromy. To use a trace-free convention, put

$$
\widetilde Y=\left(\frac{t}{t-1}\right)^{1/2}\widehat Y,
\qquad
\widetilde A=\widehat A+
\left(\frac1{2t}-\frac1{2(t-1)}\right)I.
\tag{30}
$$

The local residue eigenvalues at \(0,1\) become \(\{1/2,-1/2\}\); those at \(m,\infty\) remain zero. The moving residue is traceless, so the scalar correction contributes zero to its Hamiltonian, and the tau multiplier (24) is unchanged.

The scalar square root has monodromy \(-1\) around each of \(0,1\). Hence the actual shifted marked tuple is

$$
(\widetilde M_0,\widetilde M_1,\widetilde M_m,\widetilde M_\infty)
=(-M_0,-M_1,M_m,M_\infty).
\tag{31}
$$

Its local traces are \((-2,-2,2,2)\), and its pair traces are

$$
\boxed{
\operatorname{tr}(\widetilde M_0\widetilde M_1)=3,
\qquad
\operatorname{tr}(\widetilde M_0\widetilde M_m)=-3,
\qquad
\operatorname{tr}(\widetilde M_1\widetilde M_m)=-1.
}
\tag{32}
$$

In the convention where residue eigenvalues are \(\pm\theta_j\), the parameters are \(\theta_0=\theta_1=1/2\), \(\theta_m=\theta_\infty=0\). The corresponding residue-difference convention gives \((1,1,0,0)\), hence \(PVI(1/2,-1/2,1/2,1/2)\). The two negative local monodromies remain nontrivial negative-unipotent matrices, with the resonant logarithms displayed in (20)–(21). An adjacent generic Fredholm formula must preserve those logarithmic data and the signed traces (32) in its resonant specialization.

The exact result is therefore an explicit actual-branch elementary transformation and its tau multiplier. A Fredholm positivity argument must address this adjacent tau function, or the specific inserted coefficient (28), with the correct shifted monodromy. No such positivity statement is inferred from the original tau function alone.
