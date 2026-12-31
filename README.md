# LeanRydbergDerivation

A Lean formalization of two prepared live radial binding-frequency readouts on
one exact quiet weak point-source history of the centered reciprocal cubic-lattice
update. The native probe retains both coupled transverse fields, including the
regulator phase correction. For every positive slow-time observation duration,
the accepted theorem constructs a common weak-source refinement and two distinct
radial preparations. Each binding-scaled phase limit is established first; the
ratio of the second to the first tends to one quarter.

The result concerns prepared weak-source transverse first variations, not
stationary eigenmodes at fixed nonzero strength, nonlinear self-binding,
absolute physical frequencies, a full hydrogen spectrum, or experimental data.

- [Derivation stages and proof boundaries](DERIVATION.md)
- [Exact two-field tangent](LeanRydbergDerivation/NativeProbe.lean)
- [Source and occupied frequency readout](LeanRydbergDerivation/SourceReadout.lean)
- [Scalar radial reference](LeanRydbergDerivation/RadialReference.lean)
- [Accepted exact live binding theorem](LeanRydbergDerivation/RadialLivePreparation.lean)
- [LeanPool acceptance, scope, owner restoration and licensing](LEANPOOL_ACCEPTANCE.md)

Use `python verify.py` to build and audit the pinned project. In
C19Workspace use its exact-pin cache preflight and pass
`--packages=.lake/package-overrides.json` to the verifier.
`python experiments/refinement.py` runs the numerical controls with
NumPy and SciPy.

> [Support independent mathematical research](https://emergentphysicslab.com/sponsor)

## Research preprint

- [Published preprint v1.0](https://doi.org/10.5281/zenodo.25766725) and [concept DOI](https://doi.org/10.5281/zenodo.25766724).
- [Manuscript archive](paper/README.md).
- [LeanPool accepted proof #1762](https://github.com/LeanPool/lean-pool/pull/1762) and [exact submitted source](https://github.com/gpartin/lean-pool/tree/32656da3314722e1e2a89b58b7b44b33e08bad27). The submission was open at first-edition publication and merged December 31, 2026. [Exact accepted source](https://github.com/LeanPool/lean-pool/tree/2724aeef9140eb6dd9a432b948802e91edb0fc1a/LeanPool/C19RydbergBinding). Formal LeanPool acceptance is not journal peer review or experimental confirmation.
