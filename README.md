# Linear-depth spin cooling

**Can a line of warm qubits cool one of its own spins exponentially well?**

**Yes.** For every fixed bias toward the ground state, a family of linear-depth circuits
approaches the best possible exponential decay of the final excitation probability. The
circuit borrows a register whose initial contents can be arbitrary.

```math
\sup_{0\lt C\lt \infty}\liminf_{n\to\infty}-\frac{\ln e_n(C)}{n}=D(1/2\Vert p).
```

Here $`e_n(C)`$ is the least endpoint excitation probability at depth at most $`Cn`$ on
$`n`$ independent equal thermal spins with excited population $`0\lt p\lt 1/2`$. The
constant $`C`$ can grow with the desired accuracy in the exponent. Any sublinear depth
gives zero exponent.

Exact controlled phases and arbitrary nearest-neighbor gates are allowed. No bath, new
qubit, clean input, intermediate measurement or reset enters the construction.

## What survives if the counter starts in the wrong state?

A modular counter started in an unknown state reports a shifted weight. Test the offset
before the addition and the shifted result afterwards. Two conditional rotations give a
flip precisely when both tests hold. The uncertainty can then be confined to a narrow
band of weights around half filling.

## Read the argument

- [Model, main result and example](science/README.md)
- [The unrestricted benchmark and the depth lower bound](science/limit.md)
- [How to compare a weight using an uninitialized register](science/comparator.md)
- [Learning map and guided reading](learning/README.md)
- [Related results and bibliography](references/README.md)
- [Question index](llms.txt)

## Reproduce the checks

Test all five-bit offsets and both target values with explicit Fourier and rotation
matrices. Run these commands from the project root with Python 3.12.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

See the [verification guide](verification/README.md) for the comparison and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
