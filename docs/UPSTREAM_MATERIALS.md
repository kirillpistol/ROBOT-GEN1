# Green research materials register

Review date: 2026-12-25. This register records public research references,
not imported dependencies or validated compatibility.

| Source | Reviewed material | GEN1 disposition |
|---|---|---|
| [GreenVLA](https://github.com/greenvla/GreenVLA) | See [prior source snapshot](GREENVLA_COMPATIBILITY.md) | Documentation reference |
| [GreenVLA collection](https://huggingface.co/collections/SberRoboticsCenter/greenvla) | Public collection contains a research paper and model checkpoints | Reference only; no model artifacts imported |
| [GreenSim](https://github.com/greenvla/GreenSim) | Public project overview and repository LICENSE | Reference only; no simulator runtime imported |

The GreenSim public overview describes a manipulation research environment
based on Isaac Lab / Isaac Sim, with Docker and CUDA-capable GPU requirements.
Assets and benchmark data are separately distributed. The collection of model
checkpoints is not itself a training dataset.

## Reviewed GreenSim source snapshot

- Repository commit: `2b56daef02d71b7a97ad14fab6e1df1210a2be43` (master).
- [LICENSE](https://github.com/greenvla/GreenSim/blob/2b56daef02d71b7a97ad14fab6e1df1210a2be43/LICENSE): MIT, copyright 2026 Sber Robotics Center.
- LICENSE blob: `c718903675cdd9d2a8a4582315a280d5fed7cb46`.
- Project overview reviewed through the public GitHub page; a direct README read was unavailable.
- The collection was reviewed as public metadata, not as immutable model or data snapshots.

## Rights and evidence

The repository code license is not evidence that every external model, dataset
or simulator asset has the same license. Source identifiers, applicable rights,
and provenance of any such artifact remain unverified. No artifact was downloaded,
executed, incorporated, or used to train a model. No upstream benchmarks are
represented as GEN1 results.

The local [QA container](CONTAINER_QA.md) is independent of GreenSim and does not
contain simulation, model training, equipment interfaces or upstream assets.

## Technical publication review

Reviewed on 2026-12-25:

- [Green-VLA research paper, arXiv:2602.00919v2](https://arxiv.org/abs/2602.00919v2), revised 2026-03-07. The authors describe staged training, a shared representation across different robot types, and approximately 3,000 hours of demonstrations. These are reported research properties, not GEN1 test results.
- [GreenVLA 2.0 research page](https://greenvla.github.io/greenvla-2.0/), dated November 2026. A second-generation research architecture is described. No checkpoint identified as GreenVLA 2.0 was visible in the reviewed [public model listing](https://huggingface.co/SberRoboticsCenter/models) on the review date; this does not establish availability elsewhere.

### Compatibility boundaries

A simulator integration interface, a model-specific input example, and a physical robot SDK are distinct contracts. An example in one model's documentation is not proof of compatibility with another model, simulator version, or hardware revision. A new model generation must not be assumed to be a drop-in replacement for the old one.

Neither the papers nor the reviewed listings establish an authorized physical robot installation interface for GEN1. Any future compatibility claim needs explicit evidence of the supported platform, version, rights, independent safety assessment, and manufacturer-authorized access.

GEN1 remains a local read-only documentation and software QA workspace. No upstream network protocol, external model execution, movement-command interface, dataset ingestion, or device adapter has been implemented. Published research outcomes will remain separate from GEN1's own software test record.
