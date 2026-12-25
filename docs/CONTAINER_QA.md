# Local software QA container

This container runs the existing GEN1 Python unit tests against bundled,
fixed fictional inputs. It does not launch GreenSim or a robot runtime.

## Run on a machine with Docker

From the repository root:

```bash
docker build -f Dockerfile.qa -t robot-gen1-qa .
docker run --rm --network none --read-only --tmpfs /tmp:rw,noexec,nosuid,size=64m robot-gen1-qa
```

The Python test suite exits with its normal test status. It may create a
temporary loopback HTTP listener for internal tests. No host port, device,
GPU, volume, credential, or external service is required at runtime.
The container runs as an unprivileged user. The build context excludes files
outside the explicit local QA source allowlist.

The base image is a versioned tag, not a verified immutable digest. The image
build can require registry access. Container execution is not yet verified:
the development environment used for this release had no Docker engine.
Native test results are recorded separately in the [QA history](engineering/testing/TEST_HISTORY.md).

JavaScript checks and the fixed regression report remain native commands:

```bash
node --test tests/*.test.js
python -m gen1.fire_lab_regression
```

No hardware compatibility, simulation validation, or field readiness is
established by these checks.
