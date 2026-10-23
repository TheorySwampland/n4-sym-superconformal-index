# PBW thermal model and cyclic source defect

Date: 2026-10-23. The complete native Euler complex has an exact presentation using one odd current variable and the PBW symmetric superalgebra of that current algebra. In this presentation the thermal variable counts PBW symmetric degree, while the other two fugacities are the ordinary Macdonald parameters. This supplies a precise dictionary to the current-superalgebra categorification of DAHA. The natural de Rham operator lowers thermal degree and reverses Euler parity, but its anticommutator with the framed differential is nonzero. An explicit obstruction remains even after the source evaluation positions are matched. No positivity conclusion is drawn from derived Macdonald characters.

## One-odd current presentation

Write

$$
\mathfrak a=\mathfrak{gl}_N\otimes\mathbb C[t,\eta],
\qquad \eta^2=0,
\qquad \operatorname{wt}(t)=h,
\qquad \operatorname{wt}(\eta)=u,
\tag{1}
$$

where $t$ is even and $\eta$ is odd. Let

$$
\mathfrak a^{\rm red}
=\mathfrak{gl}_N\oplus t\mathfrak{sl}_N[t]
\oplus\mathfrak{gl}_N[t]\eta.
\tag{2}
$$

The superscript means that only the positive even scalar currents have been removed. Odd scalar currents remain. The full adjoint module $\mathfrak a$ restricts to a module for (2).

At the numerical parameter point $a=b=\kappa=1$, the two-odd algebra of [the skew-current construction](ward-native-skew-current-complex-31.md) is

$$
\mathfrak Q_N^{1,1,1}
\cong\mathfrak a^{\rm red}\ltimes\Pi\mathfrak a,
\tag{3}
$$

where $\Pi\mathfrak a$ is abelian and has the parity-shifted adjoint action. Its two components are the $\xi$ and $\xi\eta$ sectors. The extra variable $\xi$ has weight $q$. The parity shift in the Chevalley–Eilenberg chains of this abelian ideal turns its chain algebra into the symmetric superalgebra of $\mathfrak a$:

$$
S_q(\mathfrak a)=\bigoplus_{k\ge0}q^k S^k_{\rm super}(\mathfrak a),
\qquad
\operatorname{sch}S_q(\mathfrak a)
=\operatorname{PE}\!\left[\frac{q(1-u)}{1-h}\operatorname{End}V\right].
\tag{4}
$$

There is no differential internal to this coefficient superalgebra. Its $\mathfrak a^{\rm red}$ action contains the mixed differential: an odd $Y\eta$ current acts on an even coefficient $X$ by the odd coefficient $[Y,X]\eta$. In the two-odd presentation this is exactly the bracket from the $X,Y$ sectors into the mixed sector. Thus the mixed relation has not been omitted or replaced by an underived quotient.

Using the free-current source $E_r$ from the preceding construction, the split semidirect-product chain decomposition gives

$$
C_\bullet(\mathfrak Q_N^{1,1,1},\mathfrak{gl}_N;E_r)
\cong
C_\bullet\!\left(\mathfrak a^{\rm red},\mathfrak{gl}_N;
S_q(\mathfrak a)\otimes E_r\right)
\tag{5}
$$

after shifting the chain degree of symmetric degree $k$ by $k$. The total Euler sign is unchanged by this regrading. Concretely, if $n$ is the base-current chain degree and $B$ is total $u$-degree, the sign on the right is $(-1)^{n+B}$. Its odd coefficient factors therefore contribute their ordinary supercharacter signs.

The base-current chain Euler kernel is

$$
\operatorname{PE}\!\left[
\frac{u}{1-h}\operatorname{End}V
-\frac{h}{1-h}\mathfrak{sl}_N
\right].
\tag{6}
$$

Multiplying (4) and (6) reproduces every term of the full packet:

$$
\boxed{
\mathcal F_{N,r}(q,h,u)
=\chi_{\rm tot}
C_\bullet\!\left(\mathfrak a^{\rm red},\mathfrak{gl}_N;
S_q(\mathfrak a)\otimes E_r\right).
}
\tag{7}
$$

All three fugacities are independent. The source polynomial variables already contribute $(1-h)^{-2r}$ through $E_r$; this factor is not added a second time.

## Full-current and Hochschild dictionary

Extend $E_r$ to a module $\widehat E_r$ for the full algebra (1) by making positive even scalar currents and every odd current act by zero. Traceless even currents retain their original evaluation action. This is a valid extension, but differs from the ordinary full matrix-current action at independent source positions.

The omitted scalar current algebra $t\mathbb C[t]\operatorname{Id}$ acts trivially on both $S_q(\mathfrak a)$ and $\widehat E_r$. Its exterior chain factor has Euler character $(h;h)_\infty$. Therefore

$$
\mathcal F_{N,r}
=\frac1{(h;h)_\infty}
\chi_{\rm tot}
C_\bullet\!\left(\mathfrak a,\mathfrak{gl}_N;
S_q(\mathfrak a)\otimes\widehat E_r\right).
\tag{8}
$$

Super PBW symmetrization is an isomorphism of adjoint modules

$$
S_{\rm super}(\mathfrak a)\xrightarrow{\sim}U(\mathfrak a)^{\rm ad}.
\tag{9}
$$

Thus (8) is the relative Cartan–Eilenberg model associated with enveloping-algebra Hochschild homology. More precisely, before the relative quotient, put

$$
\mathcal M_r=U(\mathfrak a)\otimes\widehat E_r,
\tag{10}
$$

with left coproduct action and right regular action. Its adjoint Lie action is the diagonal action on the two factors. The ordinary Cartan–Eilenberg comparison identifies

$$
HH_\bullet\!\left(U(\mathfrak a),\mathcal M_r\right)
\cong H_\bullet\!\left(\mathfrak a;\mathcal M_r^{\rm ad}\right).
\tag{11}
$$

The packet uses the relative quotient by constant $\mathfrak{gl}_N$, followed by the scalar cancellation in (8). It is not the unmodified absolute Hochschild character.

The thermal degree in (9) is the PBW symmetric, or Hodge, degree transported by symmetrization. It is not an algebra grading on $U(\mathfrak a)$: a commutator lowers PBW filtration degree. It is nevertheless an exact grading of the adjoint module and its Lie chain complex, because the adjoint action is linear on each symmetric factor.

The grading dictionary for [Kato–Khoroshkin–Makedonskyi, *Categorification of DAHA and Macdonald polynomials*](https://arxiv.org/abs/2103.10009) is consequently

| Present parameter | Current meaning | Macdonald role |
|---|---|---|
| $h$ | even loop degree of $t$ | first ordinary Macdonald parameter |
| $u$ | odd degree of $\eta$ | second ordinary Macdonald parameter |
| $q$ | degree in $S_{\rm super}(\mathfrak a)$ | independent thermal/PBW degree |

That paper constructs derived objects whose Euler characteristics are Macdonald polynomials. It does not supply a parity concentration theorem for the specific coefficient object (4), the source (10), or their complete thermal sum. The distinction matters here because [the coupled obstruction](ward-native-coupled-current-odd-obstruction-32.md) already proves that odd homology survives in the full family.

## Thermal degree of the de Rham operator

On the vacuum PBW chain model $S_{\rm super}(\mathfrak a)\otimes\Lambda_{\rm super}\mathfrak a$, the de Rham operator is

$$
B_0(f\otimes\omega)
=\sum_\alpha\frac{\partial f}{\partial x_\alpha}
\otimes(x_\alpha\wedge\omega),
\tag{12}
$$

with the usual super signs. This is the de Rham operator in the PBW description of Connes' operator. The explicit identities needed here can be checked directly on this model:

$$
B_0^2=0,
\qquad d_{\rm CE}B_0+B_0d_{\rm CE}=0
\quad(r=0).
\tag{13}
$$

It preserves $h,u$, lowers PBW degree by one, and raises chain degree by one. Thus it reverses the packet's total Euler parity, but compares adjacent thermal degrees. The operator descends through the relative constant-current quotient, because it is equivariant and preserves the subspace generated by constant-current forms.

Let $c$ be the coefficient of the constant scalar matrix in $S^1(\mathfrak a)$. It has weight $q$ and is central for the adjoint action. In the relative complex, $B_0c=0$, since the resulting constant scalar form is removed. Hence

$$
cB_0
\tag{14}
$$

preserves all three fugacity degrees, squares to zero, and anticommutes with the vacuum differential. This is a possible comparison operator, not an odd-to-even injection: its kernel and cokernel still require control. Its existence alone does not establish positivity.

## Source curvature

For nontrivial $E_r$, applying (12) only to the PBW factor gives

$$
\boxed{
d_EB_0+B_0d_E
=\mathcal D_E
=\sum_\alpha
\frac{\partial}{\partial x_\alpha}\otimes\rho_E(x_\alpha).
}
\tag{15}
$$

This is first an identity in the absolute model and then descends to the relative quotient. On expressions involving only positive traceless even modes it is simply

$$
\mathcal D_E
=\sum_{m\ge1,A}
\frac{\partial}{\partial X_{m,A}}
\otimes\left(
\sum_i z_i^mT_A^{(i)}
-\sum_j w_j^m(T_A^{\mathsf T})^{(j)}
\right).
\tag{16}
$$

Odd currents have zero source action. The defect preserves $h,u$, lowers $q$ by one, and preserves chain degree. In particular, the naive framed object is a curved mixed complex: $(d_E+B_0)^2=\mathcal D_E$. An honest bimodule as in (10) suffices for Hochschild homology, but does not by itself give the cyclic structure required for Connes' operator with arbitrary coefficients.

There are two explicit relative-invariant witnesses. Normalize a trace-dual basis of $\mathfrak{sl}_N$ by $\operatorname{Tr}(T_AT_B)=\delta_{AB}$.

First take one source $E_1$ and the linear invariant

$$
F_1=\sum_A X_{1,A}\otimes T_A.
$$

Completeness of the traceless basis gives

$$
\mathcal D_{E_1}(F_1)
=\frac{N^2-1}{N}(z-w)\operatorname{Id}.
\tag{17}
$$

This witness vanishes when $z=w$, but the full defect does not. On that matching component the source is $\operatorname{End}V$ with action $Tt^m\mapsto z^m\operatorname{ad}T$. Regard $X_1,X_2$ as the universal traceless matrix coefficient modes and take the invariant matrix-valued polynomial

$$
F_2=[X_1,X_2].
$$

Since $\sum_A[T_A,[T_A,X]]=2NX$ for traceless $X$,

$$
\boxed{
\mathcal D_{E_1}(F_2)
=2N\bigl(zX_2-z^2X_1\bigr)\ne0.
}
\tag{18}
$$

Both sides are relative constant-group invariants. The calculation is immediate from $\partial_{X_{1,A}}F_2=[T_A,X_2]$ and $\partial_{X_{2,A}}F_2=[X_1,T_A]$. It therefore rules out repairing the naive operator merely by matching evaluation positions or passing to matrix-valued evaluation modules. Taking a matrix trace would kill the displayed commutators, but would also discard the traceless source covariants needed by the packet.

A Gauss–Manin, Hopf-cyclic, or Morita construction would have to provide additional coefficient data and an explicit correction whose anticommutator cancels (15), including (18). No such correction is constructed here. Ordinary source-position differentiation is not a stated solution to that equation.

## Remaining comparison

The exact model (7) keeps the full mixed relation before homology and gives the correct grading dictionary for applying a categorical DAHA construction. The vacuum operator (14) and the framed obstruction (15) sharply separate what the elementary cyclic argument provides from what it does not.

The concrete mixed cancellation obtained in this batch is instead the normalization/conductor extension in [the mixed-incidence note](ward-native-mixed-pieri-conductor-33.md). Its connecting homomorphism cancels an apparent odd class between different Pieri sections. At rank two and equal speeds, it also identifies the surviving odd module $L(-2)$ inside the even module $L$ by multiplication by $t^2$. Extending that conductor comparison through every source remains an explicit module-theoretic problem; neither fixed-section positivity nor the existence of derived Macdonald objects resolves it.
