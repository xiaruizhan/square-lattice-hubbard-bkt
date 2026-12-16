# Square-lattice Hubbard high-temperature d-wave BKT problem

This isolated workspace contains the proposed OpenRSI Physics Commons problem, its source audit, a title-by-title comparison against all 50 OpenPhysics-Bench tasks, the checker contract, and a runnable checker with synthetic calibration and red-team cases.

## Question

For the repulsive square-lattice single-band Hubbard model at $U/t=8$, $-0.25\le t'/t\le0.25$, and $0.05\le\delta\le0.25$, does the thermodynamic-limit maximum $d$-wave BKT transition temperature reach $0.05t$? A positive answer needs a nonzero-area parameter region. A negative answer needs a controlled upper bound over the full continuous parameter box. See [problem.md](problem.md) for the complete statement.

## Why this problem is open

Two Hubbard reviews identify high-temperature superconductivity and the finite-temperature competition among pairing and stripe orders as unsettled. Later DMRG/AFQMC work gives important ground-state constraints but does not calculate the finite-temperature transition. The 2026 eight-leg study and the 2025 finite-temperature DQMC preprint further show that competing orders, boundary sensitivity, and the sign problem remain material. Full source notes are in [sources.md](sources.md).

## Existing-problem comparison

[bench_overlap_audit.md](bench_overlap_audit.md) compares every one of the 50 fixed OpenPhysics-Bench tasks and records nearby Physics Commons questions. The closest tasks concern Hubbard encoding cost, nematic-critical pairing competition, and a model-independent 3D $T_c$ bound; none asks for the thermodynamic-limit $d$-wave BKT scale in this fixed 2D Hubbard parameter box.

## Checker and scope

The checker scores completeness and internal consistency of raw evidence packages, including a separately computed 2×2 exact reference, twist-derived stiffness, uncertainty-aware pair exponent, and matched charge/spin data. It does not certify a thermodynamic extrapolation or the physics claim. See [checker/README.md](checker/README.md) and [checker_spec.md](checker_spec.md). The regression suite includes synthetic positive fixtures and constructed attacks.

## Submission record

Proposer: **Xiarui Zhan, Peking University** (`xiaruizhan`). The proposal follows the OpenRSI **Submit a problem** route because recent reviews state the broader high-temperature Hubbard question is open. Public submission details will be recorded in [submission_receipt.md](submission_receipt.md) after posting.

## AI-assisted preparation

OpenAI Codex assisted with source search, benchmark comparison, formulation, checker implementation, and red-team review. A dated redacted preparation record is in [trace/trajectory.md](trace/trajectory.md); preserve this Codex session for audit.
