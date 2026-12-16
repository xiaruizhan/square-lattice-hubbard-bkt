# Evidence-package checker

Requires Python 3.10+ and only the standard library.

Run the checker on a solver's package:

```sh
python3 checker/check.py path/to/submission
```

Run its synthetic calibration and red-team regression suite from the project root:

```sh
python3 -m unittest discover -s checker/tests -v
```

Required submission files and scoring limits are defined in [`../checker_spec.md`](../checker_spec.md). The checker recomputes an exact 2×2 open-cluster reference, derives stiffness from at least two symmetric twist magnitudes, fits the d-wave pair exponent with reported uncertainties, and joins the BKT diagnostics only when all physical coordinates including system size match.

`raw-evidence-package-pass` means only that the package meets its structural completeness and internal-consistency threshold. It is not a confirmation of superconductivity, a thermodynamic-limit extrapolation, method independence, or a full-box upper bound. Those require source review, reproduction, and expert assessment.
