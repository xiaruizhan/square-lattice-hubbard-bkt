# Redacted preparation record

Contributor: Xiarui Zhan | Peking University | proposer. AI assistance: OpenAI Codex.

This record follows the work in order and preserves the current task date. It is redacted and is not a raw transcript export; tool-output timestamps are not exposed in this workspace export. The Codex session is being retained for audit, as requested by the Physics Commons contributor instructions.

## 2026-12-16 (Asia/Shanghai)

1. Read the Physics Commons contributor instructions, the `Submit a problem` issue template, and the `Submit a newly posed problem` template. The two Hubbard reviews below explicitly state the broader high-temperature question is open, so the proposal uses `Submit a problem`.
2. Retrieved the current OpenPhysics-Bench `tasks.tsv` and compared all 50 task titles and targets. The closest is the Hubbard fermion-to-qubit encoding-cost problem; the comparison records why its target is distinct. Also checked nearby Commons records for Hubbard encoding, nematic-critical pairing competition, a three-dimensional general $T_c$ bound, a one-hole residue, Kondo impurity transport, and a square-lattice spin model.
3. Opened Arovas et al., “The Hubbard Model” (Annual Review of Condensed Matter Physics 13, 239–274, 2022), §9.1. It explicitly says high-temperature superconductivity in the repulsive intermediate-coupling Hubbard model is unsettled and gives $0.05t$ as a representative scale for $W\simeq8t$.
4. Opened Qin et al., “The Hubbard Model: A Computational Perspective” (Annual Review of Condensed Matter Physics 13, 275–302, 2022). Used its discussion of the $d$-wave region, intertwined stripe/pairing order, and finite-temperature stripe-versus-uniform competition to cross-check the open-problem framing. Read LeBlanc et al. (Physical Review X 5, 041041, 2015) for multi-method and extrapolation caveats.
5. Checked Qin et al. (Physical Review X 10, 031016, 2020) as the original $t'=0,\delta=1/8$ stripe baseline. Checked Xu et al. (Science 384, eadh7691, 2024): their DMRG/AFQMC result is a ground-state pairing dome and stripe coexistence, and the paper says it does not predict transition temperatures.
6. Checked Jiang, Devereaux, and Kivelson's eight-leg cylinder paper. Corrected the local citation to its 2026 journal publication (*npj Quantum Materials* 11, 80), while retaining its 2025 arXiv submission date. Its ground-state results leave finite-temperature BKT unresolved. Checked Wang and Devereaux (arXiv:2510.16616) and marked it as an electron-doped methodological neighbor because the present task fixes hole doping.
7. Fixed the proposal's thermodynamic target and parameter box at $U/t=8$, $-0.25\le t'/t\le0.25$, $0.05\le\delta\le0.25$. Defined pair-phase helicity-modulus normalization and the $2T/\pi$ jump; required nonzero-area evidence for a positive claim and full-box coverage for a negative one. Added explicit treatment of the threshold/equality case as partial.
8. Red-teamed the checker. An independent read found a use-before-assignment error that crashed valid submissions, a false joint-BKT path combining different sizes, insufficient twist sampling, and metadata-only coverage claims. Replaced the scoring path with strict coordinate joins, multiple symmetric twist magnitudes, uncertainty-aware pair fitting, integer canonical particle counts, a tested exact small-cluster reference, and structural checks for matched charge/spin data. Independently assembled the (2\times2) reference in a full spin-orbital Fock basis and diagonalized it with NumPy; energy and double occupancy agreed with the checker to displayed precision. The result is explicitly only a reproducibility/completeness check.
9. Built synthetic positive data and negative controls for one-size BKT matching, one twist magnitude, a partial-box upper-bound declaration, zero competing-order channels, a changed canonical sector across twists, and a wrong small-cluster reference. Ran `python3 -m unittest discover -s checker/tests -v`; all eight tests passed. Ran `python3 -m py_compile checker/check.py` successfully.
10. Prepared the public issue using the official `Submit a problem` structure, contributor line, confirmation fields, license terms, materials link, and AI-assistance disclosure. The local materials remain in this isolated directory.

The entries give the actual reasoning and findings in sequence, but are not a substitute for a full raw Codex-session export. No exact tool-call times are invented.

## Source log

- Arovas et al.: https://doi.org/10.1146/annurev-conmatphys-031620-102024
- Qin et al. review: https://doi.org/10.1146/annurev-conmatphys-090921-033948
- LeBlanc et al.: https://doi.org/10.1103/PhysRevX.5.041041
- Qin et al. ground-state benchmark: https://doi.org/10.1103/PhysRevX.10.031016
- Xu et al.: https://doi.org/10.1126/science.adh7691
- Jiang et al.: https://doi.org/10.1038/s41535-026-00910-7
- Wang & Devereaux preprint: https://arxiv.org/abs/2510.16616
