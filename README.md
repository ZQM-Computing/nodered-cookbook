# Node-RED Cookbook — validate flow structures and plan geospatial IoT automation

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## Purpose and scope

A **Node-RED cookbook** for flow-based automation for geospatial and IoT triggers. Patterns are drawn from the ZQM fleet's Node-RED 5.0.9 installs (Node-1 on port 1980, Node-3 on port 1880) (as of Oct 2026; verify against the current fleet). It is intended for Engineers who wire sensors, APIs, and databases together as flows. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** Node-RED patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently and has no GitHub Actions workflow. The local standard-library tests exercise the bundled offline fixture only; they do not validate a live Node-RED instance, installed nodes, editor behavior, or integrations.

## Who this is for

Engineers who wire sensors, APIs, and databases together as flows.

## Installation

See [docs/installation.md](docs/installation.md) for software setup, platform prerequisites, and verification boundaries.

See also [Flow design and deployment safety](docs/flow-design-and-deployment-safety.md) for workflow, configuration, validation, and failure-mode guidance.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- Node-RED 5.0.9
- A browser for the flow editor
- Postgres or MQTT for the integration passes

## Quickstart

The only runnable pattern is offline and uses a bundled flow fixture. From the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

Expected output: the fixture is normalized to two nodes (`http in` and `http response`) and reports `valid: true`; the test also verifies JSON serialization. This does not launch Node-RED, load a flow into an editor, or validate installed nodes or integrations. No credentials, network calls, or upstream binaries are required. The local run creates no external service state.

## Examples / Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Validate node identifiers in a Node-RED flow fixture. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
nodered-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Validation

The repository has no GitHub Actions workflow. The standard-library unittest checks the bundled offline fixture's node normalization and JSON serialization. They do not start Node-RED 5.0.9, import a flow, validate editor behavior, test installed nodes, or connect to Postgres/MQTT. Fleet ports and service notes are historical environment observations, not tests of this repository's live integration patterns.

## Coordinate reference systems and spatial semantics

The offline pattern validates a Node-RED flow fixture and contains no geographic coordinates or spatial operations. No CRS/SRID, axis order, or units apply. Future sensor/location flows must document coordinate source, CRS, coordinate order, units, timestamp/timezone, and validation of stale or invalid positions before routing or spatial analysis.

## Data provenance and licensing

The bundled Node-RED flow fixture is synthetic structural test data, not a live sensor feed or production flow export. No credentials or network data are required. Future integrations should record source device/service, collection timestamp, consent/access basis, schema version, and transformation lineage. Repository code is MIT-licensed; Node-RED, contributed nodes, brokers, and external datasets retain their own terms.

## Performance and operational limits

The tests cover a two-node offline fixture only. They do not measure flow throughput, queue growth, context persistence, memory use, message delivery guarantees, retry behavior, or broker/database availability. Do not infer fleet-scale capacity from the local structural test. Validate flow behavior under representative event rates and failure/restart conditions before deployment.

## Security

Node-RED editor/API access and flow credentials require deployment-specific protection. Restrict editor access to trusted networks, enable authentication and TLS as appropriate, use least-privilege service accounts, and keep secrets in the platform's credential store rather than exported flow JSON or source control. MQTT/Postgres integrations must follow their own auth and network boundaries. Review location-bearing messages and debug logs for sensitive information. Offline tests do not establish live security controls.

## Relationships

- **Message transport:** [Mosquitto cookbook](https://github.com/ZQM-Computing/mosquitto-cookbook) documents MQTT broker patterns; no live connection is implemented in this repository.
- **Monitoring:** [Prometheus cookbook](https://github.com/ZQM-Computing/prometheus-cookbook) and [Grafana cookbook](https://github.com/ZQM-Computing/grafana-cookbook) cover metrics/visualization; they are separate services.
- **Workflow orchestration:** [Prefect cookbook](https://github.com/ZQM-Computing/prefect-cookbook) documents code-first flows, a distinct approach.
- **Documentation relationship:** [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks) indexes the series.

### More from this series

- [mosquitto-cookbook](https://github.com/ZQM-Computing/mosquitto-cookbook) — MQTT broker setup, listeners, and pub/sub patterns
- [prefect-cookbook](https://github.com/ZQM-Computing/prefect-cookbook) — Workflow orchestration, schedules, and deployments
- [postgis-cookbook](https://github.com/ZQM-Computing/postgis-cookbook) — Spatial indexing, joins & KNN, SRID management, vector tiles

## Maintenance

Maintained independently by ZQM Computing. The documented fleet snapshot records Node-RED 5.0.9 on Node-1 and Node-3, with different ports; recheck those values before live use. Python's standard library is sufficient for the offline fixture tests. Live-tool patterns remain planned and are not validated by the current test suite.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## License

MIT — see [LICENSE](LICENSE). Node-RED, contributed nodes, brokers, and datasets retain their own terms.
