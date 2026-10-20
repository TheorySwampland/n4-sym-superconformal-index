# A directed continuation toward the higher target

Date: 2026-10-20. A single continuation from a canonical self-dual transmission eigenvalue approaches the negative-real marking cut before attaining the higher target. This is a numerical entry point for later work, not an existence certificate, a global exclusion, or a search over arbitrary initial guesses. The substantive analytic result of this batch is the [exclusion of both higher targets at real positive \(q\)](complex-gap-real-spectral-product.md).

Subsequent result: [the exact marking transition](complex-gap-cut-transition.md) permits [this same branch to continue across the cut](complex-gap-cut-continuation.md). Its new sampled continuation then leaves the unit disk before reaching the target. The old numerical stopping point below is therefore a chart obstruction, not evidence that the branch terminates.

## Analytic anchor

At

$$
q_*=3-2\sqrt2,\qquad m=\frac12,
$$

complementary-modulus duality gives

$$
D_{\rm c}(q_*,h)=\Delta_{1/2}(-h),\qquad
D_{\rm r}(q_*,h)=-\Delta_{1/2}(h).
$$

Here \(\Delta_m(h)=\prod_{n\ge1}(1-h/\Lambda_n(m))\) is the exact canonical product. For a nonzero zero of \(D_{\rm s}\), the determinant identity implies \(D_{\rm r}^2=D_{\rm c}^2\). The modulus comparison in the spectral-product proof therefore forces \(\operatorname{Re}h=0\) at \(m=1/2\); the transmission energy identity then forces \(h=i\eta\), \(\eta>0\).

Since the positive eigenvalues grow as \(n^2\), the phase

$$
\theta(\eta)=\sum_{n\ge1}
\arctan\frac{\eta}{\Lambda_n(1/2)}
$$

is continuous, strictly increasing from zero to infinity. The first nonzero transmission root has \(\theta(\eta)=\pi/2\), equivalently \(D_{\rm r}=D_{\rm c}\). The upper-half-plane Weyl identity selects \(D_{\rm s}=0\), rather than its reflected factor, at this anchor.

The ODE calculation gives

$$
\eta_*\simeq0.771585573257,\qquad
D_{\rm r}=D_{\rm c}\simeq1.641074358194\,i,
$$
$$
y_*=2+4\pi^2hD_{\rm c}^2
\simeq2-82.035221468233\,i.
$$

These displayed decimals are floating-point approximations.

## Continued equation

The diagnostic follows the two complex equations

$$
D_{\rm r}(q,h)-D_{\rm c}(q,h)=0,\qquad
2+4\pi^2hD_{\rm c}(q,h)^2=(1-t)y_*+t,
\qquad 0\le t\le1.
$$

The target at \(t=1\) would have \(x=3,y=1\), with the crossed trace determined by the continued factor. At the anchor this is the \(D_{\rm s}=0\) factor. Away from a collision of the two factors, its analytic continuation remains on that factor. This observation identifies the intended branch; it does not certify the numerical continuation or rule out a factor collision elsewhere.

The solver uses the existing canonical local-series and ODE evaluator, first with relative tolerance \(2\times10^{-10}\), then with \(10^{-11}\) near the cut. Its residual is

$$
\max\left(
|\operatorname{Re}(D_{\rm r}-D_{\rm c})|,
|\operatorname{Im}(D_{\rm r}-D_{\rm c})|,
\frac{|\operatorname{Re}(y-y_t)|}{1+|y_t|},
\frac{|\operatorname{Im}(y-y_t)|}{1+|y_t|}
\right).
$$

The recorded continuation moves into the upper \(q\) half-plane. Selected values are:

| \(t\) | \(q\) | \(h\) | Residual |
| --- | --- | --- | --- |
| \(0\) | \(0.1715728753\) | \(0.7715855732\,i\) | \(4\times10^{-15}\) |
| \(0.5\) | \(0.1547692574+0.0881078720\,i\) | \(0.0003928525+0.7132630446\,i\) | \(6\times10^{-11}\) |
| \(0.9\) | \(-0.1747692017+0.2755976940\,i\) | \(-0.1605168031+1.2430863287\,i\) | \(5\times10^{-11}\) |
| \(0.95\) | \(-0.5482447679+0.0754688882\,i\) | \(-3.9916943699+2.7966482293\,i\) | \(10^{-12}\) |
| \(0.955\) | \(-0.6073976394+0.0089761999\,i\) | \(-6.5115708773+1.6177411120\,i\) | \(4\times10^{-12}\) |

At the next attempted step, \(t=0.9575\), the solver fails its residual threshold and returns a point very close to the excluded negative-real \(q\) cut. The last successful trace is still approximately \(1.045-3.69158\,i\), so the physical central trace has not been attained.

This behavior does not prove that the branch hits the cut, terminates there, or cannot reach the target along a different path. It records where this one path becomes unsuitable for the fixed principal marking. The failed step is retained in the data.

## Reproduction and gap

Run

```sh
uv run --with numpy --with scipy python research/n4-sym-index-dressed-entropy/work/complex_gap_directed_continuation.py --output /tmp/complex_gap_directed_continuation.json
```

The [script](complex_gap_directed_continuation.py) fixes the anchor and path; [the stored data](complex_gap_directed_continuation.json) contain every coarse and refined step. Numerical residuals measure satisfaction of the discretely evaluated matching equations, not rigorous ODE error bounds.

The remaining analytic problem is whether either higher target occurs at genuinely nonreal \(q\) in the principal marked domain. A useful next step would be a controlled characterization of the image of one transmission eigenbranch under its central trace, or a certified continuation with explicit treatment of the marking boundary. The real-\(q\) product theorem alone supplies neither result.
