# Guided waves with a spectral zero

Does every small finite-energy state of a line mode coupled to a planar field scatter freely at the cubic coefficient 629/12? See [proof.pdf](proof.pdf) for the question and partial results. The construction at infinity and the response of free input waves leave general interacting initial states open.

## Reproduction

Run **sh run.sh** here with Python assertions enabled. Compare with output.txt. The checks use Python 3.12.3, python-flint 0.9.0, SymPy, NumPy and SciPy. Run **python3 -B figure.py** with Matplotlib to generate response.png. Compile proof.tex twice using pdfLaTeX and newtx.

## Verifier format

Run **python3 -B verify.py bounds.json**. The record is a JSON array of four integers in this order.

1. Number of equal subintervals of [0,2], between 8 and 65536.
2. Proposed strict lower bound on the uniform-rapidity benchmark, in thousandths.
3. Proposed strict upper bound on that same benchmark, in thousandths.
4. Proposed strict upper bound on the universal envelope maximum, in thousandths.

The last three entries must be strictly increasing, positive and below one million. The checker uses real ball arithmetic at 144 bits. Section 12 gives the analytic reduction required for interpreting its result. Rejection can also indicate an inconclusive mesh. This checks only the prescribed numerical bounds. It does not verify a solution of the coupled equations.

## Further files

- symbolic.py checks the spatial moments, the two leading harmonics and the sign-dependent mass identities.
- controls.py exercises ten negative cases.
- independent.py checks the Gaussian transform and integrates the outgoing spectral density directly without interval certification.
- audit.md lists scope and limitations. The development record is in log.md and actions.jsonl.

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally as proposers, 50% each, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with research, derivations, checks, programming, graphics and writing.

Original text, data and figures are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
