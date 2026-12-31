# Learning map

Can a line of warm qubits cool one of its own spins exponentially well?

The first 11 questions connect populations, circuit locality and reversible arithmetic.
The next 19 turn these ingredients into a comparator and recover the thermal error
exponent.

## Guided reading

Ronald de Wolf,
[Quantum Computing: Lecture Notes](https://arxiv.org/pdf/1907.09415v6#page=43) (2026),
Sections 1.2–1.4 and 4.4–4.5.

Read Sections 1.2–1.4 for basis populations, projective outcomes and elementary gates.
Sections 4.4–4.5 turn a positive-sign discrete Fourier transform on a binary register
into a circuit. Here its dimension is M, and the phase at Fourier label j records the
integer weight u. Applying the inverse transform adds u modulo M. The challenge is that
the original register contains an offset d. The project compares two circular intervals
and uses noncommuting controls to make the decision valid for every d far from the
threshold.

[Read the model and example](../science/README.md) ·
[Find the sources](../references/README.md)

## Background

### M01 · What does a cooling success mean?

Identify zero as the target energy outcome and p as the initial excited population.

Start here · [Model and result](../science/README.md)

### M02 · Why do populations suffice at the input?

Express the product state as a classical mixture of computational strings and keep its
weights through unitary evolution.

Builds on M01 · [Model and result](../science/README.md)

### M03 · How does a string get its weight?

Compare probabilities at successive excitation counts and use the fixed bias to order the
eigenvalues.

Builds on M02 ·
[The unrestricted benchmark and the depth lower bound](../science/limit.md)

### M04 · What constrains a final one-spin measurement?

Pull the ground projector back through a circuit and keep its rank fixed at half the
Hilbert dimension.

Builds on M02 ·
[The unrestricted benchmark and the depth lower bound](../science/limit.md)

### M05 · What can a global unitary achieve?

Fill that subspace with the most probable strings and share the ties evenly.

Builds on M03, M04 ·
[The unrestricted benchmark and the depth lower bound](../science/limit.md)

### M06 · How does a binomial tail cost scale?

Use one boundary shell for a lower bound and the exponential bound for the opposite
direction.

Builds on M05 ·
[The unrestricted benchmark and the depth lower bound](../science/limit.md)

### M07 · Which input spins can influence the endpoint?

Trace the support of a local measurement back one layer at a time to price the usable
sample.

Builds on M04, M06 ·
[The unrestricted benchmark and the depth lower bound](../science/limit.md)

### M08 · What can a reversible XOR record?

Distinguish an unchanged control from changed data and see why an initialized target is
unnecessary.

Builds on M02 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M09 · How does a binary register represent a cyclic shift?

Translate addition of an integer into a diagonal phase on Fourier labels.

Builds on M08 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M10 · Which gates need to meet on the wire?

Resolve the phase into bit pairs and count local crossings on a line.

Builds on M09 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M11 · What must a successful construction accomplish?

Connect the global exponent to the linear travel time available for an entirely
reversible decision.

Builds on M06, M07, M10 · [Model and result](../science/README.md)

## Developing the result

### M12 · Why borrow a counter from the sample?

Account for the logarithmic loss of data and keep its unknown offset explicit.

Builds on M08, M11 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M13 · Why choose an odd number of data spins?

Remove ties from the majority decision and separate the target from the sample.

Builds on M12 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M14 · What does the XOR with the target do?

Turn a low data weight into a high transformed weight exactly when the target started
excited.

Builds on M08, M13 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M15 · Which weight errors are affordable?

Confine possible mistakes to original weights above a boundary slightly below one half.

Builds on M14 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M16 · Why can a direct modular comparison fail?

Trace how an unknown offset can wrap a high weight around the end of the counter.

Builds on M12, M15 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M17 · How much offset information is necessary?

Partition the entire circle into integer intervals of bounded width and label the
interval containing the input.

Builds on M16 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M18 · How is a translated interval tested?

Derive the circular acceptance range from the lowest offset plus threshold and highest
offset plus maximum count.

Builds on M17 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M19 · What prevents a low weight from passing after wraparound?

Compare the negative wrapped residue with the largest accepted value using the chosen
modulus.

Builds on M18 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M20 · Why can both control predicates be uncomputed?

Identify the data and borrowed bits preserved independently of later rotations of the
target.

Builds on M14, M18 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M21 · How can two conditional rotations implement an intersection?

Cancel the inverse pairs when either condition fails and evaluate the Pauli conjugation
when both hold.

Builds on M20 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M22 · Why does one bin decide the outcome?

Use disjoint first predicates and intact offsets to exclude multiple active flips.

Builds on M19, M21 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M23 · Do the phases of the flips change the error?

Follow a single basis string through the monomial operation before averaging over the
diagonal input.

Builds on M22 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M24 · How is a complete weight added and undone?

Split the Fourier phase over transformed data bits and reverse every step after the
interval control.

Builds on M09, M20 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M25 · What is the routing time for one addition?

Move contiguous registers through each other in parallel, then restore the original
positions.

Builds on M10, M24 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M26 · How expensive is each interval predicate?

Split a circular interval into prefixes and compile the necessary multiple controls on
the end register.

Builds on M17, M24 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M27 · Why does the number of comparisons stay bounded?

Hold the fractional bin width fixed as the sample grows and charge every sweep.

Builds on M25, M26 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M28 · Which tail bounds the constructed error?

Apply the binomial estimate to the retained data and observe that their fraction tends to
one.

Builds on M15, M23, M27 ·
[How to compare a weight using an uninitialized register](../science/comparator.md)

### M29 · Which limit recovers the benchmark?

Take large sample size first, then the supremum over finite depth factors as the bins get
narrower.

Builds on M06, M28 · [Model and result](../science/README.md)

### M30 · What is established at linear depth?

Reconcile the propagation lower bound with the attainable exponent family while retaining
exact-gate and fixed-bias assumptions.

Builds on M07, M27, M29 · [Model and result](../science/README.md)

[Reproduce the checks](../verification/README.md) · [Project overview](../README.md)
