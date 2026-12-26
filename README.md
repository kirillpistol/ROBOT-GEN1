# ROBOT-GEN1

A GreenVLA-based robotics software integration project targeting Sber Robotics Center's open Green simulation stack. The first milestone is reproducible local policy inference and GreenSim evaluation; physical deployment is a later milestone requiring vendor-approved interfaces and hardware validation.

## Scope

- Use the official GreenVLA model and inference transforms rather than a placeholder policy.
- Connect the policy to the official GreenSim benchmark through its documented policy-server interface.
- Record reproducible evaluation outputs and runtime diagnostics.
- Keep robot-specific configuration, policy inference, transport, and evaluation separate.

## Upstream projects

- GreenVLA: https://github.com/greenvla/GreenVLA
- GreenSim: https://github.com/greenvla/GreenSim
- GreenVLA models: https://huggingface.co/SberRoboticsCenter

Upstream projects, model weights, simulator assets, and their licenses remain external dependencies. This repository does not claim to be an official Sber product or a physical-robot firmware package.

## Milestones

1. Establish an installable Python package and configuration contract.
2. Load an official GreenVLA checkpoint and verify image/state preprocessing and action output.
3. Implement and test the GreenSim policy-server transport against the upstream protocol.
4. Run GreenSim scenarios and preserve raw episode data plus metrics.
5. Prepare a hardware integration layer only after receiving documented vendor interfaces and test access.

## Development

Python 3.11 is the upstream GreenVLA environment. Install the project in editable mode:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

GreenVLA and GreenSim have their own CUDA, Docker, Isaac Sim, and asset requirements. Follow their official setup guides; this package does not attempt to bundle or redistribute them.

## Status

The repository is at the initial software foundation stage. No physical Green robot compatibility is claimed until demonstrated in an authorized test environment.
