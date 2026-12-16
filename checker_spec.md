# Evidence-package checker contract

## What the checker can establish

There is no accepted answer key for the requested thermodynamic-limit phase diagram. The checker therefore measures whether a submission is reproducible and whether its supplied raw data are internally consistent. It **does not** verify that the model is superconducting, certify a thermodynamic extrapolation, establish a nonzero-area phase, or prove a uniform bound over a continuous parameter box. The output says this explicitly and requires expert review for the central physics claim.

## Submission files

```text
submission/
  answer.json
  provenance.json
  small_cluster.csv
  finite_size.csv
  pair_correlations.csv
  competing_orders.csv
  run.sh                 # supplied by solver; reviewed, not executed by checker
  source/                 # code or container recipe
```

`answer.json` declares the fixed Hamiltonian, `claim_scope` (`positive_witness`, `uniform_upper_bound`, or `partial`), the claimed $T_{\max}/t$ interval, and the finite-size extrapolation. A positive claim also gives nonzero-width intervals in both $t'/t$ and $\delta$. A negative claim declares coverage of the complete frozen parameter box.

`provenance.json` lists one object per numerical method with its name, code URL, commit hash, executable command, and (when applicable) a common overlap-point key. It also states the uncertainty method and number of independent replicates. These are provenance declarations; the checker does not independently authenticate a remote repository or prove that two methods are algorithmically independent.

CSV files retain unrounded raw values and full coordinates. `finite_size.csv` includes integer $N_\uparrow,N_\downarrow$, density, free energy, energy density, double occupancy, uncertainty on total free energy, and pair-phase twists. For each reported stiffness group, include $F(0)$ and at least two distinct symmetric $+\Theta,-\Theta$ pairs. `pair_correlations.csv` includes complex $P_d(r)$ and the uncertainty of its magnitude. The pair fit is made only from statistically resolved $r\ge2a$ points and must have at least four points. `competing_orders.csv` includes charge and spin structure factors at their reported wave vectors.

## Recomputed checks and score (100 points)

| Component | Points | Check |
|---|---:|---|
| Model and provenance | 10 | Fixed $U/t$, parameter box, canonical ensemble, boundary condition, URLs, commit hashes, commands, and uncertainty declarations are structurally valid. |
| Frozen small-cluster reference | 20 | Independently diagonalize the $2\times2$ open square at $U/t=8,t'=0,N_\uparrow=N_\downarrow=2$; compare total ground-state energy and double occupancy/site. |
| Finite-size raw coverage | 20 | Score at least three temperatures at a parameter/size and at least four sizes sharing a parameter/temperature point. Density must agree with integer particle counts within one particle per site. |
| Same-size BKT diagnostics | 25 | Estimate helicity modulus from multiple symmetric twist pairs, check twist-curvature stability, fit $\eta_d$ with supplied uncertainties, and only pair the jump and exponent when $t',\delta,T,L_x,L_y$ are identical. |
| Competing-order coverage | 15 | Require nonzero raw charge and spin structure-factor data on at least four wave vectors at matched BKT diagnostic groups and multiple sizes. |
| Uncertainty and method overlap | 10 | Check that repeat counts and uncertainty method are declared, and that at least two listed methods share a declared overlap-point key. |

The score is a package-completeness measure. `raw-evidence-package-pass` requires score ≥70, same-coordinate BKT-like diagnostics at four sizes, and matched charge/spin data; it is not a verdict that the physical claim is true. Any malformed file or failed exact reference is `invalid`; structurally valid but incomplete packages are `partial-package`.

## Claim checks

- A `positive_witness` declaration must give a nonzero-area rectangle inside the frozen box and a lower $T_{\max}/t$ bound of at least 0.05.
- To receive a raw-evidence package pass for a positive claim, same-size BKT-like and charge/spin data must cover at least four parameter points spanning at least two $t'/t$ and two $\delta$ values inside the declared rectangle, with four sizes at each point.
- A `uniform_upper_bound` declaration must cover the entire frozen parameter box and give an upper $T_{\max}/t$ bound below 0.05.
- `partial` claims may report any supported restricted scope.

These checks validate only that the claim metadata are self-consistent. A solver must support the declared positive region or global upper bound with controlled extrapolation and independent expert review.

## Negative controls and limitations

The regression suite checks that a failed exact reference is rejected; a single twist magnitude cannot produce a stiffness estimate; BKT jump and exponent data from different sizes are not combined; a claimed uniform upper bound over a smaller rectangle is rejected; and identically zero charge/spin structure-factor files cannot satisfy the matched competing-order requirement. Synthetic positive fixtures test the arithmetic path, not the Hubbard physics.

The checker cannot determine whether submitted raw data are authentic, whether uncertainty estimates are statistically justified, whether a chosen extrapolation is controlled, or whether important competing orders were omitted. Those limitations are part of the scoring contract, not hidden inside a numeric score.
