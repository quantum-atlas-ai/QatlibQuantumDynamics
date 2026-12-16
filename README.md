# Open-system dynamics and control

[简体中文](README.zh.md) · [Planning and receipts](https://github.com/quantum-atlas-ai/QatlibQuantumDynamics/issues) · [Apache-2.0](LICENSE) · [NOTICE](NOTICE)

Non-Markovian processes, control, feedback, quantum thermodynamics and speed limits. The [scope](workflow/scope.json) assigns 1,031 [candidate papers](workflow/candidates.csv) to this repository. None have been admitted or registered. The Lean root has no domain declarations. Batch 131 is the final audit.

We formalize original research papers. Reviews, surveys, tutorials, lecture notes and textbooks help locate primary sources. They remain available for citation and do not count as new formalization targets.

The 103 C09 candidates are already in batches 118–130. For C09 #7, batch 118, reconcile [MixedStartQsl18](https://github.com/quantum-atlas-ai/qatlib-metadata/blob/d8d189276c3e11fe328f5908eab90ef652e12d97/metadata/papers/MixedStartQsl18.json) with its 8 claims and 11 theorem bindings before admission. Preserve the original proof and source digest.

| Group | Topic | Candidates | Batches |
|---|---|---:|---:|
| C12 | Non-Markovianity and information backflow | 103 | 1–13 |
| C18 | Continuous monitoring, trajectories and feedback | 103 | 14–26 |
| C15 | Optimal control and pulse design | 103 | 27–39 |
| C13 | Spin-boson environments and dephasing | 103 | 40–52 |
| C14 | Dynamical decoupling and noise filters | 103 | 53–65 |
| C16 | Shortcuts to adiabaticity | 103 | 66–78 |
| C17 | Zeno dynamics and repeated measurements | 103 | 79–91 |
| C19 | Work statistics and fluctuation relations | 104 | 92–104 |
| C20 | Thermal machines and batteries | 103 | 105–117 |
| C09 | Quantum speed limits | 103 | 118–130 |

## Paper review

From the repository root, use Python 3.11 or later. Batches preserve the source order within each group and contain at most eight works. Only pinned editions with verified digests can be downloaded. The [admission list](workflow/admitted.json) is empty, so the download command makes no requests and writes no files.

```sh
python3 -B scripts/fetch_papers.py --check
python3 -B scripts/fetch_papers.py --list --batch 1
python3 -m venv .paper-tools
. .paper-tools/bin/activate
python -m pip install 'qatlas-cli==0.34.0'
python -B scripts/fetch_papers.py --download .papers --batch 1
```

## Independent build

Use Lean 4.35.0. The only direct dependency is [Qatlib v2026.12.10](https://github.com/quantum-atlas-ai/qatlib/releases/tag/v2026.12.10). The [baseline](workflow/baseline.json) records Metadata v2026.12.10 and the template revision. Other domain repositories are not required.

```sh
python3 -B scripts/check.py lint
python3 -B scripts/check_work_identities.py
python3 -B scripts/export_metadata.py
```

Automatic checks cover the roster, package lock and source binding. The empty root imports no Qatlib modules and needs no Qatlib artifacts. Run the optional Lean check in the [workflow](.github/workflows/verify.yml) to verify the root and its import. Before admitting papers, enable source retrieval for fixed editions, a full build, lint, consumer tests, axiom checks, compiled declaration export and paper review.
