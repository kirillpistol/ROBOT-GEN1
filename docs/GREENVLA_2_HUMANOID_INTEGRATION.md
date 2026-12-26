# GreenVLA 2.0 Humanoid Integration Contract

**Project:** ROBOT-GEN1  
**Target policy family:** Sber Robotics Center GreenVLA 2.0  
**Status:** Architecture contract / implementation pending upstream runtime and embodiment validation  
**Branch:** `greenvla-2-humanoid`

## 1. Purpose

Define the boundary between GreenVLA 2.0 and GEN1 for a humanoid robot. GEN1 owns configuration, observation validation, policy lifecycle, action validation, transport, safety supervision, telemetry, and reproducible evaluation. GreenVLA 2.0 owns learned perception, task-conditioned reasoning, and policy action generation.

This document is an integration target, not a claim that the model is already running or that any physical Sber robot is supported.

## 2. Model-facing contract

The GreenVLA 2.0 project description specifies a shared 128-dimensional action/state layout with embodiment-specific active channels and validity masks. The exact tensor keys, camera ordering, temporal window, normalization statistics, checkpoint identifiers, and inference method must be taken from the released implementation/configuration for the selected embodiment—not guessed in GEN1.

### Observation envelope

GEN1 should build a typed observation envelope containing:

- task instruction / language goal;
- synchronized image history for each configured camera;
- robot proprioception mapped to the model's declared 128D shared layout;
- per-slot validity mask for active and unavailable state dimensions;
- timestamps, sequence IDs, calibration/config version, and source health;
- optional embodiment-specific metadata only when the official model config expects it.

### Action envelope

Policy output is treated as a model-space action chunk, not a direct motor command. The output adapter must:

1. validate shape, finite values, active-slot mask, and expected chunk length;
2. apply official embodiment-specific output transforms and inverse normalization;
3. map semantic channels to the robot's declared joint/pose/gripper interfaces;
4. reject stale, malformed, out-of-range, or unsupported actions;
5. pass accepted commands to a separate whole-body controller (WBC) / low-level controller;
6. preserve policy output and final controller command in logs for audit.

## 3. GEN1 component boundaries

```text
Sensors / Simulator
       |
       v
Observation Synchronizer + Health Checks
       |
       v
GreenVLA 2.0 Runtime Adapter
       |
       v
Action Decoder + Embodiment Mapping
       |
       v
Safety Supervisor -----> Reject / Safe Stop
       |
       v
Whole-Body Controller (external / robot-specific)
       |
       v
Robot or Simulator
```

GEN1 must not bypass the Safety Supervisor or command actuators directly from raw model output.

## 4. Runtime modes

- **offline-test:** recorded observations, no robot connection, deterministic adapter tests;
- **simulation:** policy connected to a supported simulator, commands constrained to simulator interfaces;
- **hardware-ready:** configuration and interface checks only; does not imply physical deployment approval;
- **hardware-enabled:** disabled by default; requires vendor-approved controller API, verified robot limits, emergency-stop integration, risk assessment, and supervised validation.

## 5. Safety and fault handling

Default to reject-and-stop when any of the following occurs:

- observation timestamp is stale or camera/state streams are desynchronized;
- required input key, camera, state slot, or validity mask is missing;
- inference times out, returns NaN/Inf, or has unexpected dimensions;
- action chunk exceeds configured limits or includes unsupported channels;
- controller, communications, or emergency-stop status is unhealthy.

Safety limits must come from the target embodiment's authoritative documentation and controller configuration. Do not invent joint limits or torque limits.

## 6. Required integration evidence

Before claiming GreenVLA 2.0 integration:

- identify the exact public checkpoint and license;
- pin upstream code revision and model/config version;
- run official preprocessing and postprocessing with a known sample;
- verify 128D layout, masks, camera sequence, and normalization against source code/config;
- add unit tests for observation and action contracts;
- run inference on supported hardware and record latency/memory;
- validate simulator transport against the actual upstream protocol;
- publish reproducible evaluation logs and known limitations.

## 7. Current implementation status

This branch establishes the contract only. Runtime loading, official transforms, GreenSim transport, humanoid embodiment mapping, and simulation evidence remain to be implemented and tested. The currently public GreenVLA GitHub repository documents the earlier staged GreenVLA model family; GreenVLA 2.0's project page describes a newer architecture. GEN1 must not silently treat the older API/checkpoints as GreenVLA 2.0-compatible.

## References

- GreenVLA 2.0 project page: https://greenvla.github.io/greenvla-2.0/
- GreenVLA public code repository: https://github.com/greenvla/GreenVLA
- GreenVLA model hub: https://huggingface.co/SberRoboticsCenter
- GreenSim: https://github.com/greenvla/GreenSim
