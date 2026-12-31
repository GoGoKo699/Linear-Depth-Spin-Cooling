# Reproducing the checks

Test all five-bit offsets and both target values with explicit Fourier and rotation
matrices.

## Run locally

From the project root in a Python 3.12 environment, install the
[tested dependencies](requirements.txt) and run [the program](check.py). The calculations
need no data files.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Comparison

The program builds the Fourier addition and the target rotations as matrices. It tests
every offset, both target bits and every promised weight for 11 data bits, a five-bit
borrowed register and bin width three. It predicts the output directly from the majority
of the original data and checks the complete target and counter basis outcome.

## What to expect

Maximum probability error below 2 × 10⁻¹² on the promised weights. The check leaves the
ambiguous weights unconstrained and makes no claim about hardware noise or the asymptotic
exponent.

The [proof](../science/README.md) gives the full validity conditions.

[Project overview](../README.md) · [Learning map](../learning/README.md)
