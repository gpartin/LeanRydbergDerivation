# LeanPool acceptance and owner proof restoration

The [LeanPool PR #1762](https://github.com/LeanPool/lean-pool/pull/1762) merged on December 31, 2026 at 21:53:34 UTC. This is formal LeanPool acceptance, not journal peer review or experimental confirmation.

- [Exact accepted production source](https://github.com/LeanPool/lean-pool/tree/2724aeef9140eb6dd9a432b948802e91edb0fc1a/LeanPool/C19RydbergBinding)
- [Exact accepted head](https://github.com/LeanPool/lean-pool/commit/735435d6d4f51e637e1f08ddcf6dd855d8fa2714)
- [Exact historical submitted source cited in preprint](https://github.com/gpartin/lean-pool/tree/32656da3314722e1e2a89b58b7b44b33e08bad27)
- [Historic public owner baseline immediately before restoration](https://github.com/gpartin/LeanRydbergDerivation/tree/dd2eaefc94c12237be9aa670d63c171ad828ad7e) (not a retroactive paper source pin)
- [Immutable original preprint v1.0](https://doi.org/10.5281/zenodo.25766725)

## Proof scope and provenance

The preprint cites the exact original submitted head; it does not give an immutable owner revision for the live chain. At the time of this backport the public owner repository contained the original three baseline modules, while LeanPool included all 27 production modules. We restore the 24 missing production modules from the accepted snapshot and keep the original owner declarations, including its separate Schrödinger constant-coefficient readout. The accepted source's eleven changed production files relative to the preprint submission differ only in Lean 4.37 compatibility: updated Mathlib coercion, exponential and monotone power lemmas plus line wrapping. Sixteen other files are byte-identical. The accepted theorem statements are unchanged. Package imports are remapped to the pinned owner Core and Gravity modules; the owner uses its existing module convention. The LeanPool root, challenge `sorry` scaffolding, generated import index, and submission wrapper are not copied. Original full source and its license remain accessible above.

Main theorem: `Rydberg.Quiet.quiet_point_source_live_binding` in `RadialLivePreparation.lean`. For each positive slow-time duration the theorem constructs a common exact weak-source history family, shared observation schedule and two distinct prepared radial modes. The full two-component transverse first variation and live regulator phase correction give individual binding-scaled frequency limits, then their ratio tends to one quarter. No ratio is supplied to the evolution or readout. This does not prove absolute physical frequencies, stationary fixed-source eigenmodes, the full hydrogen spectrum, nonlinear self-binding, or physical validation. The existing three archive files, title, license and exact preprint DOI remain unchanged.

## Credit and licensing

Original owner baseline source remains MIT-licensed under [LICENSE](LICENSE). The restored accepted production files retain their original LeanPool Apache-2.0 source notices; [the Apache-2.0 text](LICENSES/Apache-2.0.txt) accompanies these files. G. D. Partin directed the mathematical investigation and reviewed its scope; ChatGPT and Codex assisted formalization and the downstream port. Vasily Ilin completed the downstream formalization metadata ([32656da](https://github.com/LeanPool/lean-pool/commit/32656da3314722e1e2a89b58b7b44b33e08bad27)). The final compatibility-only changes were committed under G. D. Partin's author identity ([3ac182f](https://github.com/LeanPool/lean-pool/commit/3ac182fda5d0d4b6be19c84276417fb8334bf27f), [af9a3b4](https://github.com/LeanPool/lean-pool/commit/af9a3b47a068b1189948a4a7873679d965dcb635), [735435d](https://github.com/LeanPool/lean-pool/commit/735435d6d4f51e637e1f08ddcf6dd855d8fa2714)).
