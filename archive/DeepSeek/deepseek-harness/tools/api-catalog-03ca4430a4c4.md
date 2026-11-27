## 描述 1

Kind registry, skill switch, Session projection, user actions and status notices.

## 描述 2

Build a kind's skill provider. It lists the skill while recommendations are enabled.

## 描述 3

the skill's catalog entry.

## 描述 4

loads the skill's definition.

## 描述 5

Register one action kind for the caller's lifetime.

## 描述 6

the kind's details schema, verbs and handler.

## 描述 7

Record a card decision in the Session log; the next model request reports it.

## 描述 8

agent whose Session owns the card.

## 描述 9

the card's new state.

## 描述 10

Read the cards of one Session.

## 描述 11

a Session whose projections are prepared.

## 描述 12

Apply a user action to a logged card. Shared checks run first, then the kind reconciles the card; `dismiss` is recorded here and every other verb goes to the card's kind. `dismiss` also works on an unstarted card whose kind is no longer registered. Concurrent actions on one card share one operation.

## 描述 13

live root resolved from the displayed Session.

## 描述 14

the card's id in the Session's card view.

## 描述 15

`dismiss` or one of the kind's verbs.

## 描述 16

kind-defined fields such as a chosen location.

## 描述 17

Owns the default model selection independently of any Host or transport. Each operation reads the owning Config references.

## 描述 18

Read the current default model selection.

## 描述 19

Save the complete default model selection. A deployment without a configuration editor keeps its composition entry. Saves commit in submission order; a failed save rejects its caller without blocking later saves.

## 描述 20

resolved selection accepted by an entry point.

## 描述 21

Concrete agent factory and driver service.

## 描述 22

Validated configuration owned by the agent-loop service.

## 描述 23

Create an agent and session under one caller-supplied identity, owned by the accessing fiber. Constructor-driven config calls mint a fresh combined id before entering this boundary. When a persistence backend is mounted, the session's durable identity and any seed are stored before publication.

## 描述 24

shared agent/session identity.

## 描述 25

concrete loop options.

## 描述 26

optional fresh-session workspace metadata.

## 描述 27

Create an owned agent on a caller-supplied session id.

## 描述 28

caller context that structurally owns the lifecycle.

## 描述 29

identities, optional live parent, session seed/metadata, loop options, setup, and cancellation.

## 描述 30

Resume an owned agent from the configured persistence service.

## 描述 31

caller context that owns load, setup, and the live lifecycle.

## 描述 32

persisted identity, optional live parent, loop options, setup, and cancellation.

## 描述 33

Registry of YAML-declared presets and the revisions live Agents retain.

## 描述 34

Read the preset recorded for a Session, including selections no longer in the roster.

## 描述 35

Session whose committed preset selection is read.

## 描述 36

Register and eagerly load a definition; activation failure remains visible in the roster.

## 描述 37

Parsed configuration supplied by the declaring plugin.

## 描述 38

Inspect retained revisions, or the exact revision an Agent joined.

## 描述 39

optional Agent context; omission includes all retained revisions.

## 描述 40

Read every declared preset, including activation failures.

## 描述 41

Read the selection roster.

## 描述 42

Resolve an identity without starting an Agent.

## 描述 43

Explicit preset or the current default.

## 描述 44

Read one declaration's child plugin list as YAML, for viewing only.

## 描述 45

Preset identity.

## 描述 46

Bind an unpublished Agent to the current preset revision.

## 描述 47

Agent context from its setup callback.

## 描述 48

Requested preset, or the default.

## 描述 49

Join a child to the exact revision retained by its parent.

## 描述 50

Child Agent context.

## 描述 51

Parent Agent context.

## 描述 52

Read the preset a live Agent uses.

## 描述 53

Agent context.

## 描述 54

Read a service supplied inside an Agent's isolated preset group.

## 描述 55

Agent whose composition is queried.

## 描述 56

Cordis service name.

## 描述 57

Rebind a blank Agent; the caller owns the blank-session check.

## 描述 58

Requested preset.

## 描述 59

Select a preset before a session starts its first turn. A Session whose log records the preset and whose Agent runs its current revision keeps its composition; nothing is logged or announced.

## 描述 60

Target Agent.

## 描述 61

Requested identity.

## 描述 62

Read current registrations for cold transcript presentation.

## 描述 63

Preset identity or the default.

## 描述 64

Read plugin rows without creating an Agent.

## 描述 65

Agent service (`ctx.agents`): tracks live agents and carries the initiating Agent through one process-local asynchronous driver chain. Agent *creation* is provided by whichever plugin implements the AgentFactory (`@deepseek-ai/dsh-agent-loop`), registered via setFactory.

Initiator methods provide same-process causal attribution only. Ambient presence is neither liveness proof nor authorization; subjects and owners remain explicit, as does identity at worker, process, persistence, and wire boundaries. Returned Promise boundaries drain during teardown, except a nested lineage that starts an owning-fiber unload is excluded from its own drain.

## 描述 66

Read the turn and step positions recorded in a Session.

## 描述 67

Session whose committed events are read.

## 描述 68

Read the Agent that initiated the inherited asynchronous driver chain. Use this optional form for logging, tracing, metrics, or host attribution that also supports agentless calls. When a parent creates a child, setup reports the causal parent while the setup callback's Agent parameter identifies the child.

## 描述 69

Read the initiating Agent and fail when no initiator boundary is active. Use this for private helpers contractually below a driver, or for a deployment-owned outbound request whose contract forbids agentless calls. Generic or direct-call paths use optional lookup or explicit request fields.

## 描述 70

Run an operation with one exact Agent as its process-local initiator. The exact synchronous value or Promise returned by the operation is preserved. Custom drivers and test harnesses wrap their complete returned foreground lifetime. A queue or wire receiver may establish this boundary only after validating explicit identity and resolving the exact live Agent; this method does neither. Detached work remains owned by the subsystem that starts it.

## 描述 71

initiating Agent to inherit; presence is neither liveness proof nor authorization.

## 描述 72

synchronous or asynchronous operation to invoke.

## 描述 73

Run an operation inside a boundary that hides any inherited initiating Agent. The exact synchronous value or Promise is preserved. Use this while creating lazy shared timers, queue pumps, pool maintenance, watchers, or exporters so they do not inherit the first Agent that happens to initialize them. It clears only initiator attribution, not explicit fields, and does not own or drain detached resources.

## 描述 74

synchronous or asynchronous operation to invoke without an initiator.

## 描述 75

Register the agent-creation factory (the loop calls this on construction, effect-scoped). A traced Cordis service is canonicalized to its concrete target; each create/resume call is then traced through that caller's context so ownership follows the caller without stacking proxy layers. Throws if a factory is already registered. Returns the disposer; on dispose the factory slot is cleared.

## 描述 76

the loop-owned factory {@link create}/{@link resume} delegate to.

## 描述 77

Create and publish a new agent through the registered factory. Distinct from register (which records an already-constructed agent): this constructs the agent and its session. Rejects if no factory is registered or creation/setup fails. The resolved AgentHandle lets the owner tear down exactly this agent.

## 描述 78

shared identity, session seed/metadata, and agent options.

## 描述 79

Load a persisted session and resume an agent on it through the registered factory. Rejects if no factory is registered; the factory rejects if session persistence is not configured or persistence/setup fails.

## 描述 80

persisted identity, configuration, and setup.

## 描述 81

Register a live agent with source `startup`. Rejects if the id is already registered or a serial `agent/created` listener fails. Emits `agent/disposed` when the calling fiber is disposed — both with the agent's scope carrier (`scopeTarget(agent, agent)`): the subject is the agent in hand, so the emits are scope-filtered regardless of which context invoked `register` (calling through `agent.ctx` scopes EFFECTS; dispatch scoping always requires passing the carrier). Await registration before using the agent.

## 描述 82

the already-constructed agent to record in the store.

## 描述 83

Insert an already-constructed agent without announcing it. This is the advanced ordered-lifecycle primitive used by the async agent factory: it first completes setup while the agent is unpublished, then assigns the returned detach closure into its pre-installed composite teardown before calling announce. Ordinary callers use register.

## 描述 84

the prepared, unpublished agent.

## 描述 85

Announce an agent previously inserted with enter.

## 描述 86

the live inserted agent to announce.

## 描述 87

fresh creation, resume, clear, or compaction source.

## 描述 88

optional factory initialization cancellation signal passed to listeners.

## 描述 89

Look up a live agent.

## 描述 90

the shared agent/session id to look up.

## 描述 91

All live agents, in registration order.

## 描述 92

Agent Teams service backed by the exact live Lead Session log.

## 描述 93

Read the Team selection shared by the caller's subagent tree.

## 描述 94

exact live root or descendant.

## 描述 95

Save a root Session's Team selection without stopping children or deleting tasks. The selection takes effect before awaiting persistence. Tools resolve availability at step preparation; prompt providers read the selection when evaluated. Task mutations check the current mode when their queued operation starts; admitted operations finish.

## 描述 96

exact live root whose tree receives the selection.

## 描述 97

selected Team mode.

## 描述 98

cancellation checked before changing the selection.

## 描述 99

Create one unowned pending task in the Team Lead log.

## 描述 100

exact live Team member creating the task.

## 描述 101

task text, blockers, and advisory write scopes.

## 描述 102

cancellation before the task event is appended; omitted means no cancellation.

## 描述 103

Return one task, including a deleted tombstone.

## 描述 104

exact live Team member reading the task.

## 描述 105

Team-local task identity.

## 描述 106

List current non-deleted tasks in numeric creation order.

## 描述 107

exact live Team member reading the board.

## 描述 108

Compare-and-set one authorized task transition.

## 描述 109

exact live Team member authorizing the mutation.

## 描述 110

task identity, expected revision, action, and action fields.

## 描述 111

Approval service that applies session policy before answerers and logs every ask/outcome pair to the requesting session. It exposes deterministic policy changes to the model through the runtime-context snapshot and switch notices.

## 描述 112

Switch one live agent's policy and queue the transition for its next model step. Session initialization uses setApprovalPolicy directly because there is no previously visible policy to change.

## 描述 113

the live agent whose policy is changing.

## 描述 114

the new effective policy.

## 描述 115

Ask the composed answerers to decide one readonly same-process request. The service borrows the request, agent, session, and live signal directly. The request requires an open turn because the audit pair must be enclosed by the durable log's commit/replay boundary; an idle ask rejects before appending anything. The answerer phase always produces an outcome: an aborted signal yields `'cancelled'`, a missing or throwing answerer yields `'unavailable'` (fail closed), and a rogue non-vocabulary return value is normalized to `'unavailable'`. A failure that prevents either audit append from committing still rejects because returning an unlogged decision would violate the pair. Session contains post-commit observer failures, so an authoritative append cannot reject the request or suppress its matching audit event.

## 描述 116

the pending decision (agent, tool identity, reason, signal).

## 描述 117

Read the session override without applying the configured default.

## 描述 118

session whose log supplies the override.

## 描述 119

Immutable binary attachment service. Implementations validate bytes before publishing a reference.

## 描述 120

Deployment-resolved image policy used by authoritative and fast-path validation.

## 描述 121

Validate one image without persisting it. Batch callers validate every member before saving any member.

## 描述 122

encoded bytes, declared media type, and optional display name.

## 描述 123

Validate and durably commit one ordered image batch.

## 描述 124

encoded images in owning-message order.

## 描述 125

Admit one Host prompt and replace each encoded image with its durable reference. Text, durable file references, and already stored images pass through unchanged. Every image part counts toward `maxImagesPerMessage` and `maxMessageImageBytes`; a stored image counts the bytes of the upload that stored it. Refused content starts no writes. A prompt without encoded images performs no storage operation.

## 描述 126

prompt parts in message order after upload receipt resolution.

## 描述 127

Decode and durably commit one canonical base64 file upload.

## 描述 128

canonical base64 bytes and optional display name.

## 描述 129

Identify a failure emitted by this attachment capability by its stable code.

## 描述 130

value caught from an attachment operation.

## 描述 131

Validate and durably commit one image before its owning session event is appended. The returned reference describes the persisted normalized image. When normalization reduces the raster, its `originalDimensions` records the orientation-applied input dimensions.

## 描述 132

Read one image and verify its ID, format, byte length, and dimensions against the supplied reference.

## 描述 133

supplied image reference; name and originalDimensions are preserved without file verification.

## 描述 134

optional cancellation for backend read and verification work.

## 描述 135

Locate the provider-owned normalized object in the harness host filesystem.

## 描述 136

durable normalized attachment reference.

## 描述 137

Durably commit one file byte-for-byte before its owning session event is appended. Files carry no admission limits: any byte content and length is accepted, and the stored object is the exact submitted bytes. Backends without verbatim file storage keep this default rejection.

## 描述 138

exact bytes and optional display name.

## 描述 139

Durably commit one file byte-for-byte from bounded chunks. Providers must apply backpressure and must not collect the complete file in memory. Backends without streamed verbatim storage keep this default rejection.

## 描述 140

ordered exact bytes, optional cancellation, and display name.

## 描述 141

Read and verify one verbatim stored file as bounded chunks. Providers must not collect the complete file in memory. Backends without verbatim file reads keep this default rejection.

## 描述 142

durable file reference from the session log.

## 描述 143

optional cancellation for backend reads and verification work.

## 描述 144

Locate the verbatim stored file object in the harness host filesystem.

## 描述 145

durable file reference.

## 描述 146

Generate or read one deterministic model-request version from the stored normalized image.

## 描述 147

durable provider-independent normalized attachment reference.

## 描述 148

route-chosen maximum dimensions, hard byte limit, and preferred byte target.

## 描述 149

optional cancellation.

## 描述 150

`ctx.authorization`: a registry of credential-obtaining flows, one attempt at a time per key.

## 描述 151

Offer a way to obtain one credential. One flow per key: two plugins claiming the same key would each write a record in their own format, and whichever ran last would leave the other reading a payload it cannot parse.

## 描述 152

the key it writes, its label, its methods, and its runner.

## 描述 153

Every registered flow, for a surface listing what can be authorized.

## 描述 154

One registered flow.

## 描述 155

the credential record to ask about.

## 描述 156

Withdraw the attempt running for a key, if any. Separate from the request's own signal because a request/response transport answers a Cancel button on a second call, with no handle on the first one's signal.

## 描述 157

the credential record whose attempt should stop.

## 描述 158

Run one attempt to authorize a key, and report how it ended.

One attempt per key at a time. A second caller is refused rather than joined: the two would be prompting different humans through the same flow, and the second would answer questions the first was asked.

## 描述 159

the key, the method, the surface, and the cancel signal.

## 描述 160

Owns one optional provider registration in the shared browser-use service.

## 描述 161

Reserve the sole provider slot until the contribution is disposed. A second registration fails even when it repeats the current name. Providers must stop their tools and await owned work before releasing this registration.

## 描述 162

provider-owned name used in registration diagnostics.

## 描述 163

The bridge service: loaded mods, their hooks, and the harness listeners that raise their events. Mods join through ClaudeCodeMods.add, which defineMod calls when a mod plugin mounts. The Remote methods let a Client draw each session's band above the prompt and press its buttons.

## 描述 164

Watch the band above the prompt of one session: the current drawing, then every redraw, until the Client stops watching.

## 描述 165

the session's agent, resolved by the Gateway.

## 描述 166

carrier cancellation.

## 描述 167

Press a button of the band's current drawing: runs the mod's `onPress` and redraws.

## 描述 168

the drawing the Client saw.

## 描述 169

the button's action id in that drawing.

## 描述 170

Load one mod beneath every mod loaded before it: run its `register`, keep its hooks, and report which of its events this host never raises.

## 描述 171

the mod as its plugin defined it.

## 描述 172

Holds what CLI app plugins register: for each plugin, the CLI path the model reads in runtime context, the account operations that run one at a time, and the account the Plugins page shows.

## 描述 173

Register the calling plugin's CLI and account: add the CLI's absolute path to required runtime context, run the plugin's account operations one at a time, and show the account on the Plugins page while `connectorAccounts` is loaded. The registration belongs to the calling plugin: unloading that plugin withdraws it, after the active operation and the CLI processes it started have stopped.

## 描述 174

the plugin's CLI, account operations, and Plugins page text.

## 描述 175

The web plugin table service: incremental `dsh.client` scan + wire composition + bundle and package-asset route + index injection rows. Construction runs the activation scan synchronously — a malformed declaration or missing bundle among the already-loaded entries aggregates into one loud throw (FAILED fiber; the boot activation audit reports it).

## 描述 176

Current composed entry graph (stable object between changes), carrying the configured synced values.

## 描述 177

The current graph as one Peer may see it: the owner receives the configured synced values, and every other Peer receives each row's schema defaults in their place.

## 描述 178

the Peer's principal; undefined for the owner or an in-process caller.

## 描述 179

Absolute path of an entry's client bundle.

## 描述 180

entry id (package name).

## 描述 181

Serve an advertised revisioned bundle, source map, chunk, or package asset without a Web server. Unknown URLs return 404, unsupported methods return 405, and `HEAD` returns the same immutable headers without materializing a body. Each bundle body is built once on its first `GET`; script construction never reads maps. A package asset is read on every request and answers 304 without a body when `If-None-Match` equals its entity tag; its body holds the file open until the caller consumes or cancels it. A bundle, map, or chunk body is the held buffer itself, not a copy, so a caller must not modify its bytes.

## 描述 182

shell-carrier request for a `/plugins` resource.

## 描述 183

Filesystem baseline captured before an entry's current bytes were read. HMR compares it with the live files when installing a watch, so a write between startup composition and watch installation cannot disappear into the watcher's initial state.

## 描述 184

Publish one completed bundle generation (the HMR watch's registration hook; an entry restart publishes through reconciliation instead). Unchanged mtime, ctime and size preserve the graph without reading the bundle.

## 描述 185

Subscribe to bundle rebuilds; fires when rebuilt changes a rev. A rev an entry restart publishes reaches only onGraphChanged listeners.

## 描述 186

receives the entry id and its new bundle rev.

## 描述 187

Fires after the graph's rows or rev change: a flush that recomposed the graph (row added/removed, or a rebuilt rev change), or a republication of synced configuration alone, which leaves the batch artifacts unchanged. Pull model: listeners re-read graph.

## 描述 188

notified with no payload.

## 描述 189

Human-command registry. Plain-context definitions are global; definitions registered through a command-injected child of an agent context shadow globals for that agent.

## 描述 190

Register a global or calling-agent-scoped command.

## 描述 191

discovery metadata and direct UI handler.

## 描述 192

Register the sole authority that resolves staged file receipts for command submissions.

## 描述 193

Session-aware receipt resolver.

## 描述 194

List the effective immutable command descriptors for one agent.

## 描述 195

exact receiving agent and scoped-layer key.

## 描述 196

Resolve one effective command definition.

## 描述 197

command name without a slash.

## 描述 198

Parse and execute a known command without sending it to the model.

A resolved command's lifecycle is logged: `command/run` is appended before the handler is invoked and `command/done` after settlement (a thrown or aborted handler settles as `kind: 'error'`). Both are direct log-only appends — no turn wraps them, and persistence drains them at ordinary checkpoints. Admission misses (syntax or unknown name) log nothing — they never entered a handler. A `command/run` append failure fails the execution loud; a `command/done` append failure on the handler-failure path is contained so the handler's own error stays the reported failure.

Attachment admission is enforced here, not in the composer: attachments sent to a command that does not declare `input.attachments`, an absent attachment store, and an exceeded image limit each settle as an error result before the handler runs. Validation rejection starts no attachment writes; a storage failure can leave only unreachable content-addressed objects for deferred collection.

## 描述 199

exact receiving agent.

## 描述 200

complete slash-command line.

## 描述 201

encoded images and staged file receipts accompanying the line, in submission order; empty for a plain invocation.

## 描述 202

cancellation signal owned by the UI request.

## 描述 203

Abstract compaction service. Implementations own trigger policy, retention, and summarization, and may consume a separate measurement service. A successful run replaces the selected surface span with one summary node and prevents concurrent compaction of the same session. The replacement user message uses compactCheckpointSource with the transaction identity so consumers recognize and correlate it independently of the backend. Load one implementation per context as `ctx.compaction`.

## 描述 204

Consider automatic compaction for one explicit trigger. Pressure policy uses the latest durable routed request, while context-overflow policy may force a useful balanced reduction even below the normal threshold. Return `null` when no safe range can be compacted. A single oversized retained unit or request envelope cannot be repaired through surface compaction.

## 描述 205

agent context owning the session surface and routing options.

## 描述 206

normal pressure or provider-confirmed context overflow.

## 描述 207

cancellation signal; model-backed implementations must forward it.

## 描述 208

Explicitly compact useful history even below automatic pressure thresholds. Implementations synchronously start an idle task before any asynchronous work, select a useful range without writing on a no-op, then append a standalone `compaction/start` before summarization. That durable marker is the compaction lock until one `compaction/end` attempt. Later waking prompts remain accepted in FIFO order and start only after the optional durability checkpoint and idle-task settlement. Context injected while the summary runs may sit between the marker pair; only the selected span must remain stable.

## 描述 209

idle agent whose durable history should be compacted.

## 描述 210

cancellation scoped to this compaction request.

## 描述 211

initiating command identity for a manual compaction.

## 描述 212

Compact a balanced range of conversation nodes into a single summary node. The initial system node, when present, lies outside the selected range. `start` and `end` name an inclusive span by surface position, not numeric seq order; replacements can make visible seqs non-monotonic. Both edges must be balanced so assistant tool calls remain paired with their results. A model- backed implementation forwards cancellation and rejects active, missing, reversed, or unbalanced ranges. The target session is `agent.session`. Its replacement user message must use compactCheckpointSource with the transaction's `CompactionId`. Use toolPairingBalancedBefore and toolPairingBalancedAfter for the edge checks.

## 描述 213

first surface seq, inclusive.

## 描述 214

last surface seq, inclusive.

## 描述 215

context whose session is mutated and whose routing options guide summarization.

## 描述 216

optional cancellation; model-backed implementations must forward it.

## 描述 217

Owns one optional provider registration in the shared computer-use service.

## 描述 218

Read-only access to other packages' synced Config; a plugin receives its own through `apply`.

## 描述 219

The synced Config object of a package's current plugin activation, as that activation's `apply` received it. Each activation receives a new object, so the result changes when the plugin is replaced. The caller states the package's shared Config type.

## 描述 220

package name of the graph row.

## 描述 221

Persist complete raw configs and apply them through the normal Loader path.

## 描述 222

Addressable profile rows; nested Includes have independent configuration ownership.

## 描述 223

Read inherited and explicit profile values for the active entries.

## 描述 224

Validate, persist, and reconcile a plugin's next config; ordinary fields keep normal lifecycle rules.

## 描述 225

Current Loader entry, also used to detect replacement during the write.

## 描述 226

Derive a raw config from the current entry and its inherited layer.

## 描述 227

Host `ctx.connection` members consumed by transport-independent adapters.

## 描述 228

Generic RPC channel registry.

## 描述 229

Exact Fetch routes for streaming or browser-native responses.

## 描述 230

Connection-owned Peer for trusted in-process callers, not network authentication.

## 描述 231

Whether this deployment accepts authorities beyond loopback: true only when a validated `trustedHosts` entry names a non-loopback hostname.

## 描述 232

Compose exact Fetch routes and the shared-channel RPC interceptor.

## 描述 233

shared channel mounted by Connection.

## 描述 234

Apply Host/Origin checks and admit the first live Peer returned by a registered credential verifier.

## 描述 235

request headers from the HTTP or upgrade request.

## 描述 236

Create an independent in-process Peer, disposed with the Context that read `ctx.connection`.

## 描述 237

fixed principal and interaction participation (default answer).

## 描述 238

Credential verifier sub-service; consumers inject `connection.authentication`.

## 描述 239

Credential verifier registry whose registrations belong to the calling plugin.

## 描述 240

Add a credential verifier after the existing registrations.

## 描述 241

verifier owning its credential and Peer selection.

## 描述 242

Verify credentials without applying an HTTP response or source policy.

## 描述 243

current carrier headers and cancellation facts.

## 描述 244

Holds the registered accounts and serves them to the Plugins page.

## 描述 245

Show one account on the Plugins page for as long as the returned disposer has not run.

## 描述 246

the account key, its bundle package, the account source, the page operations, and the presentation.

## 描述 247

Follow every registered account; each new subscriber starts a check of each account that runs no operation.

## 描述 248

the Client's observation lifetime; disposal also ends the stream.

## 描述 249

Start one of the operations the account registered as page actions.

## 描述 250

the account key.

## 描述 251

the operation kind.

## 描述 252

Cancel one operation while its phase is cancellable, and wait for it to settle.

## 描述 253

the operation to cancel; a finished one or a phase that is not cancellable is ignored.

## 描述 254

Optional reasoning translation delegates Session-bound storage to the translator.

## 描述 255

Read accepted translation preferences and the current request limit without sending text.

## 描述 256

browser query cancellation or Remote contribution withdrawal.

## 描述 257

Translate one displayed fragment through the reader's selected provider.

## 描述 258

original text and Session identity supplied by the Client; provider and explicit target language match accepted preferences, while auto uses the browser locale.

## 描述 259

browser cancellation or Remote contribution withdrawal.

## 描述 260

Abstract credential service over two key spaces that answer two questions.

A CredentialRef answers "what is behind this environment-variable name": the provider-managed store first, then ambient fallbacks such as the process environment and `.env` files. One seam-wide rule binds that half: an empty stored value is absent everywhere — `resolve` skips it, `describe` reports it unconfigured — so a blank never masquerades as a configured secret.

A CredentialKey answers "what credential does this plugin hold for this id". Nothing can layer here — an authorization grant has no environment to be read from — so presence of the record is the whole fact, and modifyRecord is the only write path because a correct write depends on the current value (a token refresh is read-decide-replace under one lock).

## 描述 261

Resolve one reference to its current value. Resolution is per call: consumers re-resolve at each operation and must not cache across operations — that per-operation read is what makes a changed credential reach the next operation without a restart.

## 描述 262

the reference to resolve.

## 描述 263

Describe one reference for configuration surfaces without exposing the full value.

## 描述 264

the reference to describe.

## 描述 265

Durably store one value in the provider-managed writable source. The stored value takes precedence over ambient fallbacks, and empty values are rejected (use unset).

## 描述 266

the reference to store.

## 描述 267

the non-empty secret value.

## 描述 268

Remove one reference from the provider-managed writable source; removing an absent reference is a no-op. Ambient fallback layers may become effective again after removal.

## 描述 269

the reference to remove.

## 描述 270

Read one stored record. The value is returned as its owner wrote it; a GrantRecord payload is not interpreted on the way out.

## 描述 271

the record to read.

## 描述 272

Describe one record for configuration surfaces without exposing its value.

## 描述 273

the record to describe.

## 描述 274

Enumerate every stored record's address and tag. Unlike the reference half, which has no enumeration because configuration surfaces learn which references exist from settings schemas, records have no such discovery path: a surface that cannot list them cannot show what a user is authorized for, nor find an orphan left by an uninstalled plugin.

## 描述 275

Serialized read-modify-write over one record — the only write path. `mutate` sees the record as it stands at the moment the write is exclusive, and returning `undefined` leaves the entry untouched. Exclusion holds across processes where the backing store supports it, which is what makes a token refresh safe: two processes rotating one refresh token concurrently would otherwise lose whichever wrote first.

## 描述 276

the record to modify.

## 描述 277

receives the current record and returns its replacement, or `undefined` to leave it.

## 描述 278

Remove one record; removing an absent record is a no-op.

## 描述 279

the record to remove.

## 描述 280

Host service backing the generated `ctx.remote.credentials` namespace. It carries every wire obligation the credential seam itself does not: the batch fan-out bound, the field-by-field view projection, the reference-grammar guard, and the refusal mapping. Full secret values cross in one direction only — no method here returns one.

## 描述 281

Describe several references for one configuration surface. Batched because a settings page describes every reference its rows name at once, and one round trip keeps those rows from settling separately.

## 描述 282

reference names, at most {@link MAX_DESCRIBE_REFS}; a name outside the grammar rejects the whole call as `gateway/bad-request`.

## 描述 283

Store one value from a configuration surface. The value crosses the wire in this direction only: no read path returns it.

## 描述 284

reference name to store under.

## 描述 285

Remove one reference from a configuration surface.

## 描述 286

reference name to remove.

## 描述 287

Browser controls for provider-owned native permission and application decisions.

## 描述 288

Read PTC execution state separately from native permission checks.

## 描述 289

Persist in-memory PTC execution through the existing profile editor and Loader lifecycle.

## 描述 290

Read fresh stored application decisions without issuing a native request.

## 描述 291

Inspect system privileges independently of application decisions and icons.

## 描述 292

Load presentation icons separately from application decisions.

## 描述 293

Request the selected system privilege through the native provider.

## 描述 294

macOS privilege to request.

## 描述 295

Current Client language for provider-owned permission UI.

## 描述 296

Open the macOS privacy pane selected by the user.

## 描述 297

Corresponding system privilege.

## 描述 298

Current Client language for provider-owned recovery instructions.

## 描述 299

Remove saved and session access and join affected operations.

## 描述 300

Application identity displayed on the permission page.

## 描述 301

Clear this application's refusals across sessions so each session may ask for access again.

## 描述 302

Refused or revoked application displayed on the permission page.

## 描述 303

Host control over the dedicated `cua_run_code` environments; registered as `ctx.cuaPrograms`.

## 描述 304

Release one Agent's retained program environment with the dedicated runtime's owner release. The program process exits, a program of that Agent that is still running fails as aborted, and the next `cua_run_code` call starts a fresh process that re-creates the `cua` global. The Agent, its application grants and native connection, and the desktop applications themselves are unaffected. Held input is released. The runtime rejects that Agent's programs until the release settles, so the caller holds them back; after a failed release it rejects them until a later release succeeds. Resolves when no environment exists.

## 描述 305

Agent whose `cua_run_code` state owner is released.

## 描述 306

Release the Agent's tracked input while retaining its program variables and application grants. Providers without held-input state support retain their existing cancellation behavior.

## 描述 307

Owner of the input to release.

## 描述 308

Request-image target the provider delivered for a stored screenshot when `screenshotTarget` is configured. A host that forwards screenshots outside a model request reads the same request version with it, so the image a caller sees matches the coordinate space the provider mapped.

## 描述 309

Durable screenshot attachment from a `cua` result.

## 描述 310

Account login, credentials, and client-safe Remote operations.

## 描述 311

Read stored-account presence and the latest login attempt.

## 描述 312

Query Platform profile independently of wallet balances. A ready result whose stable profile ID first becomes available or changes notifies identity-enabled watch consumers, so they re-read getPlatformSession; repeated IDs stay silent.

## 描述 313

identity of the requesting UI for this call.

## 描述 314

Query Platform recharge and bonus wallet balances independently of profile data.

## 描述 315

Query unconsumed account notifications in server order without reading profile data.

## 描述 316

identity of the requesting UI for this call; its language selects the server-authored message.

## 描述 317

Query localized content of a notification, including one already consumed.

## 描述 318

notification whose content is requested.

## 描述 319

identity of the requesting UI; its language selects the localized content.

## 描述 320

Report a notification interaction; the backend decides consumption.

## 描述 321

notification the user interacted with.

## 描述 322

displayed frame, non-dismiss action click, or explicit dismissal.

## 描述 323

Read existing login identity without creating a device or returning credentials.

## 描述 324

Read credentials for the configured embedded-page origin, bound to their account environment, and pair them with the account ID from the last successful profile read; no profile request is made.

## 描述 325

Release the account credential for one request to `url` as the request carries it, together with its invalidation, which runs on the account service mounted when it is called, and the signal this service aborts when it signs out of that credential. Host-only.

## 描述 326

actual request destination or API base URL.

## 描述 327

Join an active attempt or start browser authorization.

## 描述 328

identity of the requesting UI; a new attempt captures it, and joining retains the original attempt's identity.

## 描述 329

browser-accessible loopback HTTP origin, including any SSH local port.

## 描述 330

initiating UI, used to return from a failed exchange.

## 描述 331

Cancel only the named attempt; committing attempts settle before returning.

## 描述 332

attempt identity from this Host.

## 描述 333

Remove the local grant while retaining API keys; the provider revokes it in the background.

## 描述 334

identity of the requesting UI, captured for the background revocation retries.

## 描述 335

Register a report of running work that signing out would interrupt. The plugin billing the account to a model route registers one from within `ctx.effect()`; without any report nothing is known to be running.

## 描述 336

answers whether such work is running now.

## 描述 337

Inspect running work before sign-out.

## 描述 338

Subscribe to live credential expiry without replay.

## 描述 339

subscription lifetime; provider disposal also ends it.

## 描述 340

Subscribe to ordered updates including a complete initial snapshot.

## 描述 341

subscription lifetime; ending it never cancels login.

## 描述 342

also notify when cached Platform identity changes; defaults to false.

## 描述 343

Stream account state without the Host-only identity subscription option.

## 描述 344

subscription lifetime.

## 描述 345

`ctx.deepseekAuth`: the two DeepSeek credential kinds behind one request-authorization operation.

## 描述 346

Connect the deployment a model route plugin's settings name for one kind. Call it from within `ctx.effect()`.

## 描述 347

the kind the plugin's route bills.

## 描述 348

provider route the plugin registers; {@link routeKind} answers `kind` for it while connected.

## 描述 349

reads the plugin's current settings; a throw marks the kind unresolved for that operation.

## 描述 350

The kind that bills a conversation on one model route.

## 描述 351

provider route of a model request; undefined names none.

## 描述 352

The kinds one request can authenticate with, in the order its billing tries them, each bound to its destination. Nothing is read from a credential store.

## 描述 353

the request.

## 描述 354

Release the credential of the first candidate that has one. A later candidate is not read once an earlier one has a credential, fails to read, or does not resolve.

## 描述 355

cancellation for the lookups.

## 描述 356

Serves the owner-only export upload route and the limits the browser checks first.

## 描述 357

Report the limits the browser checks before uploading. Only the owner may import, so every other principal is refused.

## 描述 358

Client cancellation or Remote withdrawal.

## 描述 359

Registry of independently owned top-level fields for official DeepSeek requests.

## 描述 360

Register the sole provider of one top-level request field. Registration is effect-scoped.

## 描述 361

declaration-merged field owned by the provider.

## 描述 362

request-time field preparation and optional acceptance behavior.

## 描述 363

Prepare every currently registered field from one immutable base request. A provider whose preparation throws, or whose value cannot be cloned, is omitted from this request; the first such failure per field is logged. Only cancellation rejects. Field values are cloned and frozen; providers retain no mutable alias to the outgoing request.

## 描述 364

exact serialized request facts before extension fields.

## 描述 365

Abstract directory-picking service. Subclass, implement `capability()`, and load the subclass as a plugin — it registers as `ctx.directoryPicker` (one implementation per context; loading a second throws, cordis' standard duplicate-service behavior). The capability object must be stable for the service lifetime: consumers may capture it across calls.

## 描述 366

The backend's interaction capability.

## 描述 367

Host service backing the generated `ctx.remote.directoryPicker` namespace. The seam it exports is abstract and therefore never a Loader entry of its own, so this controller carries the wire verbs: one composed backend serves either the native chooser or the browse primitives, and a verb the composition cannot serve is refused rather than approximated.

## 描述 368

Open the host's OS chooser for a Remote caller.

## 描述 369

caller lifetime; abort terminates the chooser.

## 描述 370

List one directory level for a Remote caller's in-app browser.

## 描述 371

absolute directory to list; absent lists the home directory.

## 描述 372

caller lifetime; abort stops the backend's scan instead of letting it outlive a disconnected caller.

## 描述 373

Create one child directory for a Remote caller's in-app browser.

## 描述 374

absolute existing parent directory.

## 描述 375

single non-blank path segment.

## 描述 376

Host capability for cancellable file-reference discovery.

## 描述 377

List file and directory candidates for one agent's working directory.

## 描述 378

target agent whose session cwd bounds discovery.

## 描述 379

path text following `@` or `@"`.

## 描述 380

caller cancellation.

## 描述 381

Host service owning upload storage and receipts keyed by each receiving Agent's exact Session.

## 描述 382

Register the ordinary-Session resolver used when a raw upload addresses a cold Session.

## 描述 383

resolver that returns the exact live Agent or throws a Remote error.

## 描述 384

Persist one encoded upload and stage it under the Agent receiver selected by Typert.

## 描述 385

receiving Agent resolved from the Remote Agent scope.

## 描述 386

caller cancellation before storage begins.

## 描述 387

Persist raw chunks for one Session without aggregating the upload.

## 描述 388

Session identity, ordered bytes, cancellation, and optional display name.

## 描述 389

Persist one prompt image for a Session: read at most the smaller of the deployment's per-image and per-message byte limits, then validate, normalize, and store the image the way prompt admission does, so a later prompt cites it by receipt. Cancellation before storage begins stores nothing; a cancelled upload never receives a receipt, although an image whose storage already began stays in the content-addressed store.

## 描述 390

Session identity, ordered bytes, the declared media type that this deployment must accept, cancellation, and optional display name.

## 描述 391

Resolve one staged receipt for the receiving Agent's exact Session.

## 描述 392

receiving Agent.

## 描述 393

opaque receipt minted for one completed upload.

## 描述 394

Bind receipts while one prompt enters an Agent inbox. Disposal restores every prior binding unless the caller commits successful delivery.

## 描述 395

distinct staged receipts referenced by the prompt.

## 描述 396

prompt identity later observed in queue or history.

## 描述 397

Retire every receipt accepted by one removed queue occurrence.

## 描述 398

prompt identity carried by the queue occurrence.

## 描述 399

Registry of forge providers. Watchers of one change request share a single polling loop, which reads its snapshot while a snapshot watcher remains and its brief otherwise. Each forge has at most one snapshot fetch and one brief fetch in flight; each batches every due change request of that forge at its level, and those past the midpoint of the wait after a status, so change requests that became due at different times come to share one fetch. A fetch calls a provider that names a batch size once per that many change requests of a host, and settles the results of each call when it returns.

## 描述 400

Register the provider of one forge family as an effect on the calling fiber. Watches of that forge receive an `unavailable` failure when the registration ends. Unregistering cancels and awaits its in-flight calls; results from the withdrawn registration are discarded.

## 描述 401

provider to serve `provider.forge` on `provider.hosts`.

## 描述 402

Name a forge family and its change requests for readers.

## 描述 403

forge family name, such as `github`.

## 描述 404

Map a Git remote URL to a repository through the provider that serves its host.

## 描述 405

fetch or push URL as Git reports it.

## 描述 406

Map a change request web URL through the provider that serves its host.

## 描述 407

web URL of a pull or merge request.

## 描述 408

Build the canonical web URL of a change request.

## 描述 409

change request served by a registered provider.

## 描述 410

Find open change requests whose head is `branch`, excluding the default branch and forks.

## 描述 411

repository served by a registered provider.

## 描述 412

head branch name on the host.

## 描述 413

cancellation for the lookup.

## 描述 414

Report whether the provider can reach the repository's host with current credentials.

## 描述 415

cancellation for the probe.

## 描述 416

Mark a draft change request ready for review, then poll it at once when it is watched.

## 描述 417

cancellation of the request.

## 描述 418

Merge a change request while its head is still `request.headSha`, then poll it at once when it is watched.

## 描述 419

merge method and the head commit the user confirmed.

## 描述 420

Rerun the failed checks of a change request's head commit while the head is still `request.headSha`, then poll it at once when it is watched.

## 描述 421

the head commit whose checks the user saw.

## 描述 422

Request reviews of a change request from more reviewers, then poll it at once when it is watched.

## 描述 423

the reviewers to ask.

## 描述 424

List accounts a review of a change request can be requested from.

## 描述 425

text the login or name contains; empty for the host's suggestions and first accounts.

## 描述 426

cancellation of the read.

## 描述 427

Bring the base branch's new commits into a change request's head branch while its head is still `request.headSha`, then poll it at once when it is watched.

## 描述 428

update method and the head commit the user confirmed.

## 描述 429

Read complete check details independently of periodic polling.

## 描述 430

cancellation of the detail view.

## 描述 431

Read the changes of a change request at one head commit as its host computes them. The first `stale` failure at a head commit polls a watched change request again at once, so its next status names the current head; later stale reads at the same commit wait for the regular poll, which bounds the reads while the host's answers disagree. When the latest status of a watched change request names `headSha`, its `baseSha` goes to the provider, which may then read the patch while it confirms the head.

## 描述 432

head commit the patch must describe, usually the head of the latest status.

## 描述 433

Read the review threads of a change request at one head commit. A `stale` failure polls a watched change request again as ForgeService.diff does.

## 描述 434

head commit the threads must be read at, usually the head of the displayed diff.

## 描述 435

Write to the review threads or the pending review of a change request while its head is still `write.headSha`, then poll the change request at once when it is watched, unless the provider cannot write reviews. A `stale` result polls it as a stale read does; a write the host took is announced with `forge/review-changed`.

## 描述 436

the write and the head commit the user saw.

## 描述 437

cancellation of the write.

## 描述 438

Read the signed-in user's viewed marks on the files of a change request at one head commit. A `stale` failure polls a watched change request again as ForgeService.diff does.

## 描述 439

head commit the marks must be read at, usually the head of the displayed diff.

## 描述 440

Set or clear the signed-in user's viewed mark on one file of a change request while its head is still `request.headSha`. A `stale` failure polls a watched change request again as ForgeService.diff does; a saved mark is announced with `forge/review-changed`.

## 描述 441

the file, its mark, and the head commit the user saw.

## 描述 442

List the commits of a change request at its current head.

## 描述 443

Read the changes between two commits of a change request's repository.

## 描述 444

full object name of the commit compared from.

## 描述 445

full object name of a commit that descends from `base`.

## 描述 446

Find the merge base of two commits of a change request's repository: the commit whose files the old side of the change request's diff shows when `base` is the snapshot's `baseSha` and `head` its `headSha`.

## 描述 447

full object name of the base commit.

## 描述 448

full object name of the head commit.

## 描述 449

List the viewer lists every registered provider offers; `forge/providers-changed` announces a change.

## 描述 450

Read one list of open change requests that involve the signed-in user.

## 描述 451

forge family of a registered provider.

## 描述 452

host, list, repository, and limit of the read.

## 描述 453

Count the change requests in each viewer list a provider offers on one host.

## 描述 454

lowercase host name the provider lists on.

## 描述 455

Read the description and labels of a change request.

## 描述 456

Publish one comment or a completed review, then refresh the watched status; a publication the host took is announced with `forge/review-changed`.

## 描述 457

explicitly selected commit, comments, and review decision.

## 描述 458

request cancellation.

## 描述 459

Read the text of one file at a commit of a change request's repository.

## 描述 460

commit object name.

## 描述 461

path relative to the repository root.

## 描述 462

Build the web page of one file at a commit of a change request's repository.

## 描述 463

Watch the snapshot of one change request as an effect on the calling fiber. Its first snapshot watcher polls it at once, and a later one does when `options.maxAgeMs` is given and the latest result is older. Listeners receive every later snapshot poll result, and `latest` returns the current one. While a snapshot watcher remains, polls read the snapshot; polling stops when the last watcher of the snapshot and the brief leaves. Listeners must not throw; a thrown error is logged and skipped.

## 描述 464

change request to poll.

## 描述 465

receives each snapshot poll result.

## 描述 466

when the watcher needs a status newer than the latest one.

## 描述 467

Watch the brief of one change request as an effect on the calling fiber. Listeners receive the brief of every later poll result: of a brief read while only brief watchers remain, and of a snapshot read otherwise. The first watcher of a change request polls it at once, or as `known` times it. Polling stops when the last watcher of the snapshot and the brief leaves. Listeners must not throw; a thrown error is logged and skipped.

## 描述 468

receives the brief of each poll result.

## 描述 469

the state the caller last saw, which times the first poll of a change request without a watcher.

## 描述 470

Poll a watched change request at once, including after a terminal state. A fetch already in flight is followed immediately by another fetch; an unwatched change request is unchanged. With `options.maxAgeMs`, the caller needs a status no older than that many milliseconds: a change request whose latest poll at either level, in flight or settled, started within them is left alone, and so is a merged one, whose status is final.

## 描述 471

when the caller needs a status newer than the latest one.

## 描述 472

Announce that a watched change request is about to change, as after a push to its head branch. It is polled at once and then every `activeIntervalMs`, until a status reports running checks or a closed or merged change request, and for at most `idleIntervalMs`; after that the regular cadence applies. A fetch already in flight is followed immediately by another fetch; an unwatched change request is unchanged.

## 描述 473

change request the caller expects to change.

## 描述 474

Read the latest snapshot poll result of a watched change request.

## 描述 475

change request to read.

## 描述 476

Serves the forge panel. Following a Session inspects the checkout of its current directory using the Session's permissions and execution world, recognizes the code host of the upstream remote or `origin`, probes sign-in for that host, and polls the Session's bound change requests through `ctx.forge` until the last follower of that Session leaves. A worktree request makes the panel create a branch and checkout through an optional `ctx.worktrees` and enter it while the Session's first message waits in the inbox, or at the first step proposal of a message no wait took. After a failed or stopped attempt the message keeps waiting for another attempt or for the request to be withdrawn. A message also waits while the worktree the Session works in is gone, until that worktree is checked out again or left for the source checkout. Changes to a Session's checkout run as Agent maintenance, so a message that arrives meanwhile waits for them.

## 描述 477

Stream the panel state of a Session: the current state first, then each later state. Intermediate states may be skipped when the reader is slower than the updates. The stream ends when `signal` aborts or the Remote stops.

## 描述 478

Session to follow.

## 描述 479

ends the stream.

## 描述 480

Stream the last known state of every change request that a listed Session the caller may read binds: the stored states first, then each state a poll changes or a new binding reveals. Listing reads no Session log: loaded Sessions report their bindings, others the cached Session summary, and a Session without one shows nothing until it is opened. Closed requests are polled at the idle cadence so reopening is observed. The stream ends when `signal` aborts or the Remote stops.

## 描述 481

Stream the review page's lists of the signed-in user's open change requests on every host a provider lists them on: the lists read so far first, then a frame after each read settles. Readers of one repository scope share one reader, which reads every `reviewListIntervalMs` while some stream lasts and backs off after failed rounds up to `reviewMaxBackoffMs`; nothing is read while no stream lasts. The stream ends when `signal` aborts or the Remote stops.

## 描述 482

one repository to list in, or null for every repository the user can read.

## 描述 483

Stream the number of open change requests that ask the signed-in user for a review, summed over the hosts read: the latest count first, then each change. It is read every `reviewCountIntervalMs` while some stream lasts, and a list stream of every repository updates it as well. The stream ends when `signal` aborts or the Remote stops.

## 描述 484

Read every streamed review page list and the count again at once.

## 描述 485

Poll one change request the review page shows at once; its stream reports the result.

## 描述 486

web URL of the change request.

## 描述 487

Stream one change request the review page shows in full: its latest polling result first, then each later result and each review change `forge/review-changed` announces for it. The change request is polled through `ctx.forge` while the stream lasts. Review page reads and actions name a change request by URL and need no Session binding, so only callers that may use the Host's code host credentials reach them.

## 描述 488

Read the description and labels of a change request for the review page.

## 描述 489

Read every check of a change request the review page shows.

## 描述 490

head commit whose checks the page shows.

## 描述 491

Read the review threads of a change request the review page shows, at the head of its latest status.

## 描述 492

head commit the page shows.

## 描述 493

whether to read from the host even when threads at this head and update time are kept.

## 描述 494

Write to the review threads or the pending review of a change request the review page shows.

## 描述 495

Publish a line comment or a completed review on a change request the review page shows.

## 描述 496

reviewed head, ranges, plain text, and explicit review decision.

## 描述 497

Read the changes of a change request the review page shows, or of consecutive commits of it.

## 描述 498

consecutive commits of the change request, or null for all of it.

## 描述 499

List the commits of a change request the review page shows.

## 描述 500

Read one file of a change request's repository at a commit for the review page.

## 描述 501

Read the signed-in user's viewed marks on the files of a change request the review page shows, as ForgePanelController.changeRequestViewed keeps them.

## 描述 502

head commit of the shown diff.

## 描述 503

whether to read the host although kept marks could answer, as after a refresh.

## 描述 504

Set or clear the signed-in user's viewed mark on one file of a change request the review page shows.

## 描述 505

the file, its mark, and the head commit of the shown diff.

## 描述 506

Mark a draft change request the review page shows ready for review.

## 描述 507

Merge a change request the review page shows while its head is still `headSha`.

## 描述 508

how the commits enter the base branch.

## 描述 509

head commit the user confirmed.

## 描述 510

Rerun the failed checks of a change request the review page shows.

## 描述 511

Request reviews of a change request the review page shows from more reviewers.

## 描述 512

the reviewers to ask, by kind and login.

## 描述 513

List accounts a review of a change request the review page shows can be requested from.

## 描述 514

text the login or name contains; empty for the host's suggestions.

## 描述 515

Bring the base branch's new commits into the head branch of a change request the review page shows.

## 描述 516

merge or rebase.

## 描述 517

Remember the change request a review conversation's draft quotes, or forget it with null. When the Session's next message enters its inbox, the change request is bound to the Session with a `track` record before the turn starts; a Session that already started is bound at its next message. The choice lives in memory until then.

## 描述 518

the Session whose draft quotes the change request; staging neither loads nor resumes it.

## 描述 519

web URL of the change request, or null.

## 描述 520

Read or await the worktree service's archive cleanup of the Session's checkout.

## 描述 521

Session whose cleanup is visible to the caller; reading neither loads nor resumes it.

## 描述 522

null reads now; a matching revision waits for completion.

## 描述 523

List the branches that can start a worktree of the Session's current checkout: the checked-out branch, each remote's default branch, other local branches, and each remote's other remote-tracking branches, remotes in the order the panel recognizes code hosts.

## 描述 524

Session whose checkout is read.

## 描述 525

text the branch names must contain, ignoring case; empty for every branch.

## 描述 526

List the branches the `branch` scope of the Session's current checkout can compare with.

## 描述 527

Bind a change request to a Session by URL, or restore a dismissed binding.

## 描述 528

Session that receives the binding.

## 描述 529

Hide a visible binding of a Session; other URLs leave the Session unchanged.

## 描述 530

Session that owns the binding.

## 描述 531

Reinspect a followed Session's checkout, probe sign-in again, and poll its change requests at once; an unfollowed Session is unchanged.

## 描述 532

Session whose panel refreshes; refreshing neither loads nor resumes it.

## 描述 533

Bring a followed Session's panel up to date after its surface showed again: reinspect the checkout, poll the change requests whose latest poll is older than `statusMaxAgeMs`, probe sign-in again unless the last probe found the host ready, and look the upstream branch up again while the Session shows no change request; an unfollowed Session is unchanged.

## 描述 534

Session whose panel is revisited; revisiting neither loads nor resumes it.

## 描述 535

Read the changes one scope covers in the checkout of the Session's current directory, with Git using the Session's sandbox policy.

## 描述 536

which changes to read.

## 描述 537

List the commits of the `branch` scope of the Session's current checkout, which the changes view can show one or several of instead of the whole scope.

## 描述 538

the base ref of the `branch` scope, or null for its automatic fork point.

## 描述 539

Read the new side of one changed file in a scope, which supplies the unchanged lines between its hunks: the index for `staged`, the last chosen commit for chosen commits of the `branch` scope, else the working tree.

## 描述 540

the scope the diff was read in.

## 描述 541

path relative to the checkout's top-level directory, as the diff names it.

## 描述 542

Load complete checks for the change request whose list the user opened.

## 描述 543

Session retaining the visible binding.

## 描述 544

binding URL.

## 描述 545

commit displayed by the card; a different head rejects the result.

## 描述 546

cancellation when the list closes.

## 描述 547

List the commits of a change request of a Session at its current head, which the changes view can show one or several of instead of the whole change request.

## 描述 548

Session the change request is bound to.

## 描述 549

binding URL of the change request.

## 描述 550

Read the changes of a change request of a Session as its code host computes them, with each file's layer following the root `.gitattributes` of the commit the diff ends at. Without `commits` the diff covers the change request at the head commit of its latest status; a patch already read at the same head commit and base branch is reused from memory with its attributes, for any Session, until `maxCachedDiffBytes` evicts it. With `commits`, it covers those commits, from the first one's first parent to the last, and is read every time.

## 描述 551

Read one file of a change request's repository at a commit, which supplies the unchanged lines between the hunks of its diff.

## 描述 552

commit object name, the head commit of the diff.

## 描述 553

Register a filter lens as an effect on the calling fiber. The changes views list it while it is registered; ending the registration aborts its running classifications and waits for them.

## 描述 554

the lens.

## 描述 555

Stream the facts every changes view reads about the panel's extensions: the current facts first, then the facts after each lens registration or withdrawal. The stream ends when `signal` aborts or the Remote stops.

## 描述 556

Classify the files a changes view of a Session shows with one registered lens: progress frames while the lens runs, then the files it keeps. Results for the same files, lens, and lens version are reused from memory until `maxCachedLensBytes` evicts them. Local changes are read with the Session's permissions; a change request's files are those `changeRequestDiff` reads.

## 描述 557

Session whose checkout or binding the view shows.

## 描述 558

the view's source, the version of the files it shows, and the lens.

## 描述 559

ends the classification.

## 描述 560

Read the signed-in user's viewed marks on the files of a change request of a Session, which the host keeps for the whole change request. Marks read at the same head are kept in memory and returned until they are `reviewRefreshMs` old or `maxCachedReviewBytes` evicts them; a mark saved through `ctx.forge` at that head replaces the kept state of its file, so the read after a save costs no request.

## 描述 561

head commit of the shown diff; marks read at another head are refused.

## 描述 562

Set or clear the signed-in user's viewed mark on one file of a change request of a Session.

## 描述 563

Read the review threads of a change request of a Session at the head commit of its displayed diff. Threads read at the same head commit and update time are reused from memory, for any Session, until they are `reviewRefreshMs` old, `maxCachedReviewBytes` evicts them, or a review write through this panel drops them; a read again after that age, or a `fresh` read, shows threads resolved elsewhere since, which do not change a GitHub pull request's update time.

## 描述 564

head commit of the displayed diff.

## 描述 565

whether to read from the host even when threads at this head and update time are kept, as after the reader refreshes the view; the result replaces the kept threads.

## 描述 566

Publish a line comment or completed review for a visible Session binding. The threads kept for the change request are dropped once the host answers, so the next read shows the comments.

## 描述 567

Session retaining the change request.

## 描述 568

visible binding URL.

## 描述 569

Write to the review threads or the pending review of a change request of a Session while its head is still the head the user saw. The threads kept for the change request are dropped once the host answers, so the next read shows the write, which a resolve does not show through a GitHub pull request's update time.

## 描述 570

the write and the head commit of the threads the user saw.

## 描述 571

Mark a draft change request of a Session ready for review; the change request is polled again once the host answers.

## 描述 572

Merge a change request of a Session while its head is still `headSha`; the change request is polled again once the host answers.

## 描述 573

Rerun the failed checks of a change request of a Session while its head is still the commit whose checks the user saw; the change request is polled again once the host answers.

## 描述 574

Request reviews of a change request of a Session from more reviewers; the change request is polled again once the host answers.

## 描述 575

List accounts a review of a change request of a Session can be requested from.

## 描述 576

Bring the base branch's new commits into the head branch of a change request of a Session while its head is still `headSha`; the change request is polled again once the host answers.

## 描述 577

merge commit or rebase.

## 描述 578

Ask for a new worktree before the Session's first turn, replacing an open request and forgetting a failed attempt. While the next message waits in the inbox, or else at the first step proposal, the panel creates the branch `name`, or a generated branch per attempt when it is null, from `from`, or from HEAD of the current checkout when it is null, and enters its checkout; a remote-tracking `from` is fetched first. A message that already waits after a failed or stopped attempt keeps waiting for ForgePanelController.retryWorktree.

## 描述 579

Session without a started turn.

## 描述 580

full name of a local or remote-tracking base branch, or null for HEAD.

## 描述 581

new branch name, or null to generate one per attempt.

## 描述 582

Withdraw the open worktree request of a Session with its failed attempt, which lets a waiting message go on in the current checkout; without a request the Session is unchanged. Withdrawing needs no worktree service.

## 描述 583

Stop the creation a message of the Session waits for; the message keeps waiting with the request still open. Without such a creation the Session is unchanged.

## 描述 584

Session whose creation stops.

## 描述 585

Make another attempt, on the requested branch name or a new generated one, at the worktree a message of the Session waits for after a failed or stopped attempt.

## 描述 586

Session whose message waits.

## 描述 587

false skips fetching a remote-tracking base branch for this attempt, which then starts from the commit last fetched.

## 描述 588

Check out the created worktree of a Session again at its recorded directory when that directory is gone: its branch when the branch still exists, otherwise a new branch of the same name at the base commit. Changes that were never committed are not recovered. Runs as Agent maintenance, inside the wait of a message that waits for the restoration, which then goes on; without a missing directory the Session is unchanged.

## 描述 589

Session whose worktree directory is gone.

## 描述 590

request cancellation, which aborts the restoration.

## 描述 591

Move a Session from its created worktree to the source checkout the worktree came from; the Session no longer works in the worktree. Runs as Agent maintenance, inside the wait of a message that waits for the removed worktree, which then goes on.

## 描述 592

Session with a created worktree.

## 描述 593

Session-scoped change request bindings. The `forgeChangeRequests` projection derives them from the results of the creation and reference commands that forge providers register through `registerCommands`, from `git push` results, including those of shell calls inside PTC programs, and from `plugin:forge-session/binding` records. After each push result, and when a caller reports the branch a Session works on, the service looks up open change requests whose head is that branch and records the unbound ones as discovered. Watching a Session polls its visible change requests through `ctx.forge`.

## 描述 594

Register the commands of one forge CLI as an effect on the calling fiber. A rule that changes the recognized rule set re-registers the `forgeChangeRequests` projection at the new set's state version, so every Session refolds its log with the new rules when next read, including commands that ran before the registration, and watchers receive the refolded bindings. Disposal does not change the recognized set: the rule keeps recognizing commands until the service restarts or another rule replaces its id or executable, so unloading a provider, including at shutdown, leaves the checkpointed state version unchanged. Only live registrations run reference lookups, so a disposed rule starts no CLI process; lookups that started before a change finish with the rules they started with.

## 描述 595

the CLI's executable, subcommands, change request page path, and selection.

## 描述 596

List the change requests bound to a Session and not dismissed.

## 描述 597

Session whose bindings are read.

## 描述 598

Bind a change request to a Session by URL, or restore a dismissed binding. Appends a `track` record with the provider's canonical URL unless the change request is already visible.

## 描述 599

Look up open change requests whose head is a branch the Session works on, and record the unbound ones as discovered, as after a push of that branch. A remote that no provider recognizes changes nothing; a failed lookup is logged and changes nothing.

## 描述 600

Session that receives the bindings.

## 描述 601

URL of the remote that holds the branch.

## 描述 602

branch name on that remote.

## 描述 603

Hide a visible binding. Appends a `dismiss` record; a URL that is not visibly bound leaves the log unchanged. Discovery never restores a dismissed binding; `track` does.

## 描述 604

Watch a Session's visible change requests as an effect on the calling fiber. Every visible change request that a provider recognizes is polled for its snapshot through `ctx.forge` while the Session has a watcher. Listeners receive the complete list after each later binding or provider change, or polling result; read the current list with changeRequests. Listeners must not throw; a thrown error is logged and skipped.

## 描述 605

Session to watch.

## 描述 606

receives the complete visible list.

## 描述 607

when the Session's first watcher needs a status newer than the latest one; a later watcher's options change nothing.

## 描述 608

Abstract filesystem provider. Targets must preserve identity across aliases; reads expose regular UTF-8 text or typed errors, listings are stable and content-free, and single-file publication is atomic. Moves can retain their source after publishing the destination. Optional guards add stale protection without changing the unguarded provider contract.

## 描述 609

Observe one file or a directory's direct entries in this provider's execution world.

## 描述 610

resolved file or directory, including an absent path to observe for creation.

## 描述 611

invalidation callback; errors can be reported during or after initialization.

## 描述 612

cancels watcher initialization; the caller closes an initialized watcher.

## 描述 613

Resolve a model/plugin-supplied path into a stable FsTarget. May perform I/O (a remote/sandboxed backend may need a round-trip to map a path to a stable identity), hence async even though the local backend only normalizes + realpaths.

## 描述 614

the path to resolve; relative paths resolve against `opts.cwd`.

## 描述 615

optional cwd override and cancellation signal.

## 描述 616

Return the canonical absolute path a subprocess in this filesystem's execution world can open. The path is deliberately separate from FsTarget.targetKey: consumers may pass this value to another OS capability, but must continue treating the target key as opaque.

## 描述 617

the resolved target whose process path is required.

## 描述 618

Map an absolute path from the harness host into this filesystem's execution world when both paths identify the same file. The base provider exposes no mapping; host-backed or explicitly shared backends override it.

## 描述 619

absolute path in the harness host filesystem.

## 描述 620

Return the canonical `file:` URI for a target in this filesystem's execution world. Backends own URI encoding because the host platform may differ from the execution platform.

## 描述 621

the resolved target to encode.

## 描述 622

Test canonical containment without exposing or parsing backend target keys. Both targets must come from this provider.

## 描述 623

canonical directory target.

## 描述 624

canonical candidate target.

## 描述 625

Return target metadata, or `undefined` when the target does not exist.

## 描述 626

the resolved target to stat.

## 描述 627

aborts the metadata round-trip.

## 描述 628

Return path metadata without following the final path component when it is a symbolic link. This is intentionally path-shaped, not target-shaped: resolve follows symlinks to produce the stable identity used by normal reads/writes, while `lstat` lets a consumer reject the path itself before that follow happens.

`opts.cwd` follows resolve's cwd rules. `undefined` means the path is absent.

## 描述 629

the path to inspect; relative paths resolve against `opts.cwd`.

## 描述 630

`cwd` overrides the backend's default base for relative paths.

## 描述 631

Read the whole regular text file as a single decoded string.

## 描述 632

the resolved target to read.

## 描述 633

aborts the read.

## 描述 634

Stream the whole regular text file as decoded text chunks (same text semantics as readText, for large files). The backend owns cross-chunk UTF-8 decoding and binary rejection so the policy layer never touches raw bytes.

## 描述 635

aborts the stream, including between chunks.

## 描述 636

Read the whole regular file as raw bytes with no decoding or binary rejection. The bound lives at this seam so a backend can never buffer an unbounded file: a target known or discovered to exceed `maxBytes` fails with `FS_TOO_LARGE` instead of returning a truncated result.

## 描述 637

inclusive byte cap on the complete content.

## 描述 638

Read one byte window of the regular file as raw bytes with no decoding or binary rejection: the bytes at `[offset, offset + length)`, shorter when the file ends inside the window and empty when `offset` lies at or past its end. The window is the bound here, not the file: a backend transfers at most `length` bytes of content beyond the prefix it skips to reach `offset` and never buffers the whole file, so the caller's cap on `length` is the guard against unbounded buffering.

## 描述 639

`offset`, the 0-based first byte, and `length`, the largest byte count; both non-negative integers.

## 描述 640

List direct children of a directory in stable name order. Returns resolved child targets plus cheap metadata only; never reads file contents.

## 描述 641

the resolved directory target.

## 描述 642

aborts the listing.

## 描述 643

Atomically create or replace UTF-8 text. `expected` guards intent and staleness; omission allows unconditional overwrite.

## 描述 644

the resolved target to write.

## 描述 645

the full new file content.

## 描述 646

the write intent guarding the write; omit for unconditional.

## 描述 647

aborts before atomic publication takes effect.

## 描述 648

the per-call mode and workspace root this write runs under; a sandboxing backend fences the write by it, the bare backend ignores it. Omit to leave the backend its own default.

## 描述 649

Atomically edit literal text. When supplied, the version guard is checked before matching so stale content reports `FS_STALE_VERSION`; omission edits the current content without a freshness precondition.

## 描述 650

the resolved target to edit.

## 描述 651

the literal search/replace request.

## 描述 652

the version guard; omit for an unconditional edit.

## 描述 653

the per-call mode and workspace root this edit runs under; a sandboxing backend fences the edit by it, the bare backend ignores it. Omit to leave the backend its own default.

## 描述 654

Atomically apply parsed hunks to the LF-normalized text and restore the stored line-ending style. A missing or stale target reports `FS_STALE_VERSION`; an unmatched hunk reports `FS_PATCH_MISMATCH`.

## 描述 655

the resolved regular file to patch.

## 描述 656

ordered hunks from `parsePatch`.

## 描述 657

the version guard; omit for an unconditional patch.

## 描述 658

the per-call mode and workspace root this patch runs under; a sandboxing backend fences the patch by it, the bare backend ignores it. Omit to leave the backend its own default.

## 描述 659

Remove a regular file. A missing or stale target reports `FS_STALE_VERSION`; a directory or other non-file reports `FS_NOT_REGULAR_FILE`. Resolution has already followed symlinks, so the target is the real file.

## 描述 660

the resolved file to remove.

## 描述 661

the version guard; omit for an unconditional removal.

## 描述 662

aborts before removal.

## 描述 663

the per-call mode and workspace root this removal runs under; a sandboxing backend fences it, the bare backend ignores it. Omit to leave the backend its own default.

## 描述 664

Publish the source text, optionally patched, at the destination, then remove the source. Both targets stay locked in canonical order. Identical targets report `FS_SAME_TARGET`; the source guard follows `patchText` and the destination guard follows `writeText`. The two effects are separate: a published destination with a retained source is a final outcome reported through `sourceDeleted: false`.

## 描述 665

the resolved regular source; its line-ending style and mode carry over.

## 描述 666

the resolved destination within the same provider.

## 描述 667

optional hunks and the source/destination guards; an omitted guard is unconditional.

## 描述 668

checked before destination staging; the commit then completes both effects.

## 描述 669

the per-call mode and workspace root both paths run under; a sandboxing backend fences them, the bare backend ignores it. Omit to leave the backend its own default.

## 描述 670

Goal service (`ctx.goals`) backed exclusively by the owning session log.

## 描述 671

Read the current goal for one exact live agent.

## 描述 672

owning live agent.

## 描述 673

Remove process-local continuation authority without changing durable goal phase or revision. Lifecycle owners use this before unloading a driver; a later human-authorized resume records the new activation edge.

## 描述 674

Create and arm a goal. A completed goal may be replaced; every other current phase must be cleared or resumed instead.

## 描述 675

objective and optional round cap.

## 描述 676

Edit objective and/or round cap without changing phase.

## 描述 677

expected current revision.

## 描述 678

at least one replacement field.

## 描述 679

Pause an active goal and disarm automatic continuation.

## 描述 680

Resume and arm a stopped goal, or rearm an active goal after a session-start edge, while its round budget still has capacity.

## 描述 681

Mark a current non-complete goal complete and disarm it.

## 描述 682

Mark an active goal blocked and disarm it.

## 描述 683

policy-owned stable code and human-readable explanation.

## 描述 684

Clear the current goal while retaining a durable tombstone and history.

## 描述 685

Create one Goal through the remote boundary.

## 描述 686

exact live Agent resolved from the wire identity.

## 描述 687

What the runner row reads from HEADLESS_STARTUP_SERVICE.

## 描述 688

The task text this invocation asked for; absent when the runner reads stdin.

## 描述 689

Exact Session identity to adopt; absent for a fresh random identity.

## 描述 690

Whether stdout carries the machine-readable event stream instead of final text.

## 描述 691

Permission preset to apply before the task; absent preserves session policy.

## 描述 692

Approval behavior applied after the permission preset; absent keeps the current policy.

## 描述 693

Explicit absolute write grants for this invocation; absent adds no directories.

## 描述 694

Hot reload service with Cordis-compatible module configuration and events.

## 描述 695

Absolute base directory used to resolve module watch roots.

## 描述 696

Serialize a caller-owned mutation with all automatic reload paths.

## 描述 697

Work that must not overlap module or configuration replacement.

## 描述 698

Watch a configuration path through the same queue as module replacement.

## 描述 699

Absolute path, which may not exist yet.

## 描述 700

Rebuilds configuration from its current files and awaits Loader completion.

## 描述 701

Omit internal HMR frames from module import diagnostics.

## 描述 702

Read direct module dependency URLs from the active Node loader.

## 描述 703

Module URL.

## 描述 704

Recompose the profile from its manifest and patch files, replacing running plugins whose loaded files below the profile directory or its linked package targets changed on disk, and publishing its runtime resolution. Changed modules are evicted and the Loader entries running them stop; app-boot's recomposeProfile then publishes the resolution, applies the generation, starts the stopped entries with the current files and configuration, imports entries whose import failed again, and judges activation. Afterwards the modules below the mappings the recomposition dropped are evicted, so a removed or deselected package is imported afresh when it returns. Callers run inside runExclusive.

## 描述 705

Entry ids whose inactive state is reported as a failure even when it predates this call.

## 描述 706

Shared Host/Client service façade over the realm's source publisher.

## 描述 707

Publish one JSON observation without waiting for Worker delivery.

## 描述 708

Domain-owned topic name.

## 描述 709

JSON value validated before it reaches the carrier.

## 描述 710

Source-clock timestamp; defaults to `performance.now()`.

## 描述 711

Read-only Cordis topology queries independent of CDP sessions.

## 描述 712

Host service backing the generated `ctx.remote.job` namespace.

## 描述 713

Stream the jobs one session can see — its own plus every unowned job — as whole-set frames: one on open, then one after each coalesced burst of lifecycle commits. The stream has no natural end; the carrier closes it.

The Gateway names this call's Session resource from `request.sessionId` through the session controller's resolver; no explicit reader is needed.

## 描述 714

the session whose visible set to mirror.

## 描述 715

cancellation owned by the Remote stream carrier.

## 描述 716

Stream one job's retained output from an absolute byte offset, then its terminal projection once settled and drained. Non-consuming: the model-facing cursor and notice state never observe these reads. The request's session is the fenced read's caller; the registry rejects a job the session cannot see and an unknown job.

## 描述 717

target job, owning session, and optional resume offset.

## 描述 718

Kill one background job on a human's behalf. The request's session is the fenced read's caller, so the job must be one that session can see: the registry's owner fence is the only access rule, and a child session's own jobs are killable from its list like any other. The kill records `cancelled by the user` as its reason; it is not one the model requested, so the owning agent still receives the completion notice, and a shell tool waiting on that job reads the reason in its own result.

## 描述 719

Session whose job list carries the job, and the job id.

## 描述 720

Abstract background job registry. Subclass, implement the abstract members, and load the subclass as a plugin — it registers as `ctx.jobs` (one implementation per context; loading a second throws, which is cordis' standard duplicate-service behavior).

Implementations must honor these semantics:

- Registrations outlive producer and controller fibers. Owner and service disposal cancel live work and await compliant producers; a throwing teardown cancel force-fails only the record. Such settlements announce `cause: 'teardown'`, because a job whose owner is being destroyed has no reader left.
- Owned-job access is fenced by the owner's session id. Ids are predictable, so authorization — not secrecy — is the boundary.
- Settlement is first-wins: one terminal record, released waiters, then one round of contained event delivery, even against a late producer outcome. The `settled` event follows every released waiter and reports whether it released one (`awaited`), so a completion reporter can skip settlements a waiting caller already collected.
- A settled record stays listed until its owner's disposal, service disposal, or an explicit remove by a caller that collected the terminal state itself and never handed the id out.
- start refuses work while no attached job controller serves the spec's owner, so a producer cannot start work that owner cannot collect or stop. One registry serves every composition in the process, so this question — and event delivery under `{ owners: 'scope' }` — is owner-relative rather than process-wide: registrations made from an unscoped context serve every owner, and registrations made under an agent composition's scope serve exactly the agents composed under it.
- Every job owns one output ring. Pull sources named by the spec are pumped by the registry and drained once more before settlement; pushed appends land whole. The model's consuming cursor and observers' absolute offsets read the same bytes and never disturb each other.
- Ring retention is bounded. Appends past the live cap drop the oldest retained bytes; a reader below the retained window gets a lossy read, never an error. Settlement trims retention to the settled cap and ends the stream; the ring has no separate lifecycle.

## 描述 721

Lifecycle and output events, filtered per subscription.

## 描述 722

Preflight access, validation, owner cleanup, and implementation-owned admission before starting and atomically registering work. Any preflight rejection leaves no job id or execution resource. A throwing starter leaves nothing registered; after it returns, registration cannot fail.

## 描述 723

job identity, owner, output sources, and synchronous starter.

## 描述 724

List caller-owned and unowned jobs in registration order.

## 描述 725

reading session; omission sees only unowned jobs.

## 描述 726

Project one job without changing its cursor. Throws for an unknown or foreign job.

## 描述 727

job to look up.

## 描述 728

reading session checked against the owner.

## 描述 729

Consume the ring from the model cursor and advance it to the current total. After settlement the first read also carries the producer's result. Throws for an unknown or foreign job.

## 描述 730

job to read.

## 描述 731

Read retained ring output without moving the model cursor. Resume with a previous read's `next`; an offset inside a retained chunk returns the whole chunk (its `at` may precede `from`). Throws for a negative or non-integer offset, or an unknown or foreign job.

## 描述 732

absolute byte offset to read from (0 for the retained head).

## 描述 733

Request cancellation, then mark the job stopping. A producer throw propagates without changing job state. A supplied reason is merged into terminal `detail` when the job settles `killed`. Throws for an unknown or foreign job.

## 描述 734

job to cancel.

## 描述 735

killing session checked against the owner.

## 描述 736

cancellation reason forwarded verbatim to the producer.

## 描述 737

Wait for settlement or timeout without cancelling the job. Caller abort rejects only while the job is live; after settlement the terminal projection wins. Rejects for an invalid timeout or an unknown or foreign job.

## 描述 738

job to wait for.

## 描述 739

positive finite wait bound in milliseconds.

## 描述 740

waiting session checked against the owner.

## 描述 741

optional cancellation of the wait itself.

## 描述 742

Drop one settled job's record from the visible set and announce `removed`. For a caller that collected the terminal state through its own wait and never handed the id to the model, such as a shell tool's foreground call. Throws for a job that is still live, unknown, or foreign.

## 描述 743

settled job to drop.

## 描述 744

removing session checked against the owner.

## 描述 745

Attach an effect-scoped controller that can read and stop jobs. It serves the owners its registering context's scope covers, and start refuses an owner no attached controller serves.

## 描述 746

diagnostic label; duplicate names remain independent.

## 描述 747

Owner-only Remote surface over the share-management operations.

The Gateway decides each call through remote access, so a `share-viewer` Peer is refused before a method runs; the owner Peer reaches the one implementation that owns each share-management side effect. `create` takes its Session as the `sessionId` of its single request object, so the Session resource kind's default resolver names that Session for the call without a reader declared here.

## 描述 748

Publish one Session and store the share.

## 描述 749

Session, title, access, lifetime, and both switches the owner chose.

## 描述 750

Add source Sessions to one share this host already publishes.

## 描述 751

Share and the Sessions to add.

## 描述 752

List this host's shares, refreshing titles and Liveshare server authority when this host owns the state.

## 描述 753

Stop one share locally, revoke its forks, and delete its row on the Liveshare server when reachable.

## 描述 754

Share to stop.

## 描述 755

Change one share's tier, fork switch, or both.

## 描述 756

Share and the switches to change.

## 描述 757

Replace one share's exposed plugin endpoints.

## 描述 758

Share and the selection to store.

## 描述 759

Read the endpoints plugins currently offer.

## 描述 760

Read the Liveshare server address the owner saved.

## 描述 761

Choose the Liveshare server address later shares publish to.

## 描述 762

Normalized address or null to clear the saved one.

## 描述 763

Report this host's owner identity for one Liveshare server address.

## 描述 764

Address to report, or the effective one when absent.

## 描述 765

Read the Liveshare server's durable audit trail for one share.

## 描述 766

Share whose audit is read.

## 描述 767

Check that the effective Liveshare server answers at all.

## 描述 768

Register one throwaway share to check whether this host may publish.

## 描述 769

Session the throwaway registration names.

## 描述 770

The abstract `llm` service: an adapter registry plus a streaming model-call API, interceptable via the `llm/stream` waterfall.

## 描述 771

Register an adapter for the given provider routes. Throws `LlmError` with code `DUPLICATE_ADAPTER` if any provider already has an adapter (all-or-nothing). Disposed with the fiber.

## 描述 772

every provider route this adapter should serve.

## 描述 773

the adapter that streams calls for those providers.

## 描述 774

Describe provider routes with a registered adapter.

## 描述 775

Declare provider routes an adapter plugin can activate through configuration. Registration is all-or-nothing: an empty list, invalid entry, or a provider already declared by any registration throws `LlmError` without registering the rest. Disposed with the fiber.

## 描述 776

every configurable provider this plugin owns.

## 描述 777

List every declared configurable provider, registered or dormant.

## 描述 778

Offer to interrogate provider endpoints on behalf of the settings namespace this plugin owns. The namespace is the key because that is what a configuration surface already holds from the configurable-provider directory, and because a provider being *added* has no route to name yet. Disposed with the fiber.

## 描述 779

the namespace whose profiles this discovery serves.

## 描述 780

interrogates one endpoint and must honor the supplied signal.

## 描述 781

Interrogate one provider endpoint for the models it advertises. The request describes a draft, not a stored route, so nothing here reads or writes settings or credentials — the caller owns both, and the reply is candidate metadata a surface may offer for adoption.

## 描述 782

namespace whose registered discovery serves this draft.

## 描述 783

the endpoint, protocol, and one-shot credential to use.

## 描述 784

Remote adapter for one draft provider interrogation.

## 描述 785

endpoint, protocol, and one-shot credential to use.

## 描述 786

caller cancellation supplied by the Remote carrier.

## 描述 787

Resolve the retry policy captured when one provider route was registered.

## 描述 788

registered provider route to inspect.

## 描述 789

Resolve provider-side request-image pricing for one exact route, or `undefined` when the provider is unregistered or declares none. Unknown providers degrade to `undefined` rather than throwing because callers price durable history whose route may no longer be mounted.

## 描述 790

provider route named by a request header.

## 描述 791

exact model id named by the same header.

## 描述 792

Resolve the image projection for an exact registered model route.

## 描述 793

registered provider route.

## 描述 794

exact model id.

## 描述 795

normalized image reference.

## 描述 796

Resolve the exact text one durable file occurrence contributes to every provider request in the current execution environment.

## 描述 797

durable verbatim file reference from model history.

## 描述 798

Discover models advertised by one registered provider. Catalog membership does not constrain core routing. Catalog-driven entry points may restrict selection and submission to the advertised models.

## 描述 799

Resolve and validate all metadata from the adapter that owns one exact route. The result is detached from adapter-owned objects; catalog membership remains advisory and does not control request routing.

## 描述 800

exact model id passed to the adapter.

## 描述 801

optional cancellation for adapter-owned asynchronous lookup.

## 描述 802

Validate a conversation call config against its exact model capability and materialize adapter-configured defaults. Unsupported explicit efforts reject before provider I/O; no clamping or aliasing is performed. This standalone query does not bind a later dispatch; use prepareCall when logging and streaming must share one adapter registration.

## 描述 803

provider/model route and optional request controls.

## 描述 804

optional cancellation for adapter-owned capability lookup.

## 描述 805

Resolve one call under its current adapter registration. The returned one-shot handle keeps that registration across header logging and dispatch, so HMR cannot combine one adapter's capability result with another adapter. An optional synchronous callback selects concrete controls using captured model metadata. Defaults and validation apply to its result. Callback failures and cancellation reject preparation before dispatch.

## 描述 806

provider/model route and optional concrete request controls.

## 描述 807

pure control selection, called once before defaults and validation.

## 描述 808

Stream one model call as raw chunks (token-level deltas). Replay state is retained only when the same adapter instance owns its historical provider and the target provider. Final adapter selection remains fixed through asynchronous exact-model resolution and dispatch. Adapter selection, dispatch, and iteration failures become terminal `error` or `aborted` finish chunks; middleware, nested-call, cleanup, and consumer failures remain thrown.

## 描述 809

the full request; `options.provider` selects the adapter.

## 描述 810

The LSP capability seam (`ctx.lsp`). Owns provider registration/selection and normalized query execution; exposes exactly the four operations and no protocol escape hatch.

## 描述 811

Register a provider, atomically reserving its id and every normalized extension. Any conflict or invalid input publishes nothing and throws `LspError`; the returned disposer releases all reservations. Disposed with the calling fiber.

## 描述 812

the backend to register.

## 描述 813

Select a provider by the file's extension and run one query. Selection is per-query and order-independent; no match throws `LspError` `LSP_UNAVAILABLE`.

## 描述 814

the normalized query.

## 描述 815

optional cancellation forwarded to the selected provider.

## 描述 816

Shows each connector's MCP server account in the connector account registry.

## 描述 817

Show one connector's server account on its bundle page for as long as the returned disposer has not run. The account's key is `mcp:<server>`.

## 描述 818

the server name, the bundle package, and the connector's text.

## 描述 819

Validates, mounts, probes, and authorizes MCP servers for the plugin that manages them.

## 描述 820

Resolve a server configuration and refuse what an instance would refuse when it starts.

## 描述 821

server configuration before defaults.

## 描述 822

configuration path naming the server; every failure message starts with it.

## 描述 823

Mount one server instance below the host. The instance registers its tools and holds its `serverName` until disposed.

## 描述 824

resolved server configuration, usually from {@link McpClientHost.validate}.

## 描述 825

Probe a server without mounting it: resolve its templates, connect, list its tools, and close.

## 描述 826

resolved server configuration; its startup budget does not bound the probe.

## 描述 827

whole-probe budget, listing caps, and cancellation signal.

## 描述 828

Create the explicit OAuth authorization owner of one server.

## 描述 829

resolved Streamable HTTP configuration with OAuth.

## 描述 830

called after each change of the owner's attempt view.

## 描述 831

The manager service. Reconciliation and `restart` serialize instance replacement. Probes run independently and are cancelled before replacement or disposal waits for their cleanup.

## 描述 832

Read configured and registered servers and retained runtime records without mounting or probing.

## 描述 833

Contribute one server for the calling plugin's lifetime. A registered entry is enabled while registered; its removal awaits the instance's unmount, so plugin disposal withdraws the server's tools before settling.

## 描述 834

server key and tool namespace, unique across configured and registered servers.

## 描述 835

transport, endpoint, and budgets, validated like a configured entry.

## 描述 836

Stream server views for a management surface: the current list on subscription, then the complete list again after each status or entry change.

## 描述 837

subscription lifetime; aborting ends only this stream.

## 描述 838

Rebuild one server from its current entry: dispose the live instance (if any) and mount a fresh one with a fresh reconnect budget. Incomplete cleanup blocks replacement until the Host restarts.

## 描述 839

the configured or registered server key.

## 描述 840

Probe one server for a management surface; see McpServerManager.probe.

## 描述 841

Probe one configured server without touching its live instance: resolve the entry's templates, connect, list tools, close. A disabled entry can be probed — that is how a management surface tests it before enabling. Configuration changes and manager disposal cancel the probe.

## 描述 842

probe budget, listing caps, and abort signal.

## 描述 843

Start explicit OAuth authorization, retaining the active grant until a successful commit.

## 描述 844

configured or registered OAuth entry, including disabled entries.

## 描述 845

Cancel the selected attempt and drain its work; an admitted credential commit completes.

## 描述 846

managed entry.

## 描述 847

selected attempt; stale or absent attempts are ignored.

## 描述 848

Drain authorization, probes, and connections before deleting the local grant; retain client registration. A configuration change before deletion preserves the grant and rejects.

## 描述 849

configured or registered OAuth entry; cleanup failure preserves the grant and blocks replacement.

## 描述 850

Scoped resource access plus three tools shared by configured MCP servers.

## 描述 851

Register one server and expose resource tools while that scope has providers.

## 描述 852

configured server name, unique in this scope.

## 描述 853

connection-owned resource operations.

## 描述 854

Session-log service; cold operations never construct a Session or Agent.

## 描述 855

Read current feedback from the canonical log.

## 描述 856

Session to inspect.

## 描述 857

Create or replace feedback after checking its current version. Matching no-ops retain the version and append no event.

## 描述 858

Target, desired value, and observed item version.

## 描述 859

Delete one item after checking its version; absence succeeds without an event.

## 描述 860

Session, message, and observed item version.

## 描述 861

A provider lifetime owns all converters, queued calls, and temporary files.

## 描述 862

Changes whenever engine, font, or conversion configuration is replaced.

## 描述 863

Absolute Host directory holding converted and recalculated files; consumers check that their execution world reads it.

## 描述 864

Convert Office bytes to PDF without modifying the source or writing Session events.

## 描述 865

authorized metadata and deferred bounded source read.

## 描述 866

caller cancellation; provider disposal also stops active work.

## 描述 867

Render selected pages, slides, or worksheet areas of one document as PNG images. Requests share the admission queue, concurrency, source-byte reservation, and cache with previews, and run at foreground priority.

## 描述 868

authorized metadata, deferred bounded source read, selection, and complete-result limits.

## 描述 869

Convert one document to another format at foreground priority, sharing admission, concurrency, and cache with previews, and save the result in the provider's output store.

## 描述 870

authorized metadata, deferred bounded source read, target format, and output owner and name.

## 描述 871

Recalculate every formula of one workbook at foreground priority and save formulas with refreshed cached results, sharing admission, concurrency, and cache with previews, and save the workbook in the provider's output store. This does not validate formulas or business data.

## 描述 872

authorized workbook metadata, deferred bounded source read, output format, and output owner and name.

## 描述 873

Read and convert one Office file using the Session's ordinary filesystem authorization.

## 描述 874

Session header lookup shared with workspaceFiles.

## 描述 875

absolute or workspace-relative Office path.

## 描述 876

foreground preview or speculative background work.

## 描述 877

Remote cancellation; disposal also cancels outstanding reads and conversions.

## 描述 878

Read the current rendering generation before reusing a Client PDF.

## 描述 879

Remote caller cancellation.

## 描述 880

Shared transport provider. Mounting creates no queue, identity, or network connection.

## 描述 881

Create an independent ordinary-event channel with count-based batching. The injected consumer must drain it during its fiber disposal.

## 描述 882

transport, scope, resource, queue, and diagnostic settings selected by the consumer.

## 描述 883

Create an independent byte-bounded Session-log channel. Authorization and redaction precede reporting; the consumer owns shutdown and its outer deadline.

## 描述 884

Owns the deployment's configured permission presets, the fixed Auto integration hook, and their write path. Requires a confining `ctx.shell` executor and `ctx.approval`; unmatched knob values are reported as CUSTOM_PRESET, not an error.

## 描述 885

Read the complete process-level catalog exposed to current-session UI.

## 描述 886

Switch one live Session to another preset, opened as a Remote call so a caller's Session access is decided before any preset is resolved or any knob is written. The call's `session` resource is the Session named by `request.sessionId`, per PermissionPresetSetRequest; the session controller's resolver names it.

The switch appends `permission/preset` and the changed knob events to the Session log, so persisted-only Sessions are refused: they have no live log to append to.

## 描述 887

live target Session and the preset name to switch to.

## 描述 888

Publish the fixed current-session Auto preset for the calling integration's effect lifetime.

## 描述 889

synchronous gate run before live Auto selection or restore.

## 描述 890

Resolve the preset matching the effective knob values. A still-matching last selection wins shared-bundle ties, and a still-selected Auto also matches the `never` approval policy; otherwise the first configured match wins. Returns CUSTOM_PRESET when no available preset matches.

## 描述 891

the session whose knob state is read.

## 描述 892

Resolve an available preset's knob bundle.

## 描述 893

the preset name to resolve.

## 描述 894

Build the client option for an available preset or CUSTOM_PRESET. A missing label falls back to the preset key.

## 描述 895

a configured preset key, live `auto`, or `custom`.

## 描述 896

Record a changed preset, then update each changed knob through its own setter. Selecting the effective preset again appends nothing.

## 描述 897

the session the switch belongs to.

## 描述 898

the preset to switch to; unknown names throw.

## 描述 899

`ctx.planMode`: owns logged plan state, applies and narrates selected state at step start, the `plan:policy` section, the `/plan` command, and the conditional exit tool. Client carriers expose the projection's cropped `{ active, pending }` view. Agent prompt assembly fails while the projection reader is not ready; callers must await plugin activation before running an agent.

## 描述 900

Read the logged plan state and any selected state awaiting the next accepted in-turn pre-step.

## 描述 901

The agent to read.

## 描述 902

Select whether plan mode should be active. Between turns the method appends the change immediately because no in-turn pre-step will run until another prompt starts a turn. The open-turn fold is the idle signal: agent status stays `running` through post-turn checkpointing, when no further in-turn pre-step runs. During an open turn the selection remains pending until the next accepted in-turn pre-step. Repeated selection of the current or already-pending state is a no-op. Each committed user selection contributes a user-switch notice.

## 描述 903

The agent to switch.

## 描述 904

Whether plan mode should be active.

## 描述 905

Manage profile files and apply their declared reload lifecycle.

## 描述 906

Read a bundle's long description: the Markdown file its locale `meta.detail` names in `language`, otherwise its README. An installed bundle is read from its directory without network access; an official bundle the installation offers before it is installed is read from the npm file CDNs at its offered version. Nothing is cached.

## 描述 907

the bundle's package name, as `listBundles()` lists it.

## 描述 908

the display language, such as `zh-CN`; documents fall back through its prefixes to English.

## 描述 909

`npmFileSources` names npm file CDNs to ask first for an offered bundle, in order, such as the one a Client measured as fastest; configured CDNs it omits follow, and CDNs that are not configured are not asked.

## 描述 910

Read exact plugin-version exemptions saved in this profile.

## 描述 911

Grant or revoke one exact plugin/runtime exemption and reevaluate live plugins.

## 描述 912

Exact manifest package name followed by @ and its version; never an installation spec or alias.

## 描述 913

Exact current DSH version for grants; revocation may name a previous runtime.

## 描述 914

Whether to grant rather than revoke the exemption.

## 描述 915

Required true for grants after the user accepts possible crashes and data loss.

## 描述 916

Read current plugins, including why a row cannot be changed through the profile patch.

## 描述 917

Read installed, installation-provided, and offline Official catalog bundles, plus selected non-bundle names. A dependency without a bundle patch is listed, as a `not-bundle` problem, only while it is selected.

## 描述 918

Read the registries this manager asks: the configured first one, its fallbacks in order, and what pnpm's own configuration names.

## 描述 919

Read what a spec names before installing it.

## 描述 920

One package spec: a registry name, an absolute path, a git address, or a tarball.

## 描述 921

The registry asked first.

## 描述 922

Ends a registry lookup early.

## 描述 923

Read the published versions newer than an installed registry package's version, from the first registry that answers. Official bundles follow the DSH version and are not listed.

## 描述 924

Installed profile dependency name.

## 描述 925

The registry asked first; absent, the one the package was installed from in this process, else the configured one.

## 描述 926

Ends the lookups early.

## 描述 927

Replace an installed bundle with a newer version. A registry copy updates to `name@version`, checked on the registry first: it must exist, declare a bundle, and accept the running DSH version, or nothing changes. A Git copy updates to the Git spec `options.spec` names, which must pin a full commit of the repository directory the copy came from; with HMR, a network failure or timeout reaching its repository stops the update before anything changes. pnpm reads a Git package only while installing it, so its bundle and compatibility are checked then. Either target installation is undone, profile files and modules included, before its bundle loads unless it installs `name` at `version`. With HMR the installed version is removed, so its plugins stop, and the target is installed with the same selection; when that installation fails or is cancelled, the removed version is installed again: a registry copy from the registry it came from, a Git copy from its saved spec. Without HMR the target is installed over the running version and the result reports the restart.

## 描述 928

Exact version newer than the installed one.

## 描述 929

The registry asked first, as for `listVersions`; the Git spec of `version`, required for and accepted only by a bundle `listBundles` lists with `update: 'git'`; and the request id naming the progress and the target installation's logs and cancellation.

## 描述 930

Persist a plugin entry's desired enablement and apply it on live profiles.

## 描述 931

Loader entry identity returned by listPlugins.

## 描述 932

Whether the plugin should run.

## 描述 933

Select or remove a bundle layer while retaining installed dependencies.

## 描述 934

Bundle package name.

## 描述 935

Whether the bundle contributes its patch layer.

## 描述 936

Install a package using the same pnpm implementation as dsh plugin. GitHub repositories get a connection check bounded by githubConnectionTimeoutMs before pnpm starts; only network failures or timeouts stop installation, and a stop streams the check's diagnostic as the installation's install-log run under its request id, while pnpm owns authentication and transport fallback. An HTTP(S) Git URL on another host is installed over SSH instead when access probes bounded by gitTransportTimeoutMs find that only SSH can read it. A run that fails, is cancelled, or adds a package without a bundle patch restores `package.json` and `pnpm-lock.yaml` as they were; downloaded files can stay.

## 描述 937

One package spec, including local paths relative to the invocation directory.

## 描述 938

Whether to activate the installed bundle (defaults to true), the request id a cancellation names, the pending build scripts to allow, whether to save an exact dependency, and the registry asked first.

## 描述 939

Recover the result of an active installation without cancelling it.

## 描述 940

The id supplied when installation started.

## 描述 941

Stop an installation this manager owns and wait until its files are back.

## 描述 942

The id the installation was started with.

## 描述 943

Unload and remove a profile-owned bundle dependency through dsh plugin's pnpm path; a selected name no dependency holds is only deselected.

## 描述 944

Installed dependency or selected bundle name.

## 描述 945

Fetches, validates, and caches configured market indexes; annotates entries with the profile's installation facts.

## 描述 946

List the configured index sources without fetching them.

## 描述 947

Replace the configured index sources through Settings, without remounting this service. `plugin-market/changed` announces the committed list. A URL already configured is kept as written, so a client can add or remove sources beside one that `listIndexes` reports as unusable.

## 描述 948

index URLs in display order.

## 描述 949

Return one page of the plugins of a configured index that match a query. Concurrent reads of a URL share one fetch; a successful document is reused for `cacheTtlMs` unless `refresh` is set. Matching and ordering read only the document; installation status and compatibility are computed for the returned page on every call.

## 描述 950

a configured index URL.

## 描述 951

text, filters, order, page, and whether to bypass the cached document.

## 描述 952

Read one plugin of a configured index, using the cached document as `search` does.

## 描述 953

the plugin's package name.

## 描述 954

Read the long description of one listed version of a plugin market entry, from the version's source: the npm file CDNs for a public npm version, or its pinned Git commit. The Markdown file the package's locale `meta.detail` names in `language` comes first, then the package's README, then the README of the entry's `repository`, or for an npm version without one, of its `package.json` `repository`, at the default branch. An npm version from another registry has no readable package files, so only the entry's `repository` is read.

## 描述 955

one listed version.

## 描述 956

`refresh` reads again instead of reusing a result cached for `cacheTtlMs`; `npmFileSources` names npm file CDNs to ask first for an npm version, in order; configured CDNs it omits follow, and CDNs that are not configured are not asked.

## 描述 957

Catalog lookups for card text and the enabling behind the `enable_official_plugin` card.

## 描述 958

Read the current catalog text for a logged card.

## 描述 959

Exact live root resolved by the Gateway from the Session id.

## 描述 960

The card's id, never a package supplied by the browser.

## 描述 961

Compares public registry responses on the Host; the Client owns the initial selection.

## 描述 962

Race npm and npmmirror HTTPS ping responses through the Host's fetch proxy. Concurrent readers share a probe; a winner cancels and awaits the other request.

## 描述 963

Authenticated event intake; disabled instances do not inspect identity or accept new events.

## 描述 964

Read the collection policy.

## 描述 965

Stream the effective policy initially and after live configuration edits.

## 描述 966

subscriber lifetime.

## 描述 967

Submit selected Desktop fields with cached static environment and fresh identity. The first intake waits for bounded environment queries; concurrent intakes share them. Missing identity is omitted; failed environment fields carry fixed reasons.

## 描述 968

typed product event without message contents or credentials.

## 描述 969

Host analytics sender. Mounting alone sends nothing; the owning fiber drains it on unload.

## 描述 970

Enqueue one selected product event without waiting for network delivery. Queue admission and shutdown completion are not collector or warehouse acknowledgements.

## 描述 971

caller-owned event containing only approved analytics fields.

## 描述 972

Current profile facts; scheduling and mutation belong to their callers.

## 描述 973

Packaged applications supply their bundled runtime instead of a PATH executable.

## 描述 974

Bundle packages used to start this process, before any persisted edits.

## 描述 975

Absolute command-line overlay files in argv order, read on every composition and applied above profile and home patches.

## 描述 976

Launch-time DSH_TELEMETRY_DISABLED value; any non-empty value opts out.

## 描述 977

Registers one `ctx.ptcRuntime` implementation. Program, budget, abort, and substrate failures resolve in PtcRunResult; only Service Definition contract misuse rejects, with PtcRuntimeError. Implementations bridge structured-cloneable bindings, materialize each declared namespace rejection class, treat programs as hostile peers, isolate distinct state owners, and terminate and await in-flight runs during disposal.

## 描述 978

The source language run expects `program` to be written in, as a lowercase identifier. Informational, not gating — a consumer that generates language-specific presentation (typed SDK stubs, usage instructions) switches on it and fails loud on a language it cannot present. The shipped Node backend and `dsh-tool-executor-ptc` support `'typescript'`. Other languages require their own consumers.

## 描述 979

The execution substrate, as a lowercase identifier. Informational, not gating — a descriptor so deployments and diagnostics can tell backends apart, not a security claim. Well-known values: `'worker-thread'`, `'process'`, `'container'`.

## 描述 980

Release an owner's retained environment and await its execution resources. Stateless providers have no retained resources to release.

## 描述 981

The exact object supplied as the request's state owner.

## 描述 982

Register source evaluated once when each execution environment is created. Registration must precede the first run admission; only one initializer may be registered. Current bindings are installed before initialization. Its completion is discarded; logs, timeout, cancellation and output bounds share the first run. Initialization failure discards the environment without executing the user program or rolling back external effects.

## 描述 983

Initialization source in the provider's language and format.

## 描述 984

Resolve supported options and provider defaults before execution.

## 描述 985

Program, bindings, cancellation and optional execution choices.

## 描述 986

Execute resolved inputs; program outcomes resolve as result fields.

## 描述 987

directory, deadline, program, bindings, cancellation and supported policy.

## 描述 988

Registry of access policies, the Gateway's access decisions, list filtering, and the per-Peer access snapshot. Every composition that mounts the Gateway mounts this service too.

## 描述 989

Register the policy of one non-owner principal kind in the caller's fiber; open snapshots are recomputed on registration and removal.

## 描述 990

the principal kind the policy serves; never `owner`.

## 描述 991

business-owned bindings and refusal reasons for principals of `kind`.

## 描述 992

Report that the bindings or condition answers for `principal` may have changed. Business packages call this on every grant, revocation, mode change, and expiry; open snapshots re-push, and the next failure of each policy is logged again.

## 描述 993

affected principal; omitted for every principal.

## 描述 994

Gateway-only: decide one request whose resources the Gateway resolved. The owner is allowed, and so is `remoteAccess/follow`: every Peer reads its own snapshot. Otherwise the action is allowed only when, on every listed resource, some binding of the principal's policy names that resource, has a role listing the action, and has no condition or a condition that allows. `bindings()` is called once per decision.

## 描述 995

the caller or recipient, the action, the resources it touches, and a call's arguments.

## 描述 996

Filter items inside a Remote method. The invocation is read from the Context that accessed this service, so call it as `this.ctx.remoteAccess.allows(resource)` from the Remote method. Each check reads the policy's bindings again, so a long-running stream sees binding changes from the next check on.

## 描述 997

resource of one result item.

## 描述 998

The baseline a page opens with before its snapshot stream connects; every index the webServer renders carries it under REMOTE_ACCESS_SNAPSHOT_KEY for the Peer the page speaks for.

## 描述 999

the page's caller identity.

## 描述 1000

Stream the calling Peer's access snapshot: one baseline, then `upsert` and `remove` frames after each `invalidate()` and each policy registration or removal that changes a grant. The owner receives only `{ owner: true }`. The generation ends when `signal` aborts or this service unloads, so a reloaded service starts every reader from a fresh baseline.

## 描述 1001

generation cancellation.

## 描述 1002

Owner-authorized browser login through QR codes, private links, or pairing requests.

## 描述 1003

Read prerequisites and the state of one invitation without disclosing its credential.

## 描述 1004

invitation to inspect, or null to inspect only deployment prerequisites.

## 描述 1005

Authorize a new browser by generating a one-use login invitation; replaces any older invitation.

## 描述 1006

Read the advertised URL carrying the process launch token; QR invitations are unchanged.

## 描述 1007

Cancel an unused invitation; this never revokes a browser session already issued.

## 描述 1008

invitation being cancelled; an older ID cannot cancel a replacement.

## 描述 1009

Read pending requests without the credentials used to collect their sessions.

## 描述 1010

current Remote call's cancellation.

## 描述 1011

Approve or deny one displayed code; the first decision is retained across retries.

## 描述 1012

request selected after comparing its code with the applicant's screen.

## 描述 1013

allow or deny full owner access for the requesting browser.

## 描述 1014

current Remote call's cancellation before the decision commits.

## 描述 1015

Abstract process-sandbox service. confine must return enforcing argv or fail closed at wrap or runner-execution time; silent unconfined passthrough is forbidden. Functional probes arbitrate multi-runner chains and may be skipped for a sole candidate, whose own refusal remains the fail-closed end.

## 描述 1016

Wrap `argv` so it executes confined under `policy` on this host; the caller spawns the returned argv in place of its own.

## 描述 1017

the exact argv the caller is about to spawn (program plus arguments), NOT a shell string — a shell-shaped consumer passes `['bash', '-c', command]`.

## 描述 1018

the file-effect policy this execution runs under, carried per call (see {@link SandboxPolicy}).

## 描述 1019

cancellation while the provider resolves the policy and runner.

## 描述 1020

The sandbox-policy service (`ctx.sandboxPolicy`). Owns the deployment default mode, fallback workspace root, session-scoped directory grants, and request-time policy section. Tool layers call resolve for each execution so a session's mode log and immutable cwd travel together to every enforcing capability.

## 描述 1021

The deployment default mode — the fallback beneath a session override.

## 描述 1022

The absolute `workspace-write` fallback root for calls without a session cwd.

## 描述 1023

The frozen extra writable directories shared by every resolved policy, or `undefined` for none.

## 描述 1024

Resolve the complete policy for one capability call. An approved explicit mode outranks the session's last `sandbox/mode` event, which outranks the deployment default. A session's working directory is its workspace-write boundary, so a Host move of the Session moves the boundary; the configured root is the fallback for agentless calls and, without the working-directory service, sessions without a header directory. Configured extra roots and this Session's active registrations are snapshotted together; existing operations and processes keep their policy.

## 描述 1025

optional session and approved mode override.

## 描述 1026

Permit writes under one directory in this Session's future workspace-write operations. The calling context owns the effect; disposal removes only this registration. Other grants to the directory remain effective. Existing operations and persistent processes retain their resolved permissions. Grants are runtime-only and must be registered again after resume or fork. On Windows, only harness file tools honor extra grants; process permissions stay unchanged.

## 描述 1027

exact live Session receiving the grant; other Sessions and agentless calls are unaffected.

## 描述 1028

absolute execution-world path; execution rejects missing, non-directory, or symlinked paths.

## 描述 1029

Read the session override without applying the deployment default.

## 描述 1030

Shared management service; reads and management writes never activate a Session, and only delivery creates or resumes one.

`sessionPersistence` supplies header-only target validation and the `session/flush` listener that acknowledges durable inbox delivery through `ctx.sessions.flush()`.

## 描述 1031

Read effective delivery limits without loading or activating a task.

## 描述 1032

Create one task with a Host-generated identity for a human Remote caller.

## 描述 1033

Title, prompt, recurrence, and delivery destination.

## 描述 1034

Cancellation checked before the durable write begins, including after FIFO waits.

## 描述 1035

Create one task and record the acting Agent's Session as involved; the Remote form omits that Session.

The record is built from the clock reading taken before the request joins the serialized queue. A `session` target must exist and must not belong to a delegated child; a `new_once` target reserves its Session identity.

## 描述 1036

Session of the acting Agent, or undefined for a human caller.

## 描述 1037

Read one page of Host tasks without activating target Sessions.

## 描述 1038

Optional activity filter, page size, and offset.

## 描述 1039

Remote form of the shared Host-wide list.

## 描述 1040

Read every Host task without a page bound or Session activation.

## 描述 1041

Read one task without activating its target Sessions.

## 描述 1042

Task identity.

## 描述 1043

Read one page of saved deliveries without activating or reading a target Session.

## 描述 1044

Task identity, explicit page size, and optional exclusive cursor.

## 描述 1045

Remote form of the target-based ScheduleService.history; an invalid limit rejects with `schedule/input-invalid`.

## 描述 1046

Task identity, explicit limit, and optional exclusive message cursor.

## 描述 1047

Deliver one task now without consuming or moving its scheduled occurrence; an archived destination Session rejects with `schedule/target-archived`.

## 描述 1048

Cancellation checked after entering the delivery transaction and before delivery.

## 描述 1049

Delete every ended Host task, leaving active tasks armed.

Ended tasks never schedule another delivery, so the removal changes no pending target and no timer is recomputed. Rows are enumerated and removed in one FIFO slot, so a delivery ordered behind this call ends its task after the enumeration rather than during it. The batch is one domain write: a normal failure rejects with every listed row still stored, while a backend `unknown-state` failure may have removed rows and quarantines the Host domain, so later schedule operations reject until the domain is reopened. A successful nonempty batch emits `schedule/changed` without Agent notices. A rejected batch announces `schedule/changed` because it does not establish which rows landed, and clients then re-read the catalog.

## 描述 1050

Update or delete one task for a human Remote caller; an invalid patch rejects with `schedule/input-invalid`.

## 描述 1051

Task identity and one update or delete operation.

## 描述 1052

Update or delete one task and record the acting Agent's Session as involved; the Remote form omits that Session.

An update applies every patch field in one write and recomputes the next occurrence when the rule changes or the task resumes. A supplied `expectedUpdatedAt` that differs from the stored value returns `schedule_conflict`.

## 描述 1053

Host service backing the generated `ctx.remote.session` namespace.

## 描述 1054

Resolve or resume one ordinary Session for another Host API domain.

## 描述 1055

Session identity whose Agent owns the operation.

## 描述 1056

Read all visible Session rows without resuming an Agent.

## 描述 1057

reserved empty list request.

## 描述 1058

cancellation for persistence reads and summary generation.

## 描述 1059

Search visible Session content without resuming an Agent. A non-owner receives only the hits whose Session `allows()` admits; `hasMore` describes the bounded result before that filtering.

## 描述 1060

literal message-content query.

## 描述 1061

cancellation for list and search reads.

## 描述 1062

Create one ordinary Session for a new conversation, reusing the named blank Session while it is reusable.

## 描述 1063

optional blank Session to reuse, location, and Agent preset.

## 描述 1064

Select one Session-local model after explicitly resuming the Session; save the default in the background.

## 描述 1065

Session identity and requested model selection.

## 描述 1066

Select the first available account model after login when no provider API key is configured.

## 描述 1067

Describe every currently routable model for Host-generation selectors.

## 描述 1068

Report whether this deployment can hand a Session workspace path to a native desktop.

## 描述 1069

Describe the serving desktop for authenticated file-action routes.

## 描述 1070

Verify one path through the composed filesystem and open it on the Host desktop.

## 描述 1071

path after best-effort Session workspace resolution.

## 描述 1072

caller lifetime; abort terminates the native command.

## 描述 1073

Query current file handlers on the serving desktop without activating an Agent.

## 描述 1074

file path in Host filesystem syntax.

## 描述 1075

caller lifetime, propagated to filesystem and desktop queries.

## 描述 1076

Rename one Session after explicitly resuming it.

## 描述 1077

Session identity and proposed title.

## 描述 1078

Fork one cold-readable exact event prefix into a new Session. An omitted boundary selects the latest completed-turn prefix; an open cut receives synthetic fork closers.

## 描述 1079

source Session, optional exact inclusive event boundary, and migration preflight choice.

## 描述 1080

Admit one prompt after explicitly resuming its Session.

## 描述 1081

Session identity, prompt content, source metadata, and delivery mode.

## 描述 1082

caller cancellation before prompt admission begins.

## 描述 1083

Read one image from the attachment store after gateway authorization.

## 描述 1084

image reference and gateway permission scope; Session existence is not checked.

## 描述 1085

Mutate one still-pending queue occurrence, resuming a cold Agent first.

## 描述 1086

Session, queue item, and requested mutation.

## 描述 1087

Cancel one active Agent turn without dropping its pending inbox.

## 描述 1088

Session whose active Agent turn is cancelled.

## 描述 1089

Read one cold-safe, message-aligned Session history page.

## 描述 1090

durable address, optional fixed cut, backward cursor, and page budget.

## 描述 1091

cancellation for persistence reads.

## 描述 1092

Subscribe to Session events without reading a snapshot.

## 描述 1093

Session address.

## 描述 1094

subscription cancellation.

## 描述 1095

Subscribe to Session projection changes.

## 描述 1096

target Session.

## 描述 1097

Read passive Session state.

## 描述 1098

read cancellation.

## 描述 1099

Subscribe to complete Session state replacements.

## 描述 1100

Wait for Session quiescence or pending input with bounded assistant output.

## 描述 1101

Session, wait bounds and output window.

## 描述 1102

Follow one Session log from its opening or resume cursor.

## 描述 1103

durable address and last committed sequence already held by the caller.

## 描述 1104

Read exact projections, returning cached hints only when migration is required.

## 描述 1105

Session whose current values are required.

## 描述 1106

cancellation for the Session read.

## 描述 1107

Stream a complete live-control baseline followed by replacement frames.

## 描述 1108

Host Remote through which a product surface records a Session-level remark.

## 描述 1109

Record one remark on a live Session.

## 描述 1110

target Session plus the optional text and category.

## 描述 1111

Host Remote adapter over the composed file-reference provider.

## 描述 1112

List file and directory candidates for one Agent's working directory.

## 描述 1113

target Agent resolved from the Session identity on the wire.

## 描述 1114

Incremental Session-log contributor with caller-owned upload exclusions.

## 描述 1115

Exclude matching requests before reading or preparing their log contribution. Any matching rule suppresses both the field and its acceptance callback. With no matching rules, normal upload eligibility applies. A throwing rule fails this contribution; the request-extension registry omits it and reports the error.

## 描述 1116

synchronous, side-effect-free predicate; `true` skips this upload.

## 描述 1117

Durable append-only session storage addressed through per-session handles.

Storage semantics shared by every backend: events are contiguous from seq 0 and never rewritten; a torn physical tail is never returned to a reader and is truncated by the write path before its first append; reads validate current-format records only and refuse unknown vocabulary fail-closed. `append` persists best-effort; `flush` — per handle or service-wide — is the durability barrier.

Visibility: a created session is observable through `stat`/`list`/`open` in this process from the moment `create` resolves, even while a backend defers physical materialization (a pure optimization); other processes see the session only once it materializes, and a session that never materialized before a crash never existed. `SessionHandle.flush` forces materialization.

Freshness: once an `append` or `flush` resolves, reads started afterwards on this backend instance observe at least that prefix.

## 描述 1118

Process-local instance identity, stable through Context proxies and distinct after service replacement.

## 描述 1119

Create a new stored session and take its write ownership. With `parentSource`, store the complete fork history before resolving; a backend may share the parent's stored prefix or copy it. A failed creation releases acquired write ownership; already committed history remains stored.

## 描述 1120

the immutable header (id, version, cwd, lineage) to store.

## 描述 1121

cancellation, inherited-prefix count, and optional fork source.

## 描述 1122

Open an existing stored session.

Returned `read` handles retain no write ownership and work while another handle (or process) holds write ownership. A first legacy read open may acquire ownership temporarily to import history into the selected backend. `write` atomically claims single-writer ownership; an existing active owner rejects.

## 描述 1123

the stored session to open.

## 描述 1124

`read` or `write`.

## 描述 1125

Flush every active write handle owned by this service instance in one durability barrier: each handle's routed live events drain durably and its session materializes, exactly as that handle's own `SessionHandle.flush` would. Read handles buffer nothing and are untouched. A handle closed concurrently counts as flushed — close itself drains durably.

## 描述 1126

Observe one stored session without reading its event log or taking ownership.

The snapshot's `revision` is an opaque change token comparable only against revisions from the same service instance and session id: equal revisions may be treated as an unchanged log; unequal revisions promise nothing. Write-ownership churn does not change a revision. It exists for derived read-model caches keyed off `stat`/`list`; it plays no part in open, read, or resume.

## 描述 1127

the stored session to observe.

## 描述 1128

List every stored session visible to this process, in no promised order.

## 描述 1129

The persisted projection cache service. Opens the `session_projcache` domain at init, checkpoints live sessions on a throttled write-behind (count/interval triggers from Config) plus three mandatory points — session creation, `turn/end`, and session disposal (the live-to-cold moment) — and serves the cached rows for a session header. Every durable write is fail-soft: failures log a warning and the cache self-heals on the next write.

## 描述 1130

The zero-I/O listing read: whole values viewed straight from the stored rows (version-matching keys only) of the record bound to the caller's lifecycle. The header is the only identity witness a listing holds, so this face matches the lifecycle identity (`formatVersion`, `createdAt`, `cwd`, `isSeeded`) and not the inherited cut: within one format generation the cut is fixed at fork time, so it distinguishes no lifecycle the other fields do not, and a viewed value never seeds a fold. The view is as stale as the last durable checkpoint but never wrong and never from an unrelated log. Its `asOfSeq` is the lowest watermark among the served rows: the stored record's own position, which the header cannot relate to the log the caller later opens. The Session list therefore labels the block as cached, and the client lets every value the connected Session produces supersede it whatever this number says.

## 描述 1131

the listed session's header (identity witness; no log read).

## 描述 1132

optional projection keys required by the caller's audience.

## 描述 1133

Read only a predecessor checkpoint's title as a zero-I/O listing hint.

The authoritative Session header supplies the lifecycle identity. A cache checkpoint can lag that log but cannot lead it because writes flush the log first, so a matching predecessor title is a genuine (possibly stale) fact from this Session. The registry still requires the current title projection's row version and schema. No other predecessor projection is exposed: format normalization can change their current meaning, and the cachedSnapshot / hydration paths continue to reject them.

## 描述 1134

authoritative listed Session header.

## 描述 1135

Hydrate projection cells for an already-prepared Session without another persistence read. The cache seeds matching rows; the supplied exact log advances every unit to the observation cut. No checkpoint is written because the logical observation may contain recovery events not yet durable.

## 描述 1136

exact unpublished Session retained by persistence.

## 描述 1137

exact logical event prefix represented by the observation.

## 描述 1138

Durably checkpoint one live session NOW (all mandatory points call this; tests and carriers may too). The registry cut is snapshotted at this boundary (states are live references), then the session's record is replaced on the domain's write chain. NOT fail-soft — callers on the fail-soft paths contain it.

## 描述 1139

the live session to checkpoint.

## 描述 1140

Cold-read one session's projections from its complete log. Each unit is seeded from the identity-checked cached rows — the registry skips `apply` for the already-folded prefix (events at or below the row's `seq`) — and the refreshed checkpoint is written back (fail-soft, fire-and-forget), so the first cold read creates the cache row and later ones seed from it. The caller supplies the complete log in seq order: this service never consults the persistence layer.

## 描述 1141

the stored session header (identity witness).

## 描述 1142

exact inherited prefix length for projection initialization and identity.

## 描述 1143

the session's complete log, in seq order.

## 描述 1144

`ctx.sessionProjections`: the projection unit table and its drive. The service subscribes to `session/event` once; every committed event passes every registered unit's `apply` (eager drive). A changed state reference computes the next client view; the change feed is notified only when its raw result changes by `Object.is`. Cells build lazily — a unit registered after events flowed, or a session older than the registry, folds `init` over the in-memory log on first touch (event or read). Consumers declare `sessionProjections` as a required injection, await registration during activation, and retain its ready handle. Registrants sharing a key share one unit and are counted. The last release removes the unit from live drives, restores, and client snapshots, while checkpoints keep each Session's last cell of it until the key registers again and the new unit refolds the log; retained handles still fold new events on demand using the original unit.

## 描述 1145

Register one domain's unit on the calling context's fiber. Fiber or handle disposal releases one reference; the final release removes live participation. Retained handles remain readable after release. Callers must await registration before publishing consumers; registration may perform asynchronous work.

## 描述 1146

key, state schema, pure unit functions, and stateVersion.

## 描述 1147

Register one host-only unit. Its state is omitted from client snapshots and always checkpointed like every other unit. Callers must await registration before publishing consumers; registration may perform asynchronous work.

## 描述 1148

Subscribe to the change feed. The registration is an effect on the calling context's fiber.

## 描述 1149

called once per client-visible unit whose raw view changed by `Object.is`, per committed event.

## 描述 1150

Subscribe to the event-level change feed. The registration is an effect on the calling context's fiber. The listener runs synchronously inside the committed event's `session/event` handling, once after every unit has been driven and after every onChanged call for that event. If a unit or an onChanged listener throws during that drive, the listener still receives the changes made before the throw.

## 描述 1151

called once per committed event that changed at least one client-visible unit's raw view by `Object.is`.

## 描述 1152

One consistent cut over every registered client-visible unit for one session, read from the watermark cache (missing cells fold lazily over the in-memory log). Only the returned units are computed: other units, including Host-only units without `wire`, are neither folded nor advanced by this read. Fully synchronous — every value and `asOfSeq` reflect the same log position. Each value passes its unit's `viewSchema` before leaving.

## 描述 1153

the session whose projection values are read.

## 描述 1154

optional client-visible outputs; only these units are computed.

## 描述 1155

The keys a Session summary carries: every registered client-visible key whose unit does not declare `summary: false`. The returned set is stable — the same instance on every call — until a registration or its disposal changes the key table, so a consumer may hold it across rows. Callers pass it to a key-taking read face such as `snapshot(session, summaryKeys())` or `viewCheckpoint(rows, summaryKeys())`; those faces use the set as-is.

## 描述 1156

State-level checkpoint of every persisted unit for one session, read from the watermark cache (missing cells fold lazily over the in-memory log). This is the write side of the persisted projection cache: the returned rows are the `(key → {ver, seq, val})` part of the durable `(sessionId, key, ver, seq, val)` rows. Every `val` is a DETACHED structured clone — never the live cell reference: the watermark cache is this registry's authoritative mutable state, and a caller reaching the live reference could corrupt every subsequent snapshot and frame through it (plain JSON by the unit contract, so the clone is total). A released unit contributes the Session's last cell. The registry no longer advances that cell, while a retained handle read still advances it forward, so a writer running after a plugin unloads keeps that unit's latest state; a Session that has no cell of it gets no row. restore folds only live units, so its refreshed rows omit released units.

## 描述 1157

the session whose unit states are checkpointed.

## 描述 1158

The stored seq a restore tail read over `checkpoint` must start at: one event BELOW the lowest usable watermark (a row is usable when its `ver` matches the live unit's `stateVersion`; an absent or mismatched row pulls the floor to `0` — that key must refold the full log). The one-below anchor is load-bearing: the tail then proves how far the stored log still extends, so restore can detect a log that shrank below a row's watermark (crash-repair truncation) instead of serving the stale row as current — an empty tail read from the anchor yields an end below every watermark and the restore rejects for a full re-read.

## 描述 1159

persisted rows for one session (possibly stale or empty).

## 描述 1160

View a checkpoint's rows without any log read: for every registered client-visible unit whose row's `ver` matches, serve the schema-validated `view` of the schema-validated stored state; mismatched, malformed, or absent rows leave their key absent (a cold or listing consumer treats it as not-yet-available and a fuller read path refolds it). The zero-I/O rung of the read ladder — values are as stale as their rows, never wrong.

## 描述 1161

optional wire keys to view.

## 描述 1162

Cold read: fold every persisted unit over a stored log suffix, seeding each from its checkpoint row when usable — the one read recipe (cached state + forward tail replay + `view`) applied without a live `Session`. Call with the stored events at or past `restoreFloor(checkpoint)` (a `SessionHandle.read` slice) and that same floor as `baseSeq`; the floor's one-below anchor makes the supplied end honest, so a shrunk log is detected here. A row is usable iff its `ver` matches the live unit's `stateVersion`, it does not predate `baseSeq` (`seq >= baseSeq - 1`), and it does not claim events past the supplied end (`seq <= endSeq`); an unusable row is discarded and its key refolds from `init` — which is only sound over the full log, so a discarded row with `baseSeq > 0` throws (the caller re-reads from seq 0, e.g. after a crash-repair truncation shrank the log below a row's watermark).

## 描述 1163

the stored events with `seq >= baseSeq`, in seq order.

## 描述 1164

the seq `events` starts at (its first event's seq when non-empty).

## 描述 1165

immutable metadata for the Session being restored.

## 描述 1166

exact fork-inherited prefix length supplied to unit initialization.

## 描述 1167

Restore an exact cut and install its states on the supplied prepared Session. A later publication reuses these cells; ordinary live reads and event drive advance any constructor-owned suffix exactly once.

## 描述 1168

exact prepared Session that owns the restored log prefix.

## 描述 1169

persisted rows for this Session lifecycle.

## 描述 1170

exact events at the observation cut.

## 描述 1171

first supplied event sequence.

## 描述 1172

Unified live-preferred session query service.

Exact reads, filters, and traces are backend-independent concrete behavior. A backend implements full-text observation, reconciliation, ranking, cursor generations, and query execution on the same `ctx.sessionQuery` service.

## 描述 1173

Read the metadata that summarizes one live or prepared Session in a Session list.

## 描述 1174

live or prepared Session to summarize.

## 描述 1175

Observe one exact live or prepared Session without a persistence listing preflight.

## 描述 1176

logical Session identity.

## 描述 1177

cancellation and projection selection for this read.

## 描述 1178

Search the live-preferred logical corpus and group by session.

## 描述 1179

query text, metadata filters, page size, and cursor.

## 描述 1180

optional cancellation control.

## 描述 1181

Search events within one live-preferred logical session.

## 描述 1182

target session, query text, filters, page size, and cursor.

## 描述 1183

List the complete logical corpus using live-preferred records.

## 描述 1184

optional cancellation for persistence listing.

## 描述 1185

Read and replay-validate one complete logical session log without making it live.

## 描述 1186

live or persisted session id to read.

## 描述 1187

Filter the complete logical corpus with provider-independent predicates.

## 描述 1188

ANDed session metadata and availability clauses.

## 描述 1189

Fold the latest log-backed title from one live-preferred logical session.

## 描述 1190

optional cancellation for source resolution and title folding.

## 描述 1191

Fold the latest title and return its source header from one corpus observation.

## 描述 1192

Fold titles for unique sessions from one cancellable corpus observation.

Results preserve first-occurrence input order. Operational failures stay isolated per session, while cancellation rejects the complete operation.

## 描述 1193

live or persisted session ids to observe.

## 描述 1194

optional cancellation shared by all source reads.

## 描述 1195

List lightweight raw-log event records for one logical session.

## 描述 1196

live-preferred session id to read.

## 描述 1197

Scan first-party semantic event documents with provider-independent filters.

## 描述 1198

live-preferred session id to scan.

## 描述 1199

ANDed metadata and literal-text predicates.

## 描述 1200

Read one session's complete current model surface from one corpus observation.

## 描述 1201

Trace known ancestry and descendants from one corpus observation.

## 描述 1202

logical session id to trace.

## 描述 1203

Trace one event's direct positional replacements and cited source events.

## 描述 1204

target session id and event seq.

## 描述 1205

optional cancellation for persisted source resolution.

## 描述 1206

Read one full event plus a bounded raw-log context window.

## 描述 1207

target session/seq and context sizes.

## 描述 1208

Exact-read consumer that prepares immutable cross-session message context.

## 描述 1209

List reference candidates, ranked by working-directory affinity.

Discovery runs at keystroke rate, so titles and subagent labels only ever come from projection reads; sessions without either fall back to their id.

The list names every Session the session index holds, whatever identity the caller acts for; it is not narrowed to Sessions that caller else can read. A share viewer therefore learns the id, title, and working-directory path of each Session on the owner Host, and prepare reads the snapshot of a cited Session without asking who cited it. That exposure is a recorded LiveShare limitation, not a grant: narrowing the list is deferred.

## 描述 1210

target agent; self is excluded and its cwd drives ranking.

## 描述 1211

optional search text: label and display title match fuzzily, session id and working directory as substrings. Matches keep the working-directory affinity order; relevance breaks ties within it.

## 描述 1212

optional positive result cap.

## 描述 1213

optional cancellation boundary for host autocomplete teardown.

## 描述 1214

Remote face of listCandidates: the configured candidate limit applies, and every candidate carries the canonical mention a host inserts into the prompt draft.

## 描述 1215

optional search text, matched as {@link listCandidates} matches it.

## 描述 1216

Snapshot all references for one accepted direct message and return one aggregated durable context. Automatic budgets use the context capacity of `route`. Missing model capacity or adapter uses 64 KiB; other metadata lookup failures and cancellation reject preparation. Truncated previews include omission facts and a full-snapshot spill locator, or an explicit unavailable notice. Cancellation prevents context publication, including when storage completes after cancellation.

## 描述 1217

target agent; references to it are rejected.

## 描述 1218

already host-normalized readable message content.

## 描述 1219

structured source sessions in mention order.

## 描述 1220

provider and model whose context capacity sizes the previews.

## 描述 1221

optional cancellation boundary for the active turn.

## 描述 1222

In-memory session store (`ctx.sessions`).

Persistence is intentionally not implemented here — the agent lifecycle attaches a session-log writer to each published session's write handle; a session published outside that lifecycle persists nothing.

## 描述 1223

Register one event interpreter for live creation, restore, and fork. Disposing the contribution makes sessions that used it refuse further derivation.

## 描述 1224

pure definition owned by the event's plugin.

## 描述 1225

Create a session owned by the calling fiber: disposing that fiber stops event notification and removes the session from the store. `options.seed` populates the session with a copy of those events (replay/fork); `options.meta` attaches creation metadata (validated absolute `cwd`, seed and parent lineage, and delegation depth) as the immutable SessionHeader (the store fills `version`/`id`/`createdAt`).

For an agent whose session must be torn down IN ORDER with its loop (so the loop's final events are published before the store attachment ends), do NOT use this — fold the session lifecycle into the agent's own effect via prepare + enter + announce (see `dsh-agent-loop`'s creation transaction).

## 描述 1226

the session id; omitted, the store mints `session-<n>`.

## 描述 1227

seed events and/or creation metadata for the header.

## 描述 1228

Build a session WITHOUT entering it into the store — validate the id/cwd and construct the Session (with its immutable SessionHeader). Pairs with enter + announce: a caller that owns a composite `ctx.effect` (the agent factory) folds the session lifecycle into that ONE effect so a fiber unload tears the session + agent down as a single ORDERED chain rather than as racing sibling effects — which would remove the publication hooks before the driver's closing events commit, dropping them.

## 描述 1229

seed events and/or creation metadata for the header. With `eventState`, every seed event is either independently owned or any shared value is deeply frozen; {@link Session.fromRestore} validates and adopts those values without copying or freezing them.

## 描述 1230

Enter a session into the store: install the module-private append publication hooks and add it to the store. Writes remain disabled until announce completes successfully. Returns the DETACH disposer (hooks + store removal). Does NOT emit `session/created` — the caller yields this disposer inside its effect and THEN calls announce, so a throwing `session/created` listener rolls the attach back instead of leaking it.

Re-checks the id for a duplicate: `prepare` and `enter` are public cross-package primitives and a caller may interleave arbitrary work (or another create) between them, so a stale prepared session must NOT overwrite a live store entry of the same id — its detach disposer would later delete the REAL session. The create convenience and the agent factory call the two back-to-back so they never trip this, but the public API cannot assume that.

## 描述 1231

an unentered session; independent instances become store-owned.

## 描述 1232

Emit `session/created` exactly once for an entered session (with the carrier enter captured). Separate from enter so the caller can yield the detach disposer first (rollback safety — see enter). The Session remains read-only throughout synchronous dispatch; successful completion enables appends. A failed announcement leaves it read-only and cannot be retried.

## 描述 1233

the entered session to announce to listeners.

## 描述 1234

Dispatch the awaited `session/flush` durability checkpoint for `session`, with the carrier captured at enter. THE flush entry point: the store owns the carrier, so callers (the checkpoint policy's per-request barrier, goal-round-driver's idle checkpoint, teardown drains, and consumers that flush themselves before reading storage) must come through here rather than dispatch a raw `ctx.parallel('session/flush', …)` — one owner and one spelling.

## 描述 1235

the session whose buffered events must reach durable storage.

## 描述 1236

Look up a live session.

## 描述 1237

the session id to look up.

## 描述 1238

All live sessions, in creation order.

## 描述 1239

Create an independent live session from an exact prefix of a live source. `boundary` is an inclusive source event seq; omitted means the source's current last event. An open tail receives synthetic tool results and step/turn closers with the forked cause. Closed steps and turns remain unchanged, including any failed tool calls already missing results. `inheritedEventCount` counts only copied source events, excluding these closers.

## 描述 1240

Live source session object or id.

## 描述 1241

Inclusive source event seq to fork through; omitted means the source's current last event, and omitted on an empty source forks an empty child.

## 描述 1242

Optional child session id; omitted delegates to `SessionStore`'s id policy.

## 描述 1243

Host service backing `ctx.remote.skills` without activating a cold Agent.

## 描述 1244

List the user-invocable skills visible to one Session composition.

## 描述 1245

Session identity whose cwd and preset select the catalog view.

## 描述 1246

caller lifetime carried by the Remote transport; admitted catalog reads retain their existing completion semantics.

## 描述 1247

Shared owner reading records; no reading operation changes model history.

## 描述 1248

Update one Session; read positions advance only through Client-observed completions.

## 描述 1249

Session identity.

## 描述 1250

Explicit reminder change or automatic read-position acknowledgement.

## 描述 1251

Follow accessible reading records; every connection starts with a complete baseline.

## 描述 1252

Loadable form of the backend contract: one implementation per context — the cordis `Service` registration under the `telemetry` key throws on a duplicate, cordis' standard behavior. A backend composes a SessionTelemetryCoordinator in its constructor to install the capture side.

## 描述 1253

Deployment-selected sharing mode, independent of SDK delivery.

## 描述 1254

See SessionTelemetrySink.emit — that declaration is the contract's one home.

## 描述 1255

the logical record to report; owned by the backend after the call.

## 描述 1256

See SessionTelemetrySink.flush.

## 描述 1257

See SessionTelemetrySink.shutdown.

## 描述 1258

Log-backed title fold plus asynchronous fallback generation.

## 描述 1259

Read the latest folded title from one live or replayed session.

## 描述 1260

session whose log is the title source of truth.

## 描述 1261

Accept an explicit user title. Appends a `session/title` event with the `user` source, which pins the title: in-flight automatic generation is superseded and later user messages schedule none (an explicit SessionTitleService.refresh remains the deliberate unpin).

## 描述 1262

exact live session to rename.

## 描述 1263

raw user input; normalized before acceptance.

## 描述 1264

Explicitly retry the registered provider, or materialize the built-in fallback when no provider is registered.

## 描述 1265

exact live session to refresh.

## 描述 1266

optional caller cancellation.

## 描述 1267

Register the sole optional title provider. Disposal aborts its pending and active work; a replacement may register once disposal has started, and the closing provider's late results never commit.

## 描述 1268

provider identity, cadence, and generation function.

## 描述 1269

Project Config schemas into forms and own optional instance-level UI policy.

## 描述 1270

Register the calling plugin instance's page policy without changing its Config.

## 描述 1271

Automatic-page policy for this instance; `auto` defaults to true.

## 描述 1272

Plugin instance the policy belongs to; defaults to the calling fiber.

## 描述 1273

Locate the profile patch for native editing.

## 描述 1274

Read active plugin schemas and their live values.

## 描述 1275

Redaction required for remote callers.

## 描述 1276

Merge editable fields into an entry's config.

## 描述 1277

Profile entry id.

## 描述 1278

Fields to merge.

## 描述 1279

Revision returned by describe.

## 描述 1280

Reset all live fields, then set the supplied fields; ordinary config is preserved.

## 描述 1281

Complete form values.

## 描述 1282

Apply field edits without restating redacted secrets; unsetting an array index removes its element.

## 描述 1283

Ordered form edits.

## 描述 1284

Host service backing the generated `ctx.remote.settings` namespace. Every remote read uses `redactSecrets: true`, so a `role('secret')` field cannot ride a response. Writes expose the settings service's merge, replacement, and path-addressed operations, and classify every provider refusal as `settings/conflict` or `settings/rejected` with the service's message.

## 描述 1285

Describe every registered namespace for a configuration page: redacted layered values plus the serialized schema the page renders its form from.

## 描述 1286

Merge a patch into one namespace's stored user section.

## 描述 1287

namespace key to write.

## 描述 1288

fields to merge into the user section.

## 描述 1289

revision the caller read; `undefined` writes unconditionally.

## 描述 1290

Replace one namespace's stored user section wholesale.

## 描述 1291

complete replacement user section.

## 描述 1292

Apply path-addressed edits to one namespace's user section, resolved against the section as stored rather than against whatever the caller last read, then answer with that namespace's new redacted view.

## 描述 1293

the edits to apply, in order.

## 描述 1294

Materialize the provider-owned settings document and open it in a native text editor.

## 描述 1295

caller lifetime; abort terminates preparation or the native command.

## 描述 1296

Abstract bash execution service. Subclass, implement the abstract methods, and load the subclass as a plugin — it registers as `ctx.shell` (one implementation per context; loading a second throws, which is cordis' standard duplicate-service behavior).

execute resolves with the process handle after preparation. "Foreground" is a property of what the caller awaits, not of the spawn — a caller that awaits ShellExecution.result ran the command in the foreground; one that keeps the handle ran it in the background. A caller that waits only for a while runs the command under `onExpiry: 'none'` and bounds its own wait; the handle stays valid after the caller stops waiting.

Implementations must honor these semantics:

- ShellExecution.result rejects only for infrastructure failures. Nonzero exits, timeout kills, and abort kills resolve with a descriptive result: first-cause `timedOut`/`aborted`, the spec's `timeoutMs` echoed.
- The handle is published after preparation. `done` settles at process close and never rejects; spawn failures settle as `killed` with the error on the read path, while `result()` carries the same failure as its rejection.
- `onExpiry: 'none'` arms no deadline; `'kill'` kills at expiry. Expiry during preparation returns a settled timed-out handle without output.
- ShellProcess.readOutput is incremental: consecutive reads never repeat output. Lossy reads report truncation and available spill files.
- A still-running process is stopped and awaited when its owning composition tears down. With the subprocess seam that boundary is `ctx.subprocess` disposal, so a process survives an executor-only reload.

## 描述 1297

Apply implementation-owned defaults and caps to a request before execution.

## 描述 1298

the caller's request; omitted fields get this implementation's defaults, capped fields are clamped.

## 描述 1299

Prepare and spawn the command under its resolved deadline.

## 描述 1300

a resolved spec from {@link resolve}, never a raw request.

## 描述 1301

Registry (`ctx.shellEnv`) for trusted, per-execution `DSH_*` variables. The namespace is rebuilt for every model shell call: ambient `DSH_*` values are discarded by the executor, then the registry's current snapshot is injected. Built-in shell facts remain owned by the registry itself while plugins can register additional, enumerable facts with effect-scoped disposal.

## 描述 1302

Register one environment contributor. Names and keys are unique; built-in keys are reserved. Registration is disposed with the calling plugin fiber.

## 描述 1303

declared key ownership and per-execution resolver.

## 描述 1304

Build the trusted `DSH_*` snapshot for one shell tool execution.

## 描述 1305

the current tool execution.

## 描述 1306

Enumerate plugin-contributed variables without executing their resolvers.

## 描述 1307

Layered registry of skill providers, the host+per-scope shape the tools registry established. A registration files into the layer of its calling context's scope (scopeOf): host rows and repository plugins land in the global layer, while a plugin mounted by an agent preset's standing composition lands in that preset's layer. A read merges the global layer with the viewing scope's chain — the nearest layer's entry wins a duplicate name outright, and the rank order decides duplicates only within one layer. It exposes sorted invocation-neutral summaries and loads full skill bodies on demand.

## 描述 1308

Register a borrowed same-process provider synchronously during plugin apply, into the calling context's layer: a scoped context (an agent preset's standing mount) registers for that scope alone, an unscoped context registers globally. Duplicate names within one layer and reserved names throw; remote initialization belongs in `list()`. Fiber disposal unregisters the provider and invalidates catalog caches.

## 描述 1309

synchronous factory receiving this registration's lifecycle and invalidation control.

## 描述 1310

Register a borrowed readonly runtime skill into the calling context's layer. Project entries outrank runtime entries, which outrank user entries, within one layer. Same-name runtime entries in one layer are first-wins; a duplicate logs a warning and receives a no-op disposer so it cannot remove the winner.

## 描述 1311

the skill definition input; omitted invocation and provider fields receive defaults.

## 描述 1312

List invocation-neutral skill summaries for a workspace. Consumers apply model or user invocation policy at their operational boundary. Lookup options and provider candidates are readonly same-process values borrowed throughout discovery.

## 描述 1313

view options; `scope` selects the viewing agent's layers, `cwd` selects project roots, and `signal` cancels discovery.

## 描述 1314

Observe the current invocation-neutral catalog and whether discovery completed within a stable revision. Incomplete observations are never cached, allowing consumers to retain last-good state and retry on their next request boundary.

## 描述 1315

Load and validate the winning candidate, passing its opaque discovery locator back to the provider. Cancellation is rechecked after selection, including cache hits, and raced against loading so an uncooperative provider cannot hang the caller.

## 描述 1316

kebab-case skill name.

## 描述 1317

view options; `scope` selects the viewing agent's layers, `cwd` selects workspace-sensitive skills, and `signal` cancels work.

## 描述 1318

Speech calls never activate or submit to an Agent.

## 描述 1319

Read provider choices without preparing a recognizer.

## 描述 1320

Follow provider readiness independently of Session and preparation lifetimes.

## 描述 1321

Client observation lifetime.

## 描述 1322

Persist the user's recognition preferences.

## 描述 1323

changed preference fields.

## 描述 1324

Start or join one Host-owned preparation task.

## 描述 1325

selected recognizer.

## 描述 1326

task-local source selection validated by the provider.

## 描述 1327

Explicitly cancel resource preparation.

## 描述 1328

Validate and transcribe one recording through the explicit provider selection.

## 描述 1329

canonical WAV encoded as base64, provider id and language hint.

## 描述 1330

Client cancellation or Remote contribution disposal.

## 描述 1331

Registry shared by all transcription consumers in one Host composition.

## 描述 1332

Register one recognizer; duplicate ids fail without replacing the original.

## 描述 1333

recognizer owned by the contributing fiber.

## 描述 1334

Read the current recognizer roster.

## 描述 1335

Observe complete readiness snapshots; a slow reader coalesces intermediate progress.

## 描述 1336

observer lifetime, independent of any preparation task.

## 描述 1337

Read provider readiness and current user preferences together.

## 描述 1338

Persist changed selection fields into this plugin's profile entry; the resulting language must be accepted by the selected provider.

## 描述 1339

explicit provider or language changes.

## 描述 1340

Start or join provider-owned preparation.

## 描述 1341

exact registered provider identity.

## 描述 1342

Explicitly cancel provider preparation without tying it to a browser connection.

## 描述 1343

Apply composition defaults and capture the selected provider. Missing providers and unsupported languages fail explicitly.

## 描述 1344

complete recording and optional selection.

## 描述 1345

Execute exactly the resolved provider; no fallback sends audio elsewhere.

## 描述 1346

resolved input; a withdrawn or replaced registration is rejected.

## 描述 1347

Abstract spill storage service. Subclass, implement saveText, and load the subclass as a plugin — it registers as `ctx.spillStore` (one implementation per context; loading a second throws, cordis' standard duplicate-service behavior).

Semantics every implementation must honor:

- saveText persists the FULL `content` verbatim and returns an opaque locator, exact byte length, and model-facing retrieval guidance.
- Storage is scoped by the request's SaveTextSpill.owner session; the backend chooses a private (not world-readable) location and a collision-free name derived from — never equal to — the caller's `suggestedName`.
- `saveText` REJECTS on a real storage failure (permissions, ENOSPC, backend unavailable); the caller decides how to degrade (the spill policy treats a rejection as best-effort and keeps the inline result).

## 描述 1348

Persist `input.content` to a session-scoped spill artifact.

## 描述 1349

the owner, caller-supplied source fields, suggested name, and full text to save.

## 描述 1350

One non-reconnecting SSH session; loss invalidates all active operations.

## 描述 1351

Verified remote helper coordinates; callers must await this before launch.

## 描述 1352

Send a helper operation; cancellation never replays an ambiguous mutation.

## 描述 1353

the private helper operation.

## 描述 1354

JSON request fields validated by the helper.

## 描述 1355

response validation before returning provider-visible data.

## 描述 1356

cancellation, which does not undo completed remote effects.

## 描述 1357

allow a process observation to outlast the administrative deadline.

## 描述 1358

Forward one authenticated stream through an independent SSH channel.

## 描述 1359

private coordinates issued by this connection's helper.

## 描述 1360

cancellation of allocation and the resulting socket.

## 描述 1361

Tear down the helper's remote managed ranges before releasing the SSH master when reachable.

## 描述 1362

The storage hub service. Backends register under `backend`; data forms mount under their `StorageForms` key and are reached as `ctx.storage.<form>`.

## 描述 1363

Named backend table; multiple backends stay mounted side by side.

## 描述 1364

Mount a data-form facility on the hub. Mounting is an effect: the returned disposer unmounts the form.

## 描述 1365

Form key declared in {@link StorageForms}.

## 描述 1366

The facility instance to expose.

## 描述 1367

Resolve a mounted data form.

## 描述 1368

The mounted domain facility. Opens declared domains over routed backends; one facility instance owns the open-domain table and enforces single-open per domain name.

## 描述 1369

Open one declared domain. Steps, each failing the whole call: reject a name that is already open (`already-open`); resolve the backend route (`backend-not-found` passes through from the hub); require its `kv` facet (`facet-unsupported`); open the unit projected from the spec (backend `version-mismatch`/`malformed-medium` pass through); load and validate every stored record against the spec's zod schemas (`invalid-record` with the offending table and key — unless the spec declares `invalidRecords: 'backup-and-skip'` and the unit can move documents aside, in which case the failing record is backed up, logged, and skipped); construct the domain.

Lifecycle: the CALLER owns the returned handle and closes it via `Domain.close()` (typically as its own `ctx.effect` disposer) — the facility does not tie the domain to any consumer fiber. Domains still open when the facility unmounts are closed by the plugin disposer.

## 描述 1370

The domain declaration, typically from `defineDomain`.

## 描述 1371

Look up an open domain by name, untyped. Diagnostic surface; typed consumers hold the handle returned by open.

## 描述 1372

Domain name.

## 描述 1373

Close every domain still open on this facility. The unmount path for consumers that never called `Domain.close()` themselves; closing is idempotent, so double-closing an already-closed domain is harmless.

## 描述 1374

Host settings owner whose current value authorizes explicit child routes in every Session.

## 描述 1375

Read the routes the setting currently authorizes. Each call samples the live setting, so an edit applies to the next delegation in every Session.

## 描述 1376

Named provider registry with managed activations, durable discovery, and local child messaging.

## 描述 1377

Resolve a delegation tool's depth policy against the current user setting.

## 描述 1378

Explicit tool limit, or provider-managed for external delegation.

## 描述 1379

Start a local child under its reserved identity.

## 描述 1380

local task, reserved child id, and result recipient.

## 描述 1381

Start a local or external child.

## 描述 1382

task, backend, and result recipient.

## 描述 1383

Resolve the root shared by an Agent and its other agents in its subagent tree.

## 描述 1384

exact live Agent whose subagent ancestry selects the tree.

## 描述 1385

Observe the shared concurrency capacity of the caller's subagent tree.

## 描述 1386

exact live root or resident tree member.

## 描述 1387

Report the model-facing names of a live tree member and its direct creator. The root is `lead`; a descendant is the slash-separated path of names from the root, or its Session id when it or a creator below the root has no name.

## 描述 1388

Resolve a model-supplied agent reference within the caller's tree. `lead` selects the root and a slash-separated path is looked up through the catalogs along it. Any other text that is not a name in the tree is returned as a Session id, because a single token can be one; a slash-separated address never is, so an unmatched path fails instead of reaching a member lookup as an unknown id. Resolution grants no authority: messaging, interruption, and assignment authorize the result.

## 描述 1389

exact live Agent whose tree root anchors the lookup.

## 描述 1390

`lead`, a full name from the root, or a Session id.

## 描述 1391

cancellation forwarded to each catalog read.

## 描述 1392

Join progressing subagent tree work for its root. Idle members with parked input stay resident without delaying host completion. Ordinary members return false.

## 描述 1393

exact live subagent tree root whose member work is awaited.

## 描述 1394

Steer one model-authored message to another member of the same subagent tree. A running target receives it at its next step; an idle target starts a turn. A cold target resumes under its runtime subagent tree root without restoring its creation ancestors. Sender identity is rechecked before inbox acceptance; cancellation stops only pre-acceptance work and never retracts an accepted message.

## 描述 1395

exact live root or resident continuable Agent originating the message.

## 描述 1396

another root or continuable member's durable Session id.

## 描述 1397

model-authored content to deliver.

## 描述 1398

caller cancellation before inbox acceptance.

## 描述 1399

Interrupt one live child's current execution under a trusted user operation or an exact live ancestor Agent. Fire-and-return: the cancel signal is issued before this returns, but the target may keep running until it observes the signal. Unclaimed pending inbox work, the Activation, and published descendants are preserved; claimed work is not requeued. Once the interrupted Agent is idle, a waking send resumes the parked FIFO queue. External backends stop their single execution. An absent target is an accepted no-op, as is a manager-less composition, which cannot own a live Activation.

## 描述 1400

the durable child session id to interrupt.

## 描述 1401

a trusted user operation or exact live ancestor Agent.

## 描述 1402

Close admission and stop all instances in the selected subagent trees, then await pending startup and cleanup. Ordinary members are ignored. The cutoff lasts until each exact root leaves the registry; unrelated subagent trees remain live.

## 描述 1403

exact live subagent tree roots entering teardown.

## 描述 1404

Recursively list reachable parent catalogs in stable pre-order, preserving each catalog's event order. Each row carries its catalog parent and depth; external children are leaves; one-shot and unknown-mode children remain traversal nodes. Unknown modes produce unsupported diagnostics. Unreadable child catalogs produce corrupt or unavailable diagnostics and stop only that branch. Root read failures, missing services or projections, and cancellation reject the whole listing. Each catalog is observed once and released before the next read. No Agent is loaded or resumed; Sessions absent from reachable catalogs are omitted.

## 描述 1405

session whose catalog starts descendant discovery.

## 描述 1406

cancellation forwarded to and checked around each catalog read.

## 描述 1407

Deliver one browser-authored message to a continuable child through its live subagent tree root, retaining the caller-minted request identity and validated browser zone on the accepted message. Success identifies the message the child's inbox accepted; later execution is independent of this call. Queue delivery targets a later turn; steer delivery targets the nearest step and retains the Agent loop's best-effort fallback semantics. Image parts are admitted and persisted through the attachment store before delivery, and the child's model must accept image input. Cold resume at capacity rejects with `subagent/delivery-unavailable`. Access is checked on the target Session before attachment admission or restoration.

## 描述 1408

target id, delivery, minted identity, content, and optional browser zone.

## 描述 1409

carrier cancellation, owning the call until inbox acceptance.

## 描述 1410

Remote face of interrupt, authorized on the target Session by the Gateway. No catalog, history, persistence, or parent Agent lookup runs. Absent, idle, and already-completed targets are accepted no-ops there.

## 描述 1411

durable child session id to interrupt.

## 描述 1412

Register a provider under its name. Registration is effect-scoped and HMR safe; removing a provider blocks new starts but does not revoke runs that were already returned to their holders. Providers without either execution method are rejected with UNSUPPORTED_CAPABILITY before registration.

## 描述 1413

the trusted provider implementation.

## 描述 1414

Look up a provider by name.

## 描述 1415

the provider name.

## 描述 1416

Abstract subprocess service. Subclass, implement spawn, and load the subclass as a plugin — it registers as `ctx.subprocess` (one implementation per context; loading a second throws, which is cordis' standard duplicate-service behavior).

Implementations must honor these semantics:

- Executable paths belong to one execution world shared with the mounted filesystem provider.
- spawn returns a live handle synchronously. Target identity remains provider-private; `done` resolves with the spawned command's exit facts and may reject for spawn or provider failures.
- Collect-mode readers are offset-based and non-consuming, so independent readers never consume one another's output; lossy reads report truncation and the spill file holding the complete stream when one exists. Piped streams are handed to the caller raw and never buffered here.
- SubprocessHandle.terminate (and the spec's abort signal) starts the provider's documented procedure against its managed range. SubprocessHandle.waitForExit observes that same range so a consumer-owned teardown ladder can hold each tier on real quiescence; each provider documents its signalling and observability limits.
- Disposal of the service terminates all still-running managed processes and awaits their exit.
- spawnTerminal owns terminal allocation, text transport, foreground groups, signalling, and whole-session quiescence behind one awaited termination method; readiness and persistent-shell policy stay in the PTY consumer. Its output stream ends after queued terminal output when the top-level process exits.

## 描述 1417

Resolve one configured executable in this provider's execution world. Absolute paths are verified; bare names use the provider's scrubbed PATH plus explicit environment overrides. Relative paths containing separators are rejected: the resolution base is undefined, so providers fail loud instead of guessing.

## 描述 1418

absolute executable path or bare PATH name.

## 描述 1419

explicit environment entries used for lookup.

## 描述 1420

aborts remote or local lookup.

## 描述 1421

Inspect shell-selection facts in the provider's execution environment.

## 描述 1422

cancellation of remote environment inspection.

## 描述 1423

Start one managed child process from a fully-specified spec; this seam applies no defaults.

## 描述 1424

argv, directory, stdio dispositions, grace, cancellation, and environment.

## 描述 1425

Allocate a real terminal and start one owned process session. This is the only non-pipe process primitive: implementations own terminal byte I/O, foreground groups, signals, and whole-session quiescence.

## 描述 1426

fully specified argv, cwd, environment, dimensions, grace, and allocation cancellation.

## 描述 1427

Registry service for the prompt inputs assembled before each model step.

## 描述 1428

Register a section; the nearest scope wins, then the latest registration within that scope. Disposal reveals the next live definition. Retirement is admitted only after no registration remains in the visible scope chain.

## 描述 1429

definition, canonical order and optional transition notices.

## 描述 1430

Resolve the centrally owned placement of a repository prompt section.

## 描述 1431

stable section placement name.

## 描述 1432

Resolve the centrally owned placement of a repository runtime context.

## 描述 1433

stable context placement name.

## 描述 1434

Register ordered dynamic context in the calling context's scope. Scoped entries shadow global entries with the same name.

## 描述 1435

the context contribution to register.

## 描述 1436

Suppress optional dynamic runtime-context contributions in the calling context's scope without changing the services that own or enforce those facts. Multiple suppressors remain independently disposable.

## 描述 1437

Register a tool-schema provider in the calling context's scope. Global and matching scoped providers both contribute; returning the reserved TOOL_ORDER_REST name makes assembly fail.

## 描述 1438

evaluated for each assembly with its context.

## 描述 1439

Register a prompt variable in the calling context's scope. Scoped values shadow globals; invalid or duplicate names throw. A provider may return `undefined`, but rendering a section that references that value then fails.

## 描述 1440

the `[a-z][a-z0-9_]*` reference name.

## 描述 1441

evaluated for each assembly.

## 描述 1442

Refresh accepted registered runtime facts for request admission. Contexts added only by the assembly waterfall retain their accepted values. Current suppression removes optional contexts, and missing required registrations are restored in registry order. Sections, tools, and interpolation variables retain the accepted assembly; their providers and waterfall do not rerun.

## 描述 1443

accepted assembly for this scope and step.

## 描述 1444

the same scope and current plugin-defined assembly fields.

## 描述 1445

Assemble global and scoped providers, detach tool parameters, apply canonical ordering, then run the presentation waterfall. Scoped variables shadow globals; section IDs have one effective owner. The waterfall's text is authoritative except that an effective complete section is restored afterwards as the sole prompt section; tool declarations stay provider-owned. Section text and lifecycle are fixed here; `systemUpdates()` compares them with committed state later.

## 描述 1446

the optional scope, step tool set, and plugin-defined assembly fields.

## 描述 1447

Typed Remote control of transient Session-owned terminal processes.

## 描述 1448

Read the Session's current directory and terminal limits without filesystem validation or shell lookup.

## 描述 1449

Session owner supplied by the Gateway.

## 描述 1450

Discover installed shells in the Session's execution environment.

## 描述 1451

List retained terminals without resolving or activating an Agent.

## 描述 1452

displayed Session identity, including offline history.

## 描述 1453

Allocate a user shell once for a caller-generated identity, without Agent sandbox or approval restrictions.

## 描述 1454

initial dimensions and idempotency identity.

## 描述 1455

allocation cancellation; committed terminals survive disconnection.

## 描述 1456

Open a terminal for the Session's Agent under a caller-resolved sandbox policy; it appears in every window that watches the Session and passes to the person on the person's first typed input.

## 描述 1457

Session owner whose Agent requests the terminal.

## 描述 1458

title, directory, dimensions, sandbox policy and shell preference.

## 描述 1459

allocation cancellation; a committed terminal outlives it.

## 描述 1460

Render a page of any terminal in the Agent's Session, including terminals the person opened.

## 描述 1461

Session owner.

## 描述 1462

terminal identity.

## 描述 1463

page position and byte bound.

## 描述 1464

Observe whether a Session terminal's shell is running a command.

## 描述 1465

Stream the Session's retained terminals as whole sets, without resolving or activating an Agent.

## 描述 1466

watched Session identity.

## 描述 1467

stream cancellation.

## 描述 1468

Retain an existing terminal for a window without activating its Agent or taking input control.

## 描述 1469

owning Session identity, including an inactive saved layout.

## 描述 1470

retained Host terminal identity.

## 描述 1471

physical Remote stream cancellation.

## 描述 1472

Attach terminal input and output to one physical Remote stream.

## 描述 1473

attachment cancellation; the process remains alive and input is never replayed.

## 描述 1474

Rename a terminal without changing its shell.

## 描述 1475

nonempty display title, at most 120 characters.

## 描述 1476

Close an identity to future creation and kill its process range; repeated closes succeed.

## 描述 1477

In-process registry for replaceable PTY backends and exact-Agent sessions.

## 描述 1478

Register one backend type for this effect scope.

## 描述 1479

provider with a non-empty unique type.

## 描述 1480

List registered backend types in registration order.

## 描述 1481

Create and publish one owner-scoped session after backend setup succeeds.

## 描述 1482

exact registered Agent that owns access and cleanup.

## 描述 1483

backend type plus optional owner-local name and cwd.

## 描述 1484

cancellation of unpublished setup.

## 描述 1485

Test whether an exact owner has a published session or unpublished spawn.

## 描述 1486

exact live owner to inspect.

## 描述 1487

Start one exclusive interactive send.

## 描述 1488

exact session owner.

## 描述 1489

target PTY identity.

## 描述 1490

explicit text, submit behavior, and cancellation.

## 描述 1491

Read one bounded scrollback page from an owned session.

## 描述 1492

optional newest-relative offset and line count.

## 描述 1493

Deliver an allowed signal through an owned backend session.

## 描述 1494

allowed POSIX signal name.

## 描述 1495

Close one owned session and remove it only after quiescent backend cleanup.

## 描述 1496

diagnostic cleanup reason.

## 描述 1497

List fresh snapshots for exactly one owner.

## 描述 1498

exact owner whose sessions are visible.

## 描述 1499

Disposable timer helpers mixed into Cordis contexts.

## 描述 1500

Run a callback once and return its disposer.

## 描述 1501

Resolve after a delay; disposal rejects the pending promise.

## 描述 1502

Run a callback repeatedly and return its disposer.

## 描述 1503

Return an async iterator of timer ticks.

## 描述 1504

Return a throttled function whose timer is disposed with the current fiber.

## 描述 1505

Return a debounced function whose timer is disposed with the current fiber.

## 描述 1506

Replay owner for one service-wide estimator and isolated per-session folds.

## 描述 1507

Read the latest logged provider prompt size and route capacity.

## 描述 1508

Session whose committed usage and request capacity are read.

## 描述 1509

Measure current request pressure and surface through the durable tail.

The effective envelope's routed provider/model selects the request-image pricing every node is priced under: a route whose adapter declares image pricing charges each retained image its visual tokens plus its model-visible text, while other routes keep the fixed heuristic. Provider usage is reused only when the latest successful call's canonical request envelope matches `requestHeader` and its total is no lower than that call's full route-priced anchor; otherwise the complete envelope and surface are repriced. The anchor includes all surface nodes immediately before the assistant message, including inputs admitted after step/start.

`requestHeader` replaces the latest logged envelope for pressure and node pricing; the node set always describes the current session surface. Every call clones those positional nodes, so measurement is O(surface).

## 描述 1510

session to replay through its current durable tail.

## 描述 1511

optional effective request envelope replacing the latest logged header.

## 描述 1512

Heuristically price one model-visible message (instance face of the pure `estimateMessage` export from `estimate.ts`).

## 描述 1513

message to price without mutation.

## 描述 1514

Deterministic head/middle/tail pruning for current tool-result surface nodes.

## 描述 1515

Resolved and immutable character budgets.

## 描述 1516

Measure text content in Unicode code points; non-text blocks cost zero.

## 描述 1517

tool-result content to measure.

## 描述 1518

Replace an over-budget text middle while retaining rich-block order. Text slicing is by Unicode code point, not UTF-16 code unit, so a retained boundary cannot split a surrogate pair. Grapheme clusters may still split.

## 描述 1519

original tool-result content.

## 描述 1520

Prune every over-budget tool result from one stable current-surface snapshot. Each replacement preserves the complete event data except for `content`, cites the shadowed node so replay can recover the replacement input, and is immediately preceded by a `compaction/prune` shadow-price event pricing the shadowed node through the injected token meter, so pure consumers can subtract it without per-node state.

## 描述 1521

session whose current surface is rewritten.

## 描述 1522

Concrete tool registry and scoped executor dispatcher.

## 描述 1523

Register globally or in the calling agent scope. Scoped tools shadow globals; duplicates within one layer and the reserved `run_code` name fail.

## 描述 1524

tool schema, execution, and optional finalization/presentation callbacks.

## 描述 1525

optional step-time activation condition.

## 描述 1526

Restrict global tools for the calling agent scope. Empty filters, unknown names, scope-local names, and reserved transport names fail. Restrictions intersect; scoped registrations remain visible.

## 描述 1527

global-tool mask: `allow` (keep only) and/or `deny` (remove).

## 描述 1528

Look up a tool as one scope sees it (scoped shadows global; a restricted-away global reads as absent). Presenters pass the calling agent so the rendered card matches the definition that actually executed.

## 描述 1529

the tool name as registered.

## 描述 1530

the viewing scope (the agent); omitted = the global view.

## 描述 1531

step admission; omit only to inspect registered definitions.

## 描述 1532

Resolve the definition a call may execute. With a step's admitted set, the set decides; without one, conditional registrations are unavailable.

## 描述 1533

the calling agent; omitted = the global view.

## 描述 1534

step admission, or omitted for a call outside a model step.

## 描述 1535

Resolve conditions once for this step without changing shared registrations. Cancellation or a rejected condition publishes no partial selection. Removed registrations cannot be restored by a late condition result.

## 描述 1536

preparing agent, captured model selection, and cancellation.

## 描述 1537

Read the visible capability definitions for descriptions and program bindings.

## 描述 1538

viewing Agent or preset; omitted selects the global view.

## 描述 1539

Project visible definitions onto the allowlisted model-facing schema fields, excluding execution and presentation callbacks.

## 描述 1540

step admission, or omitted for registered-definition inspection.

## 描述 1541

Provide the executor for the calling scope; an unscoped contribution is the deployment default. Rendering any executor-owned section requires the viewing scope's selection to remain available. Disposal retires its sections; a replacement's same-name sections supersede those notices.

## 描述 1542

initialized provider owned by the contributing plugin.

## 描述 1543

Delegate a raw call batch to its Agent's provider or the deployment default. Select at dispatch; accepted batches settle through that provider even if it unloads.

## 描述 1544

original calls, optional owning Agent, and optional logging step.

## 描述 1545

Register a monotonic denial in the calling scope.

## 描述 1546

evaluated after extensible pre-execute policy by the shared pipeline.

## 描述 1547

Check global and inherited guards after pre-execute policy and approval resolve.

## 描述 1548

invocation whose guards are checked before dispatch.

## 描述 1549

One Host service with explicit routing, cancellation and quiescent unload.

## 描述 1550

Inspect eligible native routes without inference; saved results remain readable for unavailable routes.

## 描述 1551

optional caller cancellation, combined with service disposal.

## 描述 1552

Resolve provider and source-language defaults without sending text.

## 描述 1553

consumer text, destination and optional routing choices.

## 描述 1554

Translate one resolved specification; the selected provider receives its text.

## 描述 1555

complete routing and language choices from `resolve()`.

## 描述 1556

Registry of generated schemas, package reflection, invocations, and Remote dependency providers.

## 描述 1557

Register one generated contribution atomically for the calling fiber. Duplicate package-face identities, schemas, invocation ids, or endpoints reject the whole batch.

## 描述 1558

generated schemas, reflection, and Host invocations.

## 描述 1559

Look up one schema by `<package>#<name>`.

## 描述 1560

global schema key.

## 描述 1561

Resolve one required schema.

## 描述 1562

Enumerate live schemas in registration order.

## 描述 1563

optional package and face restriction.

## 描述 1564

Look up generated reflection for one package face.

## 描述 1565

exact npm package name.

## 描述 1566

face to query; defaults to the host runtime.

## 描述 1567

Enumerate generated package reflection in registration order.

## 描述 1568

Project a live Zod schema to JSON Schema without caching the result.

## 描述 1569

Zod projection parameters.

## 描述 1570

Resolve strict generated definitions or conservative SRC markers against current Cordis Services and Typert providers.

## 描述 1571

Carrier adapter shared by the WebSocket mux and local Host transports.

## 描述 1572

Check for an active owner Client event stream, the only kind that can answer forwarded waterfalls.

## 描述 1573

Inspect unsettled forwarded events without changing their lifetime.

## 描述 1574

Register the sole application-selected forwarded-event source.

## 描述 1575

stream factory installed by the Remote assembly.

## 描述 1576

stable Host facts included in each Client generation's opening frame.

## 描述 1577

Invoke one live Remote method through strict generated reflection or SRC markers.

## 描述 1578

decoded endpoint and exact named wire arguments.

## 描述 1579

Open one live stream Remote method without assuming a physical carrier.

## 描述 1580

decoded endpoint, named wire arguments, and the Client uplink when the carrier has one.

## 描述 1581

Holds what CLI app plugins register: for each plugin, the entry skill and the download of the upstream files it indexes.

## 描述 1582

Register the calling plugin's entry skill and start downloading the upstream files unless they are in place. The download starts at load so that a session without a client also gets the skill; a failure is logged as a warning and waits for `retry()`. In a profile, the files go to that profile's own directory for the plugin, and the registration deletes the other pins there once, the first time its own pin is in place. The registration belongs to the calling plugin: unloading that plugin aborts the download and removes the entry skill.

## 描述 1583

the plugin's provider name, entry, pinned files, and optional skills directory.

## 描述 1584

`ctx.userQuestions`: validation plus the scoped answerer waterfall.

## 描述 1585

Answer a continued question. The reply is steered into the agent as a user message whose source names the call; that message is also the record that closes the question in the projection.

The only call this method can answer is one the projection lists as `continued` on this Session, and it steers a user message into the running turn, so it speaks for the person the Session runs for. A LiveShare reader reaches it through the Session read role, which is safe only while an approval question cannot become `continued`: the projection tracks only calls made under the timed `ask_user_question` schema, and a call becomes `continued` only by returning the pending result a timed wait produces (or, for PTC, a pending dispatch) or by resume repair recording `TOOL_OUTCOME_UNKNOWN` for a call the process never finished. Plan review (`plan-review`) and the CUA approvals (`approval`) reach `ctx.userQuestions.ask` without a `wait` and without a `timeout`, so their result is a settled answer, an abort, or a failure, never a pending result, and they stay out of the projection. A future approval surface must keep asking without `wait`/`timeout`, or it must gain its own owner-only gate; giving it a timed form makes an approval answerable by a share viewer.

## 描述 1586

Live root agent for the owning Session.

## 描述 1587

Continued question identity.

## 描述 1588

Complete structured answer batch, one item per question of the call.

## 描述 1589

Let one answer UI hold a live timed wait. Closing the stream releases its claim.

## 描述 1590

Live root agent owning the question.

## 描述 1591

Foreground tool call to attach to.

## 描述 1592

Remote stream cancellation, including Client disconnect.

## 描述 1593

Foreground wait whose first settlement the Client decides: the Client rejects with `ASK_TIMED_OUT` when its countdown ends, and this method maps that code to the pending result.

## 描述 1594

Questions, live owner agent, and abort signal.

## 描述 1595

Tool call identity the Client card is keyed by.

## 描述 1596

Positive foreground wait in milliseconds.

## 描述 1597

Ask the scoped answerer waterfall and wait for the user's answer.

When a caller supplies an agent, human interaction is valid only for the exact live instance of an ordinary Session. Explicit subagent origin rejects delegated callers; historical ordinary forks may retain parent metadata and still ask normally.

## 描述 1598

Questions, owner agent, and abort signal.

## 描述 1599

The web access service. Registered as `ctx.web` (one instance per context) and exposed to Clients as the `web` Remote namespace (`listProviders`).

Selection semantics (resolved at execution time, never order-dependent):

- A configured id that is registered and `available()` → that provider.
- A configured id not registered → `WEB_PROVIDER_CONFIGURED_MISSING`.
- A configured id registered but unavailable → `WEB_PROVIDER_CONFIGURED_UNAVAILABLE`.
- No search id configured, and the provider assigned to the route of the model request the search serves is usable → that provider: `deepseek-official` (Messages search) on the `deepseek-official` and `deepseek-account` routes, `deepseek-search-api` on every other route and outside a model request.
- No id configured, exactly one registered usable provider → that provider.
- No id configured, multiple usable providers → `WEB_PROVIDER_AMBIGUOUS`.
- No id configured, no usable provider → `WEB_PROVIDER_UNAVAILABLE`.

## 描述 1600

Register a search provider. `listProviders()` lists it until the registration is disposed, which happens with the calling fiber or through the returned disposer; registration and disposal each emit `web/providers-changed`. Throws WebError `WEB_DUPLICATE_PROVIDER` if its id is already registered for search.

## 描述 1601

the provider; its `id` is the registry key.

## 描述 1602

Register a fetch provider, with the listing, disposal, and event behavior of WebRuntime.registerSearchProvider. Throws WebError `WEB_DUPLICATE_PROVIDER` if its id is already registered for fetch.

## 描述 1603

List every registered search and fetch provider for provider pickers. Availability does not filter the lists.

## 描述 1604

Run one search through the selected provider. Resolves the provider at call time with the selection rules above; throws WebError when the capability cannot run. The seam enforces `request.maxResults` on the result: if the provider over-returns, `sources[]` is truncated and `truncated` set.

## 描述 1605

the query, the optional result limit, and the route of the model request the search serves.

## 描述 1606

optional cancellation signal forwarded to the provider.

## 描述 1607

Whether the provider `search()` would select can authenticate a search made for a model request on the `llmProvider` chat route. Asks only that provider's `ready()`; one without `ready()` counts as ready. Makes no network calls. A selection failure answers true, because `search()` reports that failure as a structured `WebError`.

## 描述 1608

the provider route id of the model request, when known.

## 描述 1609

Retrieve one URL through the selected provider. Resolves the provider at call time with the selection rules above; throws WebError when the capability cannot run. A non-2xx response is a result, not a throw.

## 描述 1610

the URL plus retrieval options.

## 描述 1611

Whether the provider `fetch()` would select can authenticate a fetch made for a model request on the `llmProvider` chat route. Asks only that provider's `ready()`; one without `ready()` counts as ready. Makes no network calls. A selection failure answers true, because `fetch()` reports that failure as a structured `WebError`.

## 描述 1612

The Web GUI this process serves, provided by the `web-runtime` row.

## 描述 1613

The URL this GUI advertises, also used for `DSH_WEB_URL` and the startup URL line.

## 描述 1614

Fire-and-forget rule runtime. Session creation is the only built-in action.

## 描述 1615

Register one trusted programmatic rule.

## 描述 1616

unique id, provider kind, and arbitrary callback.

## 描述 1617

Start every currently matching rule and return before any callback settles.

## 描述 1618

authenticated provider data; snapshotted before dispatch.

## 描述 1619

The browser HTTP carrier service. Activation loads any configured TLS material, then listens immediately; a material or listen failure rejects initialization, and the boot process reports the failed fiber. Route registration order does not affect requests because configured named routes must be distinct, and a request no named route matches is answered 404 until the fallback owner registers. HTTP and upgrade admission refusals carry `Cache-Control: no-store`.

## 描述 1620

The root URL local clients use to reach the bound listener: the protocol, the bindUrlHost form of the bind address, and the listening port.

## 描述 1621

Register a named route. Duplicate (kind, path) throws — route patterns are a composition-level contract, so a collision is a misconfiguration.

## 描述 1622

kind, path, and the owning handler or resource.

## 描述 1623

Register an exact-path HTTP upgrade route. Duplicate paths throw because one socket can have only one protocol owner.

## 描述 1624

pathname and handler owning negotiation plus socket use.

## 描述 1625

Claim the fallback seat: the handler or resource answering every request no named route matches (the SPA dist server in the shipped Web composition). One owner only — a second registration throws, because two fallbacks cannot compose.

## 描述 1626

a handler owning the full response lifecycle of unmatched requests, or an object declaring `handler` or `resource` and auth.

## 描述 1627

Read the response an HTTP request for the same URL would receive, as the resource computes it for `peer`, without an HTTP exchange. The request path picks the responder by the HTTP match order — exact, longest prefix, then the fallback — and only a resource answers. This method checks no cookie, Host, or Origin: the caller admits the reader before reading. A resolved deny policy returns 403 even for an explicitly admitted Peer.

## 描述 1628

the read; its URL path selects the responder.

## 描述 1629

the Peer the read speaks for, passed to the resource.

## 描述 1630

Register a raw-HTML index transform, the escape hatch for markup no IndexInjection row expresses: renderIndex applies taps in registration order after rendering the structured rows.

## 描述 1631

pure html-to-html function.

## 描述 1632

Run an index.html body through the registered taps in registration order — called by the fallback owner on every index response it renders.

## 描述 1633

the raw index.html body.

## 描述 1634

Gather the structured injection table for one Peer: one `webserver/index-inject` emit, every subscriber pushes its current rows. Fresh per call, so subscribers read live state (module graph, theme preference, the Peer's access) at emit time.

## 描述 1635

the Peer the page speaks for.

## 描述 1636

Render one index.html body for one Peer: the structured injection table first, then the raw `tapIndex` transforms over the result.

## 描述 1637

Workflow Service Definition contract. Invalid requests throw before publication; a live run is holder-owned, its result never rejects, and disposal waits for script and child cleanup. Lifecycle listener failures are contained, and `workflow/end` fires exactly once as the result settles.

## 描述 1638

Parse and execute a workflow script.

## 描述 1639

the script, its `args`, the parent agent, and an optional cancel signal.

## 描述 1640

One owner for each Session's directory and its model-visible changes.

A Session works in one directory. Relative paths resolve from it, and it is the workspace root that the write boundary, file views, and discovery follow. Only Host operations move it, through set or the recovery of ensure. The `working-directory/change` events of a log written while the model could move the directory do not move it.

## 描述 1641

Absolute deployment fallback for Sessions with no recorded original directory.

## 描述 1642

Read the committed directory without filesystem I/O: where relative paths resolve, and the workspace root of everything that follows the Session's checkout.

## 描述 1643

Session whose directory is requested.

## 描述 1644

Validate the current directory and restore the original project when it disappeared.

## 描述 1645

live or unpublished Agent owning the Session.

## 描述 1646

cancellation for filesystem inspection.

## 描述 1647

Move one Session's directory to `path`. Existing processes keep their directories. Callers are Host operations that chose the directory; a model-supplied path would move the workspace-write boundary with it.

## 描述 1648

absolute path or a path relative to its current directory.

## 描述 1649

cancellation before the durable change.

## 描述 1650

Serves the summaries and file comparisons the recorder keeps for live Sessions.

## 描述 1651

The summary announced by one `workspace/changes` event.

## 描述 1652

the Session that appended the event.

## 描述 1653

the event's sequence number.

## 描述 1654

Compare one listed file's contents at turn start and turn end.

## 描述 1655

the file's index in the summary's `files`.

## 描述 1656

cancels the reads.

## 描述 1657

Host service backing the generated `ctx.remote.workspace` namespace.

## 描述 1658

Create or idempotently resolve one Workspace over an existing directory.

## 描述 1659

directory path to register.

## 描述 1660

Initialize or reuse the default Workspace during first-use startup. The directory name is fixed, so the Host never renames or relocates an existing default; its initial title is that same name, which browser consumers label in the reader's language.

## 描述 1661

caller lifetime; cancels native directory lookup.

## 描述 1662

Rename one Workspace to a unique non-blank title.

## 描述 1663

Workspace identity and proposed title.

## 描述 1664

Remove one Workspace registration while retaining files and Sessions.

## 描述 1665

Workspace identity to remove.

## 描述 1666

Move one Workspace within the registry display order.

## 描述 1667

moved Workspace and optional anchor.

## 描述 1668

Move one accounted Session within a Workspace.

## 描述 1669

Workspace, Session, and optional anchor identities.

## 描述 1670

Hide one known Session from Workspace grouping surfaces.

## 描述 1671

Session identity to archive.

## 描述 1672

Restore one archived Session to Workspace grouping surfaces.

## 描述 1673

Session identity to unarchive.

## 描述 1674

Surface one known unarchived Session ahead of unpinned Sessions.

## 描述 1675

Session identity to pin.

## 描述 1676

Remove one Session's pin without changing its saved Session order.

## 描述 1677

Session identity to unpin.

## 描述 1678

Stream a complete Workspace baseline followed by ordered increments. A non-owner receives only the Workspaces and Sessions `allows()` admits. When a delivered Workspace is no longer admitted at its next change or the next order change, the stream sends a `replace` frame with the complete filtered state instead of a `remove`, because a Client never resurrects a removed Workspace; a `remove` frame reports a deletion and reaches only a Client that received that Workspace.

## 描述 1679

Host Remote file reads and workspace directory observations over the composed filesystem.

## 描述 1680

Resolve the scope other Host services use to open the same `session/<id>/<path>` addresses: a live Session's sandbox workspace root, else a stored Session's cached directory, else its header directory.

## 描述 1681

Session identity received on the wire.

## 描述 1682

cancellation for the persistence read of a stored Session.

## 描述 1683

Read one page of lines from a UTF-8 file readable by the filesystem backend.

## 描述 1684

header-derived workspace root for the Session identity on the wire.

## 描述 1685

absolute path or path relative to the workspace root; files outside it are allowed.

## 描述 1686

the line window; omitted fields take the page defaults.

## 描述 1687

Read a complete regular file or one byte range without text decoding.

## 描述 1688

target path, absolute or workspace-relative; relative to the base file's directory when provided.

## 描述 1689

optional base file and range; without a range the complete-file cap applies.

## 描述 1690

Report one regular file's identity, version, and size without its content.

## 描述 1691

List the direct children of one directory inside the Session's workspace.

## 描述 1692

workspace path, absolute or relative to the workspace root.

## 描述 1693

Search files and their inferred ancestor directories with packaged ripgrep. Native ignore rules apply unless disabled; VCS metadata, symlinks and empty directories are absent. Within the bounded set of listed files, matches sort by depth, then workspace-relative path.

## 描述 1694

the query, literal exclusions, and hidden/ignore switches.

## 描述 1695

caller cancellation, forwarded to the subprocess; rejection preserves its reason.

## 描述 1696

Watch one file or a directory's direct entries in the Session's filesystem. Files use the backend's read authority; directories remain workspace-scoped.

## 描述 1697

target path; the Host determines its type and confines directories to the workspace.

## 描述 1698

Durable workspace registry. Startup waits for `sessionPersistence`, builds one canonical-cwd header index, and completes the one-time history bootstrap before the service becomes active. The persistence dependency is mandatory so an unavailable peer can never be mistaken for an empty history and commit the initialized marker.

## 描述 1699

Create or reuse a workspace for an existing directory. The fully qualified path is canonicalized through `fs.realpath`; a relative, nonexistent, or non-directory path rejects. Repeated calls for the same canonical path return the existing entity without changing its title. A newly created workspace is prepended to the durable registry order. Different canonical paths may share a display title.

## 描述 1700

Existing directory to own, in a fully qualified path spelling.

## 描述 1701

Display title used only when a new record is created.

## 描述 1702

Initialize the default Workspace only while both the registry and Session history are empty. Repeated requests reuse its durable identity; deleting that registration permanently disables automatic creation.

## 描述 1703

resolve the absolute directory; called only for eligible creation, inside the registry mutation queue. Missing directories are created recursively before registration, and the initial title is the requested directory's own final segment — not the canonical one, so a symlink at that path does not retitle the Workspace after its target. After resolution, caller cancellation does not roll back creation or registration.

## 描述 1704

Look up a workspace by id.

## 描述 1705

Workspace id.

## 描述 1706

Synchronous workspace projection in durable registry order. Every entity's `sessionIds` getter is already filtered by the startup/live canonical-cwd header index; this method performs no persistence reads.

## 描述 1707

Delete one workspace registration while retaining its directory and every session log. The durable order is updated before the table deletion; a failed table write restores the prior order and keeps the entity published. Unknown ids are an idempotent no-op for domain callers.

## 描述 1708

Workspace registration to remove.

## 描述 1709

Move one workspace within the durable display order, DOM-insertBefore-like. With an anchor it lands before that workspace; without one it appends.

## 描述 1710

Workspace to move.

## 描述 1711

Workspace anchor; omitted appends.

## 描述 1712

Archive one session durably. The session must exist (live or in session persistence); its workspace accounting — or lack of one — is irrelevant. Without `stopActivity` the session must also be inactive: the `workspace/session-activity` waterfall is asked once, and any reported activity rejects with WorkspaceActiveSessionError before anything is written. With `stopActivity` the archive is written without an activity check, and the `workspace/session-stop` providers are then asked to stop the session's work: the durable archive set is what a provider's `agent/pre-step` gate reads, so every wake the stops induce is already blocked. Archiving drops the session's pin in the same durable write (pinning and archival are mutually exclusive). An already archived id resolves without writing, asking, or stopping.

## 描述 1713

The session to archive.

## 描述 1714

Whether running work is stopped instead of refusing.

## 描述 1715

Unarchive one session durably by dropping it from the registry-global archive set; the accounting slot was never touched, so the session returns to its recorded position. Unarchiving runs no session-existence check because removing an id cannot introduce an unknown one, so an entry whose session is gone still resolves. An id that is not archived resolves without writing.

## 描述 1716

The session to unarchive.

## 描述 1717

Pin one session durably, prepending it to the registry-global pin set. The session must exist (live or in session persistence) and must not be archived. An already pinned id resolves without writing or reordering.

## 描述 1718

The session to pin.

## 描述 1719

Unpin one session durably by dropping it from the registry-global pin set. Unpinning runs no session-existence check because removing an id cannot introduce an unknown one, so an entry whose session is gone still resolves. An id that is not pinned resolves without writing.

## 描述 1720

The session to unpin.

## 描述 1721

Resolve by canonical directory path without creating or mutating a workspace. A missing path rejects during `realpath`; an existing unowned directory returns `undefined`.

## 描述 1722

Existing directory path in a fully qualified spelling.

## 描述 1723

Creates retained Git worktrees under the mounted filesystem and sandbox providers, moves Sessions into and out of them, records each creation and entry in the Session log, and reclaims a clean, unreferenced checkout when the Session that created it is archived.

## 描述 1724

Create a fresh branch and checkout at a pinned local revision, then enter it. A request that asks to fetch first fetches its remote-tracking branch, only that branch and without tags, then pins the fetched commit. Existing branches or checkout paths fail. Uncommitted files stay in the source checkout. Checkout disables configured clean, smudge, and process filters without changing Git config. Repository-local replacement refs still apply; baseCommit reports the resolved object name. The new checkout becomes current only after Git setup succeeds. Failures may retain newly allocated Git/filesystem artifacts; no branch or checkout is removed automatically.

## 描述 1725

caller whose current directory selects the source repository and file policy.

## 描述 1726

optional new name, local revision, and fetch switch; defaults are generated name, HEAD, and no fetch.

## 描述 1727

cancellation of lookup, creation, and working-directory publication.

## 描述 1728

receives each stage before it begins; it must not throw.

## 描述 1729

Check out a removed worktree again at its recorded directory: its branch when the branch still exists, otherwise a new branch of the same name at `baseCommit`. Only the missing target's unlocked registration is removed, and an existing directory fails. Changes that were never committed are not recovered. Checkout disables configured clean, smudge, and process filters, as creation does. The calling Session's working directory does not change. Failures may retain newly allocated Git/filesystem artifacts.

## 描述 1730

caller whose sandbox policy confines the commands.

## 描述 1731

recorded directory, branch, base commit, and source repository root.

## 描述 1732

cancellation of the restoration.

## 描述 1733

receives each stage before it begins, never `fetch`; it must not throw.

## 描述 1734

Move the calling Session into an existing worktree in the pool of the checkout it works in. The directory `name` selects must lie inside that pool and be a registered worktree of the repository; neither Git state nor files change. The Session's log records the entry, so exit returns it to the checkout it entered from. Archiving the Session never removes a checkout it only entered.

## 描述 1735

caller whose current directory selects the checkout and its pool.

## 描述 1736

name of the worktree inside the pool.

## 描述 1737

cancellation of lookup and of the working-directory change.

## 描述 1738

Return the calling Session from the worktree it works in to the checkout it entered that worktree from: the source checkout of a creation, or the checkout whose pool holds an entered worktree. The worktree is the recorded creation or entry, the Session's own or fork-inherited, with the longest directory containing the Session's current directory. Its checkout and branch remain.

## 描述 1739

caller whose current directory lies in a recorded worktree.

## 描述 1740

cancellation of directory validation and of the working-directory change.

## 描述 1741

Read the archive cleanup of a Session's created checkout; waiting never starts one. Absent without the Workspace and query providers.

## 描述 1742

archived Session whose cleanup is read; reading neither loads nor resumes it.

## 描述 1743

null reads at once; a matching revision waits for that attempt to settle.

## 描述 1744

A declarative agent entry failed before it could publish a live agent. Consumers that buffer work for the configured identity use this transient signal to reject that work instead of waiting forever. Normal factory teardown suppresses failures from the cancelled startup attempt.

## 描述 1745

.error - persistence, setup, or publication failure.

## 描述 1746

One session committed a different agent preset to its durable log. Consumers invalidate only state derived from that session's composition.

## 描述 1747

the session whose composition changed.

## 描述 1748

the preset recorded by the committed selection.

## 描述 1749

Process-local assistant-stream publication. Chunk frames are transient; the loop appends one final v2 `assistant/message` or `assistant/attempt` with the same stream before a committed end frame.

## 描述 1750

.frame - one ordered start, chunk, or end publication. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1751

An entered agent is ready for per-agent initialization after factory setup. Listeners run in order and are awaited before creation resolves. AgentLoop holds queued input until all listeners finish. A throw or rejection fails creation and skips later listeners. Disposal retains the scope and session until dispatch settles; listeners must not await agent.whenIdle() or their own owner's disposal.

## 描述 1752

.signal - factory initialization cancellation signal, when provided. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1753

An agent left the registry; AgentLoop emits this after driver quiescence and scoped-registration unwind, but before session detachment. Custom registry users own their driver-ordering contract.

## 描述 1754

.agent - the exact agent removed from the registry. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1755

A step or turn errored. The machine reports a failure here even when the error has no in-turn position for a durable record.

## 描述 1756

.error - the failure, verbatim. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1757

One message left the inbox inside its open turn. If the proposed step is rejected, the claimed message ends here: it is neither discarded nor re-emitted as a user/message, and the turn closes without a step.

## 描述 1758

.turn - the owning turn. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1759

One message was discarded from the live inbox.

## 描述 1760

.message - the discarded message. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1761

One message entered the live inbox.

## 描述 1762

.message - the inserted message. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1763

Reject a proposed step or replace the messages that enter it. Calling `next()` preserves the current messages.

## 描述 1764

.modelSelection - captured step selection, retained across retries; omitted effort uses adapter defaults. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1765

Handle one failed model-request attempt before the loop retries or closes its step. A listener returns `{ kind: 'retry' }` without calling `next()` when it owns recovery, or calls `next()` to delegate. The default `undefined` leaves the failure terminal.

## 描述 1766

.signal - the turn abort signal. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1767

Agent status changed (`idle` ⇄ `running`). A waking delivery enters `running` synchronously after reserving cancellation; `idle` means no driver remains scheduled or active.

## 描述 1768

.status - the status just entered (the transition's destination). Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1769

The turn is about to close: the model owes no response (no live tool calls, no fresh steering). Awaited before the boundary commits — a listener that objects steers (`agent.steer(...)`) and the machine re-reads its inbox: fresh steering runs another step, none closes the turn. Data decides, so listener order cannot change the outcome. The inverse control (stop a tool loop early) is data too: a tool result carrying `concludesTurn` ends the turn at its step. The conclusion never short-circuits already-submitted next-step work: same-step `additionalContexts` or racing steering still runs, and the turn closes only when that inbox drains.

## 描述 1770

.signal - the current turn's explicit abort signal. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1771

One user-authored durable message advanced Session list activity.

## 描述 1772

addressed Session identity.

## 描述 1773

durable message time used for list ordering.

## 描述 1774

A Session became visible or its Agent was created or disposed. Consumers upsert the summary and replace its current running and availability state.

## 描述 1775

current list row for the Session.

## 描述 1776

One Agent failed outside a durable turn position.

## 描述 1777

Agent and Session identity.

## 描述 1778

user-safe failure chain.

## 描述 1779

A Session left the live Host registry.

## 描述 1780

removed Session identity.

## 描述 1781

One Agent changed running state.

## 描述 1782

whether the Agent is running.

## 描述 1783

Profile patches were reconciled into the running Loader tree: every entry update settled and no new inactive entry was introduced. Carries no diff; listeners re-read Loader entries.

## 描述 1784

Ask composed answerers for one decision. Return an outcome to claim the request or call `next()` to delegate. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1785

pending approval request.

## 描述 1786

One authorization attempt has finished and released its key. Fires for every terminal outcome, failures included, so a surface watching a key it did not start (a second browser tab) learns the attempt is over.

## 描述 1787

the credential record the finished attempt was authorizing.

## 描述 1788

how it ended, including the `failed` case its caller sees as a thrown error.

## 描述 1789

A command was registered or unregistered. This is an unfiltered registry notification because a global or scoped change may affect any UI view. Observer failures are contained and cannot veto the registry mutation.

## 描述 1790

Recover a failed summary request by synchronously recording a durable change to its selected input. Return true only after making progress; the provider re-derives and re-prices the selection before retrying. Call next() when the failure cannot be recovered. Decisions survive a later summary failure or cancellation.

## 描述 1791

.signal - optional compaction cancellation signal.

## 描述 1792

delegate to the next recovery listener.

## 描述 1793

Admit or wrap an authenticated shared API request, including body transfer. Existing requests continue when a listener refuses subsequent requests.

## 描述 1794

Authenticated incoming HTTP request.

## 描述 1795

Response owned until the delegated bridge settles.

## 描述 1796

Delegate to the next listener or the shared API bridge.

## 描述 1797

One exact Plugin/Package activation is now live in the Host.

## 描述 1798

stable plugin, immutable package, run identity, and label.

## 描述 1799

One exact activation was withdrawn.

## 描述 1800

plugin, package, and run identity.

## 描述 1801

Request a live read-only query from the Client inspect registry.

## 描述 1802

correlation, Session, provider, method, and JSON input.

## 描述 1803

Notify every Client that an inspect query has settled or been cancelled.

## 描述 1804

exact query identity that is no longer answerable.

## 描述 1805

A Client-bearing activation needs a browser page, and may require a user decision.

## 描述 1806

correlation identity, owner, target version, mode, and approval requirement.

## 描述 1807

A pending Client activation request left the answerable state.

## 描述 1808

request identity and outcome.

## 描述 1809

Committed change to a stored credential record: a `modifyRecord` that wrote, a `deleteRecord` that removed, or an external edit observed in storage. Separate from `credentials/reference-updated` because the two key grammars are disjoint — a listener that received both on one event could not tell which space a subject belongs to. Listener failures are contained on the same terms as `credentials/reference-updated`.

## 描述 1810

the record whose stored value changed.

## 描述 1811

Committed change to a provider-managed credential source: a `set`, an `unset`, or an external edit observed in storage. Ambient process-environment changes are not observable and never emit. Listener failures are contained and logged — a sync throw and an async rejection alike — without changing the committed operation's outcome.

## 描述 1812

the reference whose stored value changed.

## 描述 1813

An account model request requires the user to sign in.

## 描述 1814

Server rejection removed the current account credential; this notification is not replayed.

## 描述 1815

Local grant removal has completed. After the listeners return, the `revoked` signal of that grant's request credentials aborts.

## 描述 1816

A domain record or the global singleton changed, emitted once per write strictly after the backend acknowledged durability. Events of one domain arrive in its write-chain order.

## 描述 1817

domain, table (`''` for global), key (`''` for global), operation discriminant, and on `put` the new snapshot.

## 描述 1818

Observe a durable cold feedback mutation without publishing a live Session. Observers run before write ownership is released and must not await another message-feedback operation for this Session. The payload is borrowed read-only; deep-clone it before transferring ownership (for example, to Session.fromRestore).

## 描述 1819

committed canonical prefix, including the feedback as its last event.

## 描述 1820

Announces a provider registration or withdrawal after the registry changes. Listener failures are logged without preventing other listeners from running.

## 描述 1821

family whose provider changed.

## 描述 1822

Announces a review change the host accepted through this service: a thread or pending-review write, a submitted review, or a viewed mark. Changes whose outcome is unknown, refused, stale, or unsupported are not announced. Listener failures are logged without preventing other listeners from running.

## 描述 1823

change request the change went to.

## 描述 1824

what changed and the head commit it was made against.

## 描述 1825

Single-slot decision for FileSystem.deleteFile; the first returned guard wins. Calling next() delegates to an unconditional deletion.

## 描述 1826

the resolved source about to be removed.

## 描述 1827

the opaque tool-execution context used to select observed state.

## 描述 1828

Single-slot decision for the next FileSystem.editText. Calling `next()` yields an unconditional edit; the first returned guard wins.

## 描述 1829

the resolved target about to be edited.

## 描述 1830

the opaque tool-execution context the decider keys off.

## 描述 1831

Record an authoritative positive or negative observation. Listeners must be synchronous recorders: throws fail the tool call and returned promises are not awaited.

## 描述 1832

the target whose presence or absence was observed.

## 描述 1833

present with its version, or confirmed absent.

## 描述 1834

the observing tool-execution context; undefined records nothing useful.

## 描述 1835

Single-slot decision for the next FileSystem.writeText. Calling `next()` yields the bare provider's unconditional write; the first listener that returns an intent owns the decision rather than composing with peers.

## 描述 1836

the resolved target about to be written.

## 描述 1837

Process-local goal activation changed for one session.

## 描述 1838

session id and the exact current goal activation, or no goal after a clear.

## 描述 1839

Goal mutation accepted by one live agent. The matching `goal/change` session event has already committed. Listener failures are contained. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1840

.change - fresh current projection or clear tombstone.

## 描述 1841

A watched file has no module or configuration handler.

## 描述 1842

Canonical file URL.

## 描述 1843

Module replacements have finished loading.

## 描述 1844

Replaced plugins and their module locations.

## 描述 1845

Prepare headers for one pi-ai inference call, excluding model discovery. Listeners run synchronously and must call next(); they may edit only the request-owned headers and must not retain them. Throws fail the call with REQUEST_HEADERS before inference I/O. Harness attribution wins afterward. Non-TypeError messages are user-visible and must exclude secrets. TypeError details and non-Error values are replaced with safe guidance.

## 描述 1846

immutable routing metadata from the exact prepared call.

## 描述 1847

fresh profile headers, shared only within this dispatch.

## 描述 1848

continue header preparation through the remaining listeners.

## 描述 1849

The provider topology changed: an adapter registered or unregistered routes, or the configurable-provider directory gained or lost entries. This payload-free registry notification fires at each commit point (including registration disposal); consumers re-read `listProviders()`, `listModels()`, or `listConfigurableProviders()` for the new state. Observer failures are contained and cannot veto the registry mutation.

## 描述 1850

A provider's advertised models or display metadata changed; consumers reload `listModels()`.

## 描述 1851

route whose model catalog changed.

## 描述 1852

Waterfall around every streaming model call (retry, replay, routing). Bound to the LlmRuntime; call `next()` to reach the resolved adapter's stream, or yield your own chunks to short-circuit.

## 描述 1853

the full request. A LOOP-built request carries the process-local {@link markAgentLoopRequest} identity and arrives deep-frozen (mutation throws): its content is a pure function of the session log (the reconstructability Agent Note), so listeners read it, never rewrite it. Hand-built calls do not carry that marker; callers own their request inputs and must keep them unchanged until the stream settles.

## 描述 1854

A managed server's connection status or authorization view changed; read `list()` for the current authorization view. Emitted while the manager is live and either the entry is configured or registered, or a runtime record remains. Removed entries may emit cleanup failures; `watch` and `list()` report removals. Lifecycle operations do not wait for listeners. Synchronous throws and returned promise rejections are logged without skipping other listeners.

## 描述 1855

the configured `servers` key or registered name.

## 描述 1856

the status now current for that server.

## 描述 1857

The selectable process catalog changed. Payload-free by design: consumers subscribe first, then re-read the complete catalog.

## 描述 1858

The profile's plugins, bundles, or composition changed: a manager operation completed. A patch generation applied outside the manager, by HMR's watcher after a CLI or hand edit, announces nothing here.

## 描述 1859

what changed.

## 描述 1860

One chunk of an installation run's output, streamed as the run produces it.

## 描述 1861

the chunk and the run it belongs to.

## 描述 1862

An installation moved between its Host phases. `installing` is announced once per registry the installation asks, with the attempt's registry and position; `cancelling` and `applying` once.

## 描述 1863

the installation's request id and phase, with the attempt while installing.

## 描述 1864

One manager invocation started or ended; subscribers run independently without delaying management.

## 描述 1865

Correlated operation facts; a start without an end has an unknown outcome.

## 描述 1866

An update moved to its next step: checking the target, removing the installed version, installing the target, or reinstalling the removed version after the target failed. Announced once per step.

## 描述 1867

the update's request id and step.

## 描述 1868

The configured index sources changed.

## 描述 1869

Durable task set changed; clients refetch global task and Session-active catalogs.

## 描述 1870

Restore a reminder's Session through its embedding's owning controller. Call next() to use the Web Session controller.

## 描述 1871

Original Session receiving the reminder.

## 描述 1872

Transform one outbound record before it reaches the backend. This waterfall is the Service Definition's redaction extension point. It ships NO rules of its own: the innermost `next()` passes the record through unchanged, and with no listener mounted records reach the backend as captured, so exported data is exactly as clean as the rules a deployment mounts. Listeners stack by transforming `next()`'s return value; returning without `next()` replaces everything beneath. Dispatched synchronously on the capture hot path inside the coordinator's containment: a throwing listener withholds that one record (fail-closed) and never reaches the agent loop. Live capture dispatches at append time; on-demand capture dispatches while reading the canonical log. Redaction applies to the exported copy only; the canonical session log is never rewritten.

## 描述 1873

the candidate record, already the coordinator's own deep copy; listeners return a (possibly new) record and must not mutate it.

## 描述 1874

Read-only creation announcement after store entry. New events reject until every synchronous listener has returned successfully. A synchronous throw vetoes creation and rolls back with a paired disposal; detach requested during dispatch is deferred. A returned-promise rejection is logged but cannot retroactively veto this synchronous boundary. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only sessions entered through that agent's context.

## 描述 1875

the session just entered and announced.

## 描述 1876

Emitted once when an announced session leaves the store, including publication rollback, but never for an entry whose creation announcement did not begin. Listener failures are logged and contained. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`) reuses the owner scope.

## 描述 1877

the session that is no longer live in the store.

## 描述 1878

Post-commit, fire-and-forget append feed. The listener snapshot resolves before the log push, but callbacks run after it; observer failures are logged and contained without making the committed append fail. Array append commits every member before publishing them in order; `session.seq` and `session.surface` already include the complete batch. `session.currentBatchPublication` identifies the member being delivered. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only events from sessions entered through that agent's context.

## 描述 1879

the session whose log grew.

## 描述 1880

the appended event, exactly as recorded.

## 描述 1881

Awaited parallel durability checkpoint: every listener runs and the caller awaits all of them, with no waterfall veto. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`) reuses the session's owner scope.

## 描述 1882

One profile entry's form values, availability, or page policy changed. Form clients re-read its schema, resolved values, and revision.

## 描述 1883

The entry's new revision.

## 描述 1884

A skill provider, runtime contribution, or provider-backed catalog may have changed. This is an unfiltered invalidation notification; consumers refetch the catalog for their own lookup options. Listener failures are contained and cannot veto the registry mutation.

## 描述 1885

A published child settled. Scope-filtered dispatch uses the same subagent tree-root carrier as `subagent/start`, so the lifecycle pair reaches the same scoped audience.

## 描述 1886

run identity, durable direct creator `parentSessionId`, and terminal outcome.

## 描述 1887

A provider became resolvable in the registry.

## 描述 1888

the registered provider.

## 描述 1889

A provider left the registry. Accepted runs remain holder-owned.

## 描述 1890

the provider name that no longer resolves.

## 描述 1891

A provider established a published child. For in-process providers, `ctx.agents.get(info.id)` resolves during this notification. Scope-filtered dispatch keys the carrier by the subagent tree root, so a root-scoped listener observes all subagent tree activations. Paired with `subagent/end`.

## 描述 1892

provider, child identity, and durable direct creator `parentSessionId`.

## 描述 1893

Presentation waterfall over assembled sections, contexts, and variables. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): scoped listeners receive only that scope's assemblies. Returned section text determines updates; omitting a previously admitted section leaves its instructions unchanged. Empty text withdraws its instructions; registration disposal retires it. Tool declarations remain provider-owned. A supplied signal controls only this explicit assembly request and must not be retained to control later turns. A registered complete section is restored after this waterfall, so listeners cannot add to or replace that scope's system prompt.

## 描述 1894

the mutable assembly built from registered providers.

## 描述 1895

the caller's per-assembly context.

## 描述 1896

Emitted when any prompt provider changes. This registry notification is unfiltered because a global change affects every scope.

## 描述 1897

A saved user edit entered or left P0. Model task patches do not emit it.

## 描述 1898

the session that owns the task.

## 描述 1899

A tool was registered or unregistered, or a scoped restriction changed. Unfiltered registry notification: scoped listeners receive changes from every scope because a global contribution can affect every agent's next assembly.

## 描述 1900

Around-dispatch waterfall for timeout, retry, or metrics. `next()` returns a normalized result; wrappers may change only `exec.signal`, while call identity remains immutable. The registry re-fuses the original caller signal before the body, so replacement cannot detach caller cancellation; wrappers must still restore their signal and reach quiescence. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent's calls.

## 描述 1901

the allowed call about to dispatch (name, parsed arguments, caller agent, signal).

## 描述 1902

Accept, replace, enrich, or block a normalized dispatch result. `next()` accepts it unchanged; thrown tools still reach this waterfall as errors. Async listeners must observe `exec.signal`; after they settle, caller cancellation replaces only a successful accepted outcome with the code selected by whether the tool body was invoked. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent's calls.

## 描述 1903

the call that just ran (name, parsed arguments, caller agent).

## 描述 1904

the dispatch outcome a listener may accept, replace, or block.

## 描述 1905

Allow, deny, cancel, or ask before dispatch. `next()` delegates to allow; `cancel` selects the canonical pre-dispatch cancellation result, and missing approval support turns `ask` into denial. Async gates must observe `exec.signal`; the registry rechecks cancellation after they settle but never abandons their promise. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent's calls.

## 描述 1906

the pending call (name, parsed arguments, caller agent).

## 描述 1907

Allow a listener to replace content in the DURABLE LOG COPY of one `run_code` sub-dispatch outcome before the bridge appends its `tool/ptc-dispatch` event. `next()` keeps the content unchanged; a listener may return replacement blocks (e.g. the spill policy's preview + locator for an oversized text result). Only the logged copy is affected — the program already received the complete value, and the model sees neither. A throwing listener is contained: the bridge falls back to logging the original settled content. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent's dispatches.

## 描述 1908

the parent execution, sub-call identity, and the settled content to log.

## 描述 1909

Observe the frozen, lossless-JSON final outcome. Listener failures are contained. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): keyed by `exec.agent`.

## 描述 1910

the execution object that traversed the pipeline.

## 描述 1911

a deep-frozen snapshot of the final returned result.

## 描述 1912

Ask composed answerers for structured user input. Return an answer to claim the request or call `next()` to delegate. Scope-filtered dispatch (`@deepseek-ai/dsh-scope`): agent-scoped listeners receive only that agent.

## 描述 1913

pending user-question request.

## 描述 1914

The set of registered search or fetch providers changed: one provider registered, or its registration was disposed. Payload-free; consumers re-read `ctx.web.listProviders()` (Remote `web/listProviders`) for the new list. Fires after each committed registry mutation. Observer failures are contained and cannot veto the mutation.

## 描述 1915

Admit a matched request synchronously; the first decision wins.

## 描述 1916

headers, target, transport, and available cancellation state.

## 描述 1917

resolved route policy; deny never emits this event.

## 描述 1918

Collect complete entry URLs for an advertised server address.

## 描述 1919

advertised server base URL without provider credentials.

## 描述 1920

entries appended synchronously in listener order.

## 描述 1921

Collect the structured index injection table for the page `peer` speaks for. Emitted on every index render and every worker boot-payload request; listeners push their current rows, so a row's data is read fresh at emit time.

## 描述 1922

Mutable row table; listeners append in activation order.

## 描述 1923

The Peer the rendered page speaks for.

## 描述 1924

Handle an HTTP request before named-route and fallback dispatch.

## 描述 1925

original incoming HTTP request.

## 描述 1926

response owned by the listener or its delegated handler.

## 描述 1927

dispatch to the next listener or the matching route.

## 描述 1928

Handle an admitted upgrade before its registered protocol handler.

## 描述 1929

original upgrade request.

## 描述 1930

transport owned by the upgrade.

## 描述 1931

bytes received after the HTTP headers.

## 描述 1932

authenticated identity, absent for anonymous admission.

## 描述 1933

delegate to the next listener or protocol handler.

## 描述 1934

One `agent()` call settled (clean result, child failure, or run cancellation). Paired with Events['workflow/agent-start'] by `agent.seq`, exactly once per started call on every stop path — on an engine termination path the end is engine-synthesized with outcome `'cancelled'`.

## 描述 1935

the run's identity snapshot.

## 描述 1936

the call identity plus its outcome.

## 描述 1937

One `agent()` call established a published child run. Paired with Events['workflow/agent-end'] by `agent.seq`. A call that never receives a published run from the provider emits neither event in this pair.

## 描述 1938

the call's sequence number, label, phase, and child id.

## 描述 1939

A workflow run settled (any stop reason). Fired when WorkflowRun.result resolves. Paired with Events['workflow/start'].

## 描述 1940

the outcome data (stop reason, error, agent count) — deliberately WITHOUT the result value (see {@link WorkflowResultInfo}).

## 描述 1941

The script emitted a narration line (a `log(message)` call).

## 描述 1942

the logged message, verbatim.

## 描述 1943

The script entered a phase (a `phase(title)` call) — progress grouping for observers; no execution semantics.

## 描述 1944

the phase title, verbatim.

## 描述 1945

A workflow run started — the script's meta block validated, the body about to execute. Paired with Events['workflow/end'].

## 描述 1946

the run's identity snapshot (id + meta).

## 描述 1947

Coordinate directory validation and publication with a resource operation on the directory, such as a checkout being removed. A listener that must wait awaits that operation, then calls `next()`; every other listener calls `next()` at once. A rejection fails this access and leaves the recorded directory unchanged; it is not a fallback.

## 描述 1948

owner, requested path (null validates the current directory), and the access's cancellation.

## 描述 1949

perform validation and commit.

## 描述 1950

Ask the composed providers what still runs for a session before it is archived. A listener prepends its own SessionActivity entries to the result of `next()`; the registry's innermost callback returns an empty list, so a composition without providers archives freely. Any non-empty result refuses the archive without a write.

## 描述 1951

the session about to be archived.

## 描述 1952

delegate to the remaining providers.

## 描述 1953

Admit optional follow-up work after durable archival and any stop requests. Dispatched inside the registry's write queue: a listener registers its work and returns, and runs the work and any unbounded I/O afterwards. Listener failures are logged without undoing archival. Listeners own and drain their background work.

## 描述 1954

newly archived Session; repeated archive requests do not dispatch.

## 描述 1955

Stop a session's running work because the caller archived it with `stopActivity`; the archive set is durable when this dispatches. Each provider stops its own families — cancelling a turn, its subagent descendants, owned jobs, or active schedules — through the same cancel paths the user's own stop actions use, so the session log ends every open turn regularly and a later unarchive can continue the conversation. Listeners issue their stop requests without waiting for running work to settle; a listener may await its own durability barrier. A rejection is logged by the registry and does not undo the archive.

## 描述 1956

the session being archived.

## 描述 1957

Cancel or settle archive follow-up work before making a Session available again. A rejection retains the archived state.

## 描述 1958

Session about to leave the archive set.

## 描述 1959

A cleanup attempt changed state. Fires once at admission with `scheduled` and once at settlement with the final status.

## 描述 1960

the archived Session, the checkout, and the attempt state.
