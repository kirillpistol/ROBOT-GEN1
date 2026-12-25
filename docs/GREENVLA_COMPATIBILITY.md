# GreenVLA — Public research reference

GEN1 release 0.1.3 | reviewed 2026-12-25

## Reviewed source snapshot

| Item | Identifier |
|---|---|
| Repository | [greenvla/GreenVLA](https://github.com/greenvla/GreenVLA) |
| Public commit | [2a2439cc1fb8c5e7bb03b0e61aa91f1b32152d00](https://github.com/greenvla/GreenVLA/commit/2a2439cc1fb8c5e7bb03b0e61aa91f1b32152d00) |
| README blob | 6057472e405bf59d351cffaf4efd190bc8e4e442 |
| LICENSE blob | d2c295d675fee06a6c9d10423db02e5aa5533f39 |

The public README and LICENSE were read at this commit. No repository code,
models, checkpoints, data or examples were imported or executed.

## Architecture comparison

The upstream README describes a research vision-language-action model, staged
research evaluations, published model variants, and a codebase derived from
LeRobot. It does not establish an operating-system installation procedure for
a physical Green platform, a verified equipment interface for GEN1, or safety
approval.

| Area | GreenVLA at a high level | GEN1 disposition |
|---|---|---|
| Research model | Multimodal robotics research | Reference only; no model connected |
| Evaluation | Research-specific benchmarks | Keep external benchmark results separate from GEN1 software QA |
| Software environment | Python-based research software | GEN1 keeps its existing local dependency-free demonstration |
| Licensing | Repository LICENSE declares MIT | Record source and notice requirements; review rights separately for weights, data and assets |
| Operational platform | Not established by reviewed README and LICENSE | Hardware integration not assessed or approved |

## GRESS adoption

- Track external research sources by immutable commit and document blob identifiers.
- Treat external benchmark results as source claims, not GEN1 test results.
- Maintain documentation, licenses and acceptance evidence independently of runtime code.
- Record the ownership, applicable rights and review status of any proposed dependency before adoption.

## Review disposition

The reviewed documents are sufficient for a public research reference and source
register update. They are not sufficient to establish verified compatibility
with a physical Green robot. No model runtime, hardware adapter, route planner,
telemetry service or equipment control interface was added.

For the approved internal process, see [license register](engineering/compliance/LICENSE_REGISTER.md),
[research register](engineering/RESEARCH_AND_BENCHMARKS.md), and
[release requirements](engineering/compliance/RELEASE_REQUIREMENTS.md).

See also the [Green research materials register](UPSTREAM_MATERIALS.md) for the later GreenSim and collection review.
