# Negative-heat and independent Hurwitz-kernel checks

These standalone programs were AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode on 1 December 2026. No separate effort setting was exposed. They are dedicated to the public domain under CC0 1.0. No data downloads, network access, source archive, or historical output receipt is needed.

## Runtime and execution

The recorded environment is Python 3.12.14, SymPy 1.14.0, mpmath 1.3.0, and NumPy 2.3.5. The adjacent requirements file lists the three Python packages. Copy either program into an empty working directory and execute it with Python. Each writes a prefixed JSON file into the current directory.

```
python SER_ALPOGE_I_ZEROS_papers_heat_checks.py
python SER_ALPOGE_I_ZEROS_papers_hurwitz_kernel_identity_check.py
```

The negative-heat program also accepts `--output FILE`.

## Mathematical scope

**Negative heat checks** performs 294 checks with 14 deliberately false controls. Exact differentiation verifies polynomial heat evolution and both Hermite displacement coefficients. Exact real-root isolation checks the Hermite cases. Numerical calculations test finite persistence disks, the cosine-window integrals, the Gaussian pole profile, and finite occurrence counting. The numerical witnesses are not interval certificates. This program does not prove the asymptotic pair-correlation inputs, regenerate published semidefinite certificates, locate the astronomical zeros in the recurrence proof, or decide zeta simplicity.

**Independent Hurwitz kernel check** was written by a nonauthor reviewer directly from the displayed rational kernels and inverse-Laplace vertex formula, without reading the producing square-mollifier checker. It performs exact Taylor division, reconstructs the 62-monomial polynomial kernel, verifies all six tensor Bernstein minima, computes the beta integral, and checks the final strict rational gap and conservative density constant. Four false controls are rejected. This program checks the finite algebra in A047; it does not reprove the imported analytic mean-value theorems.

The clean-replay receipt records runs from newly created empty directories containing only the selected delivered code. Output hashes are compared against the delivered JSON, and the original program hashes are recorded. An execution receipt is a finite check of the specified scope, not a proof review of the entire paper.

The final fresh executions are recorded in `SER_ALPOGE_I_ZEROS_papers_final_heat_replay_receipt.json` and `SER_ALPOGE_I_ZEROS_papers_final_kernel_replay_receipt.json`. These add the exact argument vector, executable, initially empty directory and one-file input manifest, runtime versions, complete diagnostic streams, final manifest, and current output comparison. Both runs passed and reproduced the delivered JSON bytes exactly. The earlier receipt is retained unchanged; its omitted argument vector has not been reconstructed retrospectively.
