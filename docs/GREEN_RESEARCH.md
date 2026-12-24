# Green research reference

## Research objective

ROBOT-GEN1 is independently developing a civilian software demonstration with
Sber Robotics Center's publicly documented Green platform as its initial
research reference. Any future evaluation or collaboration with Sber is subject
to the manufacturer's approval. This project is not an official Sber product
and does not claim sponsorship, endorsement or hardware compatibility.

## Scope

ROBOT-GEN1 currently provides a local application for reviewing training-role
documentation and checking fictional inventory records. This is a standalone
software demonstration, not a component of the physical Green robot.

## Public research sources

| Source | Published material |
| --- | --- |
| [GreenVLA](https://github.com/greenvla/GreenVLA) | Research code and model documentation |
| [GreenSim](https://github.com/greenvla/GreenSim) | Research simulation environment |
| [GreenVLA project page](https://greenvla.github.io/) | Research overview and technical report |
| [Green Challenge rules](https://www.sberbank.ru/common/files/sberlive/aij/aij_contest_rules_2026_en.pdf) | Published virtual evaluation program |

The upstream code, model weights, datasets and simulator assets are not
included in this repository. Their individual licenses, compatibility and
availability require separate verification.

## Compatibility status

| Item | Status |
| --- | --- |
| GEN1 local demonstration | Implemented and tested |
| GreenSim integration | Not implemented |
| GreenVLA integration | Not implemented |
| Physical Green compatibility | Not established |
| Official physical-device installation procedure | Not established |

## Civilian validation scope

Use the existing synthetic profile checks to review documentation completeness,
the handling of invalid profiles, and the reporting of missing fictional records.
Fire-safety training records are administrative examples, not operational
instructions or physical equipment commands.

If experimental samples are provided, begin with documented, non-sensitive
synthetic or anonymized records approved for the research exercise. Separate
the sample review from any physical-device testing. Do not treat a successful
software check as a certification of device safety or operational readiness.

## Manufacturer review

Any future evaluation of the physical platform requires the manufacturer's
authorized developer access, approved test environment, deployment procedure,
supported software interfaces and independent safety review. No firmware
changes, security bypasses or hardware-control integration are provided here.
