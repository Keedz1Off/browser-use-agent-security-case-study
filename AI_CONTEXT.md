# AI context: Browser Use

Reviewed documentation snapshot: 2026-12-04. Read `GUIDE.md`, `MATRICES.md`, `README.md`, and the linked source/evidence before making a claim.

- Classification: Locally reproduced navigation-policy defect.
- Recorded observation: A policy error coexisted with a request at the excluded local receiver.
- Current CI mode: Saved evidence + synthetic oracle checks.
- Limits: Прямой локальный вызов инструмента. Цепочка вредоносная страница → реальная модель → защищённый ресурс и эксплуатируемый SSRF не установлены.
- Catalog source snapshot: `18decd2f614e7a5576dfa2c85c65a71979571774`; target revisions are recorded separately in the case.
- Main method and full portfolio state: https://github.com/Keedz1Off/MatrixBound/blob/main/AI_CONTEXT.md
- The existing boundary graph is a group/index visualization. Colors do not denote outcomes; edges are not execution-order proof.

This file is not a live run result. Inspect current HEAD and Actions for a new execution claim. Preserve historical evidence and distinguish local fixes, known bugs, original findings and seeded faults. Refresh the readable matrix view with `python scripts/render_matrix_view.py`; check it using `--check`.
