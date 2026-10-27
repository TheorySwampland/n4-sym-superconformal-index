# Combined height Taylor bound at the imaginary reference

Date: 2026-10-27. Batch 55. This note supplies the analytic implication used by the [height Taylor certifier](one-nome-reference-middle-height-taylor-55.py) and `support_t_derivative` in the [physical-data module](one_nome_reference_physical_data_55.py). The retained cutoffs are vector factors \(n\le220\) and sources \(m\le L=100\), with trial order \(J=24\). Every retained column keeps all output harmonics. The [circle-jet note](one-nome-imaginary-reference-circle-jet-55.md) supplies the angular convention and complete physical value errors.

## Retained rate

Write \(d=it\), \(Y=2t/(1-t^2)\), \(M_d(w)=(w+d)/(1+dw)\), and \(\mathscr RF(w)=(F(w)+\overline{F(\bar w)})/2\). Physical parameters and sources remain fixed as \(t\) varies. Below, \(K,S,L\) denote the exact retained complex kernel, scalar, and linear function; \(H=\operatorname{Re}K\), \(\tau=\mathscr RL\), and \(H_j(w)=\sum_{k\ge1}H_{kj}w^k/\sqrt{k}\).

For fixed finite \(y\), auxiliary vertex \(\zeta\), rational direction \(u\), and centering multiplier \(\gamma\), define

\[
\begin{split}
C(t)&=\operatorname{Re}S-|\zeta|^2+\|y\|_2^2-y^*Hy+6|u^*y|^2,\\
\kappa&=\sqrt6\,\bar\zeta-6\sum_{j=1}^Ju_j\bar y_j,\qquad h_u(w)=\sum_{j=1}^Ju_jw^j/\sqrt j,\\
f_{\rm ret}(\theta,t,b)&=C(t)+2\operatorname{Re}\left[
\tau(w)+\sum_{j=1}^J\bar y_j\left(H_j(w)-\frac{w^j}{\sqrt j}\right)
+\kappa h_u(w)-\bar\gamma M_b(w)\right],\qquad w=e^{i\theta}.
\end{split}
\tag{1}
\]

Enclose the actual correlated pair \((t(r),b(r))\) in a product box \(I\times B\), with \(B\subset(-1,1)\). Holding \(b,y,\zeta,u,\gamma\) fixed gives the combined derivative

\[
\boxed{\displaystyle
\partial_tf_{\rm ret}=C_t+
2\operatorname{Re}\left(\tau_t+\sum_{j=1}^J\bar y_j(H_j)_t\right),
\qquad C_t=\operatorname{Re}S_t-y^*(\operatorname{Re}K_t)y.
}
\tag{2}
\]

Combine (2) before taking the interval absolute value. The centering term has zero \(t\) derivative on this product box.

## Exact derivative

For the retained scalar and source,

\[
S=\log(1+t^2)+\sum_{m=1}^L\frac{f_md^{2m}}m,\qquad
L(w)=-\log(1+dw)+\sum_{m=1}^L\frac{f_md^m}{m}(M_d(w)^m-d^m).
\tag{3}
\]

Using \(\partial_td=i\) and \(\partial_dM_d=(1-w^2)/(1+dw)^2\) gives

\[
\boxed{\displaystyle S_t=\frac{2t}{1+t^2}+2i\sum_{m=1}^Lf_md^{2m-1},}
\tag{4}
\]
\[
\boxed{\displaystyle
L_t=-\frac{iw}{1+dw}
+i\sum_{m=1}^Lf_m\left[
d^{m-1}(M_d^m-2d^m)+d^mM_d^{m-1}\frac{1-w^2}{(1+dw)^2}\right],
\qquad \tau_t=\mathscr RL_t.
}
\tag{5}
\]

Let \(G_{j-1,j}=\sqrt{j(j-1)}\), \(G_{j+1,j}=-\sqrt{j(j+1)}\), with other entries zero. The Dirichlet composition generator yields

\[
\boxed{\displaystyle K_t=\frac{i}{1+t^2}[G,K],\qquad H_t=\operatorname{Re}K_t.}
\tag{6}
\]

For each finite nonvector source, differentiate its symmetric rank-one representation. For each retained vector factor \(a=p^n\), differentiate its exact rational column \(F_j^{(a)}=-(T_a(w)^j-T_a(0)^j)/\sqrt j\), where \(T_a=M_{-d}\circ(aM_d)\). Thus (6) holds termwise without using the divergent original quadratic Fourier series. For \(F_j(w)=\sum_{k\ge1}K_{kj}w^k/\sqrt k\),

\[
\boxed{\displaystyle
(F_j)_t=\frac{i}{1+t^2}\left[
(1-w^2)\partial_wF_j-K_{1j}
-\sqrt{j(j-1)}F_{j-1}+\sqrt{j(j+1)}F_{j+1}\right],\quad F_0=0.
}
\tag{7}
\]

The helper uses \(\partial_wF_j=(\partial_\theta F_j)/(iw)\). The coefficient-conjugate physical branch has \(d=-it\) and \(\partial_td=-i\). Average both branches at the same \(w\), then contract with \(\bar y_j\).

For the exact \(J\times J\) block derivative, let \(v_i=K_{i,J+1}\). The necessary boundary terms are

\[
\boxed{\displaystyle
(K_J)_t=\frac{i}{1+t^2}\left([G_J,K_J]
+\sqrt{J(J+1)}(e_Jv^T+ve_J^T)\right).
}
\tag{8}
\]

The helper builds through \(J+1\) before restriction; the bare \(J\times J\) commutator is insufficient.

## Taylor implication

Let \(t_0\in I\), \(\Delta_t=\sup_{t\in I}|t-t_0|\), and \(\Theta=[\theta_0-\eta,\theta_0+\eta]\). Obtain outward bounds

\[
\begin{split}
A_0&\ge\sup_{b\in B}f_{\rm ret}(\theta_0,t_0,b),\\
A_1&\ge\sup_{b\in B}|\partial_\theta f_{\rm ret}(\theta_0,t_0,b)|,\\
A_2&\ge\sup_{\theta\in\Theta,b\in B}|\partial_\theta^2f_{\rm ret}(\theta,t_0,b)|,\\
D&\ge\sup_{\theta\in\Theta,t\in I}
\left|C_t+2\operatorname{Re}\left(\tau_t+\sum_{j=1}^J\bar y_j(H_j)_t\right)\right|.
\end{split}
\tag{9}
\]

Angular Taylor at \(t_0\), followed by integration of the retained \(t\) derivative at fixed \(\theta,b\), proves

\[
\boxed{\displaystyle
\sup_{\Theta\times I\times B}f_{\rm ret}
\le A_0+\eta A_1+\frac{\eta^2}{2}A_2+\Delta_tD.
}
\tag{10}
\]

No mixed derivative is required. The radius \(\Delta_t\) is in \(t=\operatorname{Im}d\), not geometric height \(Y\). Angular jets are actual derivatives, so (10) includes \(1/2\).

Uniformly on the whole height box, the complete physical value error is

\[
E=E_S+E_{\rm op}\|y\|_2^2+
2\left(E_L+E_{\rm rem}\|y\|_2+\sum_{j=1}^JE_{{\rm vec},j}|y_j|\right).
\tag{11}
\]

The fields `scalar_absolute`, `operator_norm`, `linear_function_sup_circle`, `nonvector_column_function_norm`, and `vector_column_function_sup_circle` provide these five bounds. Since \(f_{\rm full}\le f_{\rm ret}+E\), add \(E\) to (10) exactly once; the certifier includes it in its constant. Retained cutoffs must agree in the value and derivative evaluations. The omitted physical tails are uniformly bounded in value and are never differentiated.

This is an analytic implication. A radial panel requires its outward circle partition and auxiliary-cell bounds to pass; no additional numerical result is asserted here.
