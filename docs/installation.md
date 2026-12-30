# Installation and runtime prerequisites

## Current offline pattern

The bundled flow fixture is validated with Python standard-library code. It does not require Node-RED, Node.js, a browser, PostgreSQL, MQTT, credentials, or network access.

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Node-RED runtime

The README identifies Node-RED 5.0.9 for live flow/editor work. Install Node.js using a version supported by that Node-RED release, then follow the official [Node-RED installation documentation](https://nodered.org/docs/getting-started/). Do not assume a globally installed Node-RED is isolated from other users or projects.

Verify:

```bash
node --version
npm --version
node-red --version
```

For project-local nodes and flows, use the release's documented user directory and package-management process. Install only the nodes required by a specific pattern. PostgreSQL and MQTT are separate optional services; see the corresponding cookbooks and use disposable local instances for integration tests.

**Status: offline fixture runnable; Node-RED 5.0.9 installation, nodes, editor, and integrations are not validated by this repository.**
