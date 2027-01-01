# Flow design and deployment safety

Node-RED is a flow-based runtime: messages pass between nodes wired together
in a browser editor, and flows are stored as JSON. It suits event-driven
integration work such as consuming MQTT topics, polling an HTTP endpoint,
transforming payloads, and writing to a database. This page describes
designing flows that can be reviewed, tested, and deployed without surprises.
It complements the offline pattern in this repository, which validates node
identifiers in a bundled flow fixture using the Python standard library. A
live Node-RED installation, its editor, contributed nodes, and integrations
are not validated by this repository, so prove behavior against the release
and node versions you deploy.

## Flows are code, even though they are drawn

A flow edited only in a browser, on one machine, with no history, is
unreviewable and unrecoverable. Store the flow JSON in version control,
export it after meaningful changes, and review diffs like code. Diffs of
flow JSON are noisy because node positions change, which is an argument for
small, purposeful flows rather than one canvas containing an entire system.
Use subflows for repeated logic so a fix is made once, name nodes for what
they do rather than leaving default labels, and use comment nodes sparingly
to record why a branch exists. Credentials deserve special attention:
Node-RED stores them separately from the flow file, encrypted with a secret
if one is configured. Configure that secret, keep it out of the repository,
and understand that copying a flow file without its credential store, or
with a different secret, produces a deployment whose nodes cannot
authenticate.

Treat contributed nodes as dependencies. Each palette package is third-party
code running with the runtime's privileges, often with network and file
access. Install only the nodes a flow needs, pin versions where the
deployment allows, and record them in the project's package file so a fresh
install reproduces the same palette. A flow that silently depends on a node
installed by hand months earlier will fail on rebuild at the worst moment.

## Design messages and error paths

Decide the message shape each stage expects: which property carries the
payload, what types are valid, and what happens to messages that do not
conform. Function nodes should validate inputs and route bad messages to an
error path rather than throwing into the runtime or, worse, passing malformed
data to a database write. Use catch nodes scoped to the flow or tab so errors
are logged with enough context to diagnose, and design retries with limits
and delays. A retry loop without backoff against a failing external service
turns an outage into a self-inflicted flood, and a queue that grows without
bound in memory turns a downstream failure into a runtime crash. Where
messages must not be lost, Node-RED's in-memory context is the wrong tool;
write to a durable store or queue and acknowledge from there.

Context storage needs the same deliberation. Flow and global context are
convenient for counters and last-known values, but by default they vanish on
restart. If a value must survive, configure a persistent context store and
test the restart. If it must not survive, because it is stale after downtime,
make the flow re-derive it on startup rather than trusting whatever was
persisted.

## Deployment and change safety

Separate the editor from production behavior. Anyone who can open the editor
and deploy can run arbitrary code through function and exec nodes, so editor
access is effectively administrative access. Protect it with authentication,
serve it over TLS or a trusted network only, and do not expose it to the
internet because it was convenient during setup. The same applies to HTTP
input nodes: an endpoint created for a quick test is a public interface the
moment the runtime is reachable, so add authentication or network restriction
deliberately and document each exposed route, its owner, and its purpose.

Deploy changes in a way that can be undone: keep the previous flow export,
deploy to a staging runtime or a disabled tab first where practical, and
watch logs and message rates after deploying. A flow that loops messages
back into itself, or an inject node left repeating at a short interval, can
saturate the runtime and downstream services quickly; rate-limit debug output
and remove or disable test inject nodes before calling a flow finished.
Debug nodes left enabled also leak payload data into logs and the editor,
which matters when payloads contain personal or operational detail.

## Testing and operations

Test transformation logic outside the canvas where possible: extract the
core of a function node into a plain script with fixture messages, or at
minimum drive the flow with recorded sample messages and check outputs
before connecting real sources and sinks. Fixtures should include malformed
payloads, missing fields, and out-of-range values, not only the happy path.
The offline fixture validation in this repository is a small example of
checking flow structure without a runtime; extend that idea to message
fixtures for your own flows.

In operation, monitor the runtime process, message throughput, error counts,
and the health of connected services such as MQTT brokers and databases,
because a flow can be running while its broker connection has been down for
hours. Alert on absence of expected messages, not only on errors. Back up
the user directory, including flows, credentials store, and settings, and
test restoring it. Keep Node.js, Node-RED, and palette packages updated on a
schedule, testing flows after upgrades. Finally, document each flow's
purpose, inputs, outputs, and owner. Node-RED makes automation easy to
start; the discipline above is what keeps a collection of flows operable a
year later, when the person debugging them may not be the person who drew
them.
