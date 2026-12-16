# OpenPhysics-Bench 与 Physics Commons 去重审查

**审查日期：** 2026-12-16（Asia/Shanghai）  
**OpenPhysics-Bench 清单：** [官方 `tasks.tsv`](https://github.com/OpenRSI-Foundation/openphysics-bench/blob/main/tasks.tsv)，当前列出 50 道题。下表逐条比对题名和目标。  
**Commons 关键词复核：** GitHub issues 搜索 `Hubbard`、`square-lattice Hubbard`、`doped Hubbard`、`high-temperature superconductivity`、`BKT Hubbard`、`Kondo`、`Mott`、`Heisenberg`。

## 50 道 OpenPhysics-Bench 题目

| # | 题目 | 与候选题的关系 |
|---:|---|---|
| 1 | Absolutely maximally entangled states in open cells of the AME table | 无直接重叠：纠缠态存在性。 |
| 2 | Positive quantum capacity of the BB84 and 2-Pauli channels at higher noise | 无直接重叠：量子信道容量。 |
| 3 | Distance bounds for the bivariate bicycle code [[360,12]] | 无直接重叠：量子码距离。 |
| 4 | Local fermion-to-qubit encodings on the cubic lattice: fewest qubits per mode at Pauli weight 4 | 方法邻接：费米子编码；不是 Hubbard 相或超导问题。 |
| 5 | Hubbard model encoding: minimum total Pauli weight without ancillas | **最接近的 Hubbard 题**：优化量子模拟编码成本；不计算 Hubbard 物理、基态相图或 (T_c)。 |
| 6 | Distilling noisy T-type magic states below the Bravyi-Kitaev threshold | 无直接重叠：魔态蒸馏。 |
| 7 | Bilinear complexity of physics algebras: tensor rank of multiplication | 无直接重叠：代数复杂度。 |
| 8 | Better qubit stabilizer codes for open cells of the code table | 无直接重叠：量子码。 |
| 9 | Stabilizer rank of many copies of the face magic state | 无直接重叠：量子线路经典模拟。 |
| 10 | Graph realizations of three six-party “mystery” entropy rays | 无直接重叠：全息熵锥。 |
| 11 | Stabilizer rank of many copies of the T state | 无直接重叠：量子线路经典模拟。 |
| 12 | Certified capacity at substantially higher Pauli noise | 无直接重叠：量子信道容量。 |
| 13 | Improve a universal upper bound on quantum backflow | 无直接重叠：单粒子量子动力学。 |
| 14 | New facets of the seven-party holographic entropy cone | 无直接重叠：量子引力/纠缠几何。 |
| 15 | Rigorous lower bound for the pyrochlore Heisenberg antiferromagnet | **自旋强关联邻题**：三维受挫磁体的能量严格下界；不是掺杂电子模型或超导温度。 |
| 16 | Lowest-density strictly jammed packings of equal spheres (and disks) | 无直接重叠：粒子堆积。 |
| 17 | Dense Kuramoto networks that do not synchronize | 无直接重叠：经典振子网络。 |
| 18 | Rigorous lower bound for the site percolation threshold of the square lattice | 无直接重叠：渗流。 |
| 19 | Low-autocorrelation sequences in the Bernasconi model | 无直接重叠：离散优化/自旋玻璃类模型。 |
| 20 | Quantitative permanental dominance on real rank-two Gram matrices | 无直接重叠：矩阵不等式。 |
| 21 | Triangular-lattice Heisenberg antiferromagnet, 12×12 open cluster: lowest MPS energy at bond dimension 1024 | **自旋强关联邻题**：给定有限簇和 bond dimension 的变分能量记录；不问电子掺杂或有限温相。 |
| 22 | The Kelvin problem: equal-volume foams with less surface area | 无直接重叠：泡沫几何。 |
| 23 | Kissing numbers in dimensions 5–11: find more touching spheres | 无直接重叠：球面码/几何。 |
| 24 | Global minima of Lennard-Jones and short-range Morse clusters | 无直接重叠：经典原子团簇。 |
| 25 | Tammes problem: spread N points on the sphere as far apart as possible | 无直接重叠：球面码。 |
| 26 | Densest packing of congruent regular tetrahedra | 无直接重叠：几何堆积。 |
| 27 | Thomson problem for large N: lower the best known energies | 方法上相似于多体能量优化；无 Hubbard 电子结构重叠。 |
| 28 | Prove optimality in the Thomson problem for N=9 and N=10 electrons | “电子”只是经典点电荷；无量子强关联重叠。 |
| 29 | Drum shapes with the lowest k-th Dirichlet eigenvalue | 无直接重叠：谱几何。 |
| 30 | Chaos in the Hénon–Heiles system at low energy | 无直接重叠：经典混沌。 |
| 31 | Equilibrium points of a few point charges (Maxwell's problem) | 无直接重叠：静电与代数几何。 |
| 32 | Computer-assisted proofs of periodic orbits of the planar three-body problem | 无直接重叠：天体力学。 |
| 33 | Nonlinear stability of a three-body choreography | 无直接重叠：天体力学。 |
| 34 | Central configurations of 8 equal masses in the plane | 无直接重叠：天体力学。 |
| 35 | Lower bounds on the finite-N Lieb–Oxford constant | 电子关联的数学邻接，但目标是普适能量不等式，不是 Hubbard 相结构或超导。 |
| 36 | Reconstruct a stellarator boundary with sixteen coils | 无直接重叠：等离子体工程。 |
| 37 | More compact causal elastic stars | 无直接重叠：广义相对论/致密星。 |
| 38 | A more efficient no-slip spherical dynamo | 无直接重叠：磁流体动力学。 |
| 39 | Certified global stability of 2D plane Couette flow | 无直接重叠：流体稳定性。 |
| 40 | Optimal wall-to-wall heat transport by steady two-dimensional flows | 无直接重叠：流体热输运。 |
| 41 | Dipole polarizabilities of the two lowest triplet states of beryllium | 多体电子计算方法邻接；不是格点强关联问题。 |
| 42 | Fewest arithmetic operations for the six-gluon squared matrix element | 无直接重叠：QCD 计算复杂度。 |
| 43 | Rigorous bootstrap bounds on the plaquette of 4D SU(2) lattice Yang-Mills theory | 格点场论方法邻接；规范理论而非电子 Hubbard 模型。 |
| 44 | Short amplitude-robust global Rydberg CZ gates | 无直接重叠：量子控制。 |
| 45 | Benzene: the most compact variational wavefunction with at most one million determinants | **电子相关计算邻题**：固定分子和基组下优化 CI 波函数/能量；不问热力学极限或超导。 |
| 46 | Quantitative universal recovery in Lean | 无直接重叠：量子信息定理形式化。 |
| 47 | Following a slowly driven quantum eigenspace | 无直接重叠：量子绝热定理。 |
| 48 | Dissipation and fluctuations of stationary jump currents | 热力学/涨落理论邻接；不是电子强关联模型。 |
| 49 | Critical-coupling vortices on the plane | 无直接重叠：Abelian-Higgs 涡旋。 |
| 50 | Magnetic helicity in the weak ideal limit | 无直接重叠：理想磁流体。 |

## Physics Commons 邻题

| 条目 | 现有目标 | 区别 |
|---|---|---|
| [PC-5](https://openrsi.foundation/openrsi-physics/#commons/p/PC-5) | Hubbard 费米子到量子比特映射的 Pauli-weight 编码成本 | 只优化表示复杂度，不研究 Hubbard 模型的物理相或转变温度。 |
| [PC-452](https://openrsi.foundation/openrsi-physics/#commons/p/PC-452) | 二维 nematic quantum critical point 附近的配对竞争 | 关注临界涨落附近的配对机制，非固定的排斥 Hubbard Hamiltonian 参数盒与有限温 BKT 尺度。 |
| [#299](https://github.com/OpenRSI-Foundation/physics-commons/issues/299) | 对称单杂质 Anderson 模型 Kondo crossover 中的 coherent-transport thermodynamic uncertainty relation | 杂质稳态输运的 (I,S) 不等式；不问二维晶格相图、超导序或 (T_{\rm BKT})。 |
| [PC-476](https://openrsi.foundation/openrsi-physics/#commons/p/PC-476) | 三维紧束缚体系中 (T_c) 的普适严格上界，涵盖广泛相互作用/声子耦合 | 维度为三维且目标为跨模型的一般上界；本候选固定二维排斥 Hubbard 参数盒，求 (d)-波 BKT 转变。 |
| [#38](https://github.com/OpenRSI-Foundation/physics-commons/issues/38) | 方格自旋 (1/2) (J_1-J_3) 反铁磁体基态能量是否有 kink | 自旋模型和量子相变诊断；没有载流子掺杂/超导。 |
| [PC-4491 challenge #597](https://github.com/OpenRSI-Foundation/physics-commons/issues/597) | 单空穴方格 Mott 反铁磁体的准粒子 residue；条目现处于争议/来源挑战 | 单空穴、零密度极限的 t-J 谱权；与有限空穴掺杂、有限温 (T_{\rm BKT}) 不同。 |

## 结论

在当前 OpenPhysics-Bench 50 题和上述 Commons 搜索结果中，没有发现同一题面或同一评分目标。最需要在投稿时主动区分的是 PC-5（Hubbard 编码）、PC-452（nematic 临界附近配对竞争）和 PC-476（一般三维 (T_c) 上界）；它们都不研究本题固定参数盒中的热力学有限温方格 Hubbard (d)-波 BKT 相。

