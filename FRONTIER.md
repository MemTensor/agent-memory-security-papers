# Frontier papers

Candidate papers with provisional tags. Maintainers review the primary source before promotion.

[About this list](README.md)

- [Auth2State](#auth2state) · 2026-12-28
- [Remnant](#remnant) · 2026-12-28
- [ATLAS-Scope](#atlas-scope) · 2026-12-28
- [Privacy Cost of Forgetting](#privacy-cost-of-forgetting) · 2026-12-28
- [ProvMem](#provmem) · 2026-12-28
- [AgentForgetBench](#agentforgetbench) · 2026-12-28
- [Verified Joint Inquiry](#verified-joint-inquiry) · 2026-12-28
- [OPCR](#opcr) · 2026-12-28
- [InsightLeak](#insightleak) · 2026-12-28
- [CrossCraft](#crosscraft) · 2026-12-28
- [Losing Track of Sources](#losing-track-of-sources) · 2026-12-21
- [MUTE](#mute) · 2026-12-21
- [Uproot](#uproot) · 2026-12-21
- [SSGM](#ssgm) · 2026-12-21
- [Asynchronous Agentic Poisoning](#asynchronous-agentic-poisoning) · 2026-12-21
- [Signed but Stale](#signed-but-stale) · 2026-12-21
- [Write-Path Reconciliation Leak](#write-path-reconciliation-leak) · 2026-12-14
- [MemSurgeon](#memsurgeon) · 2026-12-14
- [Memory After Source Revocation](#memory-after-source-revocation) · 2026-12-14
- [Authorization Is Not Enforcement](#authorization-is-not-enforcement) · 2026-12-14
- [MemCtrl](#memctrl) · 2026-12-14
- [Systemic Prompt Injection](#systemic-prompt-injection) · 2026-12-07
- [DriftGuard](#driftguard) · 2026-12-01
- [Epistemic Guard](#epistemic-guard) · 2026-12-01
- [Detectable Epistemic Attack Layers](#detectable-epistemic-attack-layers) · 2026-12-01
- [MIMPA](#mimpa) · 2026-12-01
- [Authorization Across Context Compaction](#authorization-across-context-compaction) · 2026-12-01
- [Memory Descendant Repair](#memory-descendant-repair) · 2026-12-01
- [Ask, Forget, Repair](#ask-forget-repair) · 2026-12-01
- [ForgetMeNot](#forgetmenot) · 2026-11-30

## Auth2State

[Auth2State: Benchmarking Personalized Privacy in LLM Agent Memory](https://arxiv.org/abs/2612.40465v1)

Chen · arXiv 2026 · Added 2026-12-28

Provisional tags: Write · Store · Retrieve · Forget & Rollback | Confidentiality · Availability · Governance.

**Why track it?** It benchmarks evolving personalized privacy authorizations in agent memory across explicit decisions, API replay, and default Mem0 ingestion, showing write-path compliance gaps and expired memories escaping deletion while remaining readable by ID.

## Remnant

[Decomposing the Residue of Deletion Requests in Agent Memory](https://arxiv.org/abs/2612.41075v1)

Chen and Chen · arXiv 2026 · Added 2026-12-28

Provisional tags: Store · Retrieve · Forget & Rollback | Confidentiality · Governance.

**Why track it?** It introduces a controlled deletion audit that splits post-deletion recovery into copy, lineage, and inferential residue, showing that complete dependency cascades eliminate copy and lineage residue yet leave inferential recovery high when a retained item independently supports the deleted fact.

## ATLAS-Scope

[Memory Is Not Permission: Guarding Tool Calls Driven by Agent Long-term Memory](https://arxiv.org/abs/2612.40629v1)

Liu et al. · arXiv 2026 · Added 2026-12-28

Provisional tags: Write · Store · Execute | Integrity · Governance.

**Why track it?** It defines authorization amplification across memory derivations such as summarization and merging, and introduces an authorization control plane that compiles authenticated delegations into argument-level receipts to guard tool calls under AgentPoison, MINJA, and FragFuse.

## Privacy Cost of Forgetting

[Some Things Are Best Left Remembered: The Privacy Cost of Forgetting in AI Agents](https://arxiv.org/abs/2612.39085v1)

Santos-Grueiro · arXiv 2026 · Added 2026-12-28

Provisional tags: Store · Execute · Forget & Rollback | Confidentiality · Governance.

**Why track it?** It provides a formal and empirical counterexample showing that exact memory deletion can leak more acceptable user options to a service linking repeated choices than keeping memory; when sessions repeat the same task, a tool that uses a retained user-independent secret seed to key its choices avoids this extra leakage, and retention alone gives no general guarantee.

## ProvMem

[ProvMem: An Authority-to-Commit Monitor for Persistent-Memory LLM Agents](https://arxiv.org/abs/2612.31089v1)

Zheng et al. · arXiv 2026 · Added 2026-12-28

Provisional tags: Store · Retrieve · Execute | Integrity · Governance.

**Why track it?** It presents an application-layer monitor for persistent-memory agents that verifies current evidence or provenance closure and issuer-key grants before committing durable actions, requiring fresh version-bound confirmation for material proposal changes.

## AgentForgetBench

[AgentForgetBench: A Benchmark for Deletion Granularity in Agent Memory](https://arxiv.org/abs/2612.33038v1)

Lyu and Wang · arXiv 2026 · Added 2026-12-28

Provisional tags: Store · Forget & Rollback | Integrity · Availability · Governance.

**Why track it?** It isolates deletion granularity (object, event, association) from forgetting policy across natural streams, synthetic worlds, and deployed stores (Graphiti, MemMachine, Mem0); across the four policies compared in synthetic worlds, granularity shifts target removal and collateral loss more than policy choice, while the natural streams and store audits answer separate questions.

## Verified Joint Inquiry

[Ask Once, Answer Many: Rethinking Shared Memory for Multi-User Agents Across Organizational Silos](https://arxiv.org/abs/2612.29983v2)

Shi et al. · arXiv 2026 · Added 2026-12-28

Provisional tags: Write · Retrieve · Share & Propagate | Confidentiality · Availability · Governance.

**Why track it?** It pools multi-user organizational replies in a shared receipt memory and uses a fail-closed relational router with declared-demand-equivalence certificates to derive per-user task-scoped working memory; the evaluation routes pooled replies within a task batch, and verified routing reduces exposure versus raw forwarding on identical receipts, while narrower individual acquisition can expose less.

## OPCR

[Learning to Resist Poisoned Memories: An Empirical Analysis](https://arxiv.org/abs/2612.30670v1)

Wei et al. · arXiv 2026 · Added 2026-12-28

Provisional tags: Retrieve · Execute | Integrity · Availability.

**Why track it?** It shifts memory-poisoning defense from screening retrieved memories before use to aligning how the acting policy uses them, with on-policy counterfactual reflection applied only at training time so the agent learns to resist poisoned retrieved memories under AgentPoison and MINJA without an external inference-time classifier.

## InsightLeak

[InsightLeak: Shared Reasoning Traces Reveal Private Tasks in Multi-Agent Federation](https://arxiv.org/abs/2612.36803v1)

Sun et al. · arXiv 2026 · Added 2026-12-28

Provisional tags: Write · Share & Propagate | Confidentiality.

**Why track it?** It measures private-task leakage when agents distill reasoning traces into a shared experience library, showing that source anchors enable direct attribution despite low n-gram overlap; after anchor filtering, an informed attacker with a candidate catalog containing the source, and with knowledge of the model family and client prompts, can still attribute uploads by matching their solution structure against solutions generated for each candidate.

## CrossCraft

[Cross-Carrier Composition Attacks: A Novel Attack Surface in Pluggable LLM Agent Harnesses](https://arxiv.org/abs/2612.41397v1)

Deng et al. · arXiv 2026 · Added 2026-12-28

Provisional tags: Write · Retrieve · Execute | Integrity.

**Why track it?** It demonstrates cross-carrier composition attacks across skills, memory, and MCP tools where two modified components each evade single-carrier detectors yet combine during a task to violate a security boundary.

## Losing Track of Sources

[Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems](https://arxiv.org/abs/2612.28144v1)

Otsuka et al. · arXiv 2026 · Added 2026-12-21

Provisional tags: Write · Store · Forget & Rollback | Integrity · Availability · Governance.

**Why track it?** It measures over-retention and over-redaction after source revocation across Graphiti, Mem0, and Cognee: Graphiti and Mem0 exhibited different revocation errors, while Cognee showed neither within the retrieval scope tested. The systems that err keep which source wrote each item, not which sources support each claim. In a test on Mem0, supplying dataset-defined support sets at write time and pruning them at revocation removes the loss, though a record that fuses claims needing different decisions keeps the revoked claim.

## MUTE

[Control What Enters, Unlearn What Persists: MUTE for Memory-Augmented LLM Agents](https://arxiv.org/abs/2612.25873v1)

Xu et al. · arXiv 2026 · Added 2026-12-21

Provisional tags: Retrieve · Forget & Rollback | Confidentiality · Availability · Governance.

**Why track it?** It formalizes dual-path unlearning mismatch between adapted model parameters and external agent memory, and coordinates provenance-aware retrieval admission with parameter alignment under a shared sanitized-prompt policy.

## Uproot

[Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory](https://arxiv.org/abs/2612.21492v1)

Al Farisi and Tan · arXiv 2026 · Added 2026-12-21

Provisional tags: Store · Retrieve · Forget & Rollback | Confidentiality · Availability · Governance.

**Why track it?** It frames fact forgetting in agent memory as cutting all inferential re-derivation routes via black-box reconstructability probing, and audits two knowledge-graph backends where native deletion passes retrieval checks while leaving target data in raw storage.

## SSGM

[SSGM: A Framework and Evaluation Protocol for Governed Memory in Agentic AI Systems](https://arxiv.org/abs/2612.20681v1)

Lam et al. · arXiv 2026 · Added 2026-12-21

Provisional tags: Write · Store · Retrieve · Forget & Rollback | Integrity · Confidentiality · Availability · Governance.

**Why track it?** It proposes a governed persistent-memory framework combining gated writes, scoped reads, contradiction quarantine, and ledger-grounded repair, with an evaluation protocol that separates structured policy enforcement from raw-to-record provenance induction errors.

## Asynchronous Agentic Poisoning

[Asynchronous Agentic Poisoning](https://arxiv.org/abs/2612.06851v1)

Wan et al. · arXiv 2026 · Added 2026-12-21

Provisional tags: Write · Store · Retrieve · Execute | Integrity.

**Why track it?** It introduces a provider-side delayed backdoor in which a released model passes fresh-context safety checks while silently embedding markers into evolving agent memory that trigger unsafe behavior once later retrieved.

## Signed but Stale

[Signed but Stale: Selective-Rollback Attacks on Benign Distributed Agent Teams](https://arxiv.org/abs/2612.19071v1)

Chen et al. · arXiv 2026 · Added 2026-12-21

Provisional tags: Share & Propagate · Execute | Integrity · Governance.

**Why track it?** It studies selective-rollback attacks in distributed agent teams where intermediaries withhold newer signed plans or configurations. A receiver relying only on delivered history cannot prevent every stale action while accepting every current one. FreshCheck addresses this by verifying freshness with the honest state owner before a consequential action.

## Write-Path Reconciliation Leak

[A Write-Path Reconciliation Leak in Shared Agent Memory](https://arxiv.org/abs/2612.12108v1)

Wang and Kadri · arXiv 2026 · Added 2026-12-14

Provisional tags: Write · Share & Propagate | Confidentiality · Governance.

**Why track it?** It shows that, in a shared Mem0 pool with per-user read gating, the extractor LLM on the write path can retrieve another user's record and reflect its value into a record the writer owns, and that owner-scoping the extractor's context closes this leak.

## MemSurgeon

[One Bad Apple Spoils the Bunch: Tracing and Repairing Stealthily Poisoned Memory in LLM Agents](https://arxiv.org/abs/2612.13381v1)

Sui et al. · arXiv 2026 · Added 2026-12-14

Provisional tags: Store · Forget & Rollback | Integrity · Availability.

**Why track it?** It repairs poisoned agent memory by tracing the copies, fragments, and derived entries that jointly sustain an attack from a single alarm, then choosing the repair with the least benign loss and validating it on held-out queries.

## Memory After Source Revocation

[LLM Memory After Source Revocation: Claim Persistence and Targeted Invalidation in RAG](https://arxiv.org/abs/2612.12564v1)

Xu et al. · arXiv 2026 · Added 2026-12-14

Provisional tags: Write · Store · Forget & Rollback | Integrity · Availability.

**Why track it?** It measures how the LLM memory writer's transformation and choice of model change which claims from a source survive that source's withdrawal, and compares cascade invalidation, detector screening, and regeneration as recovery policies.

## Authorization Is Not Enforcement

[Authorization Is Not Enforcement: Provenance-Guided Value Control for Information Leakage in Multi-User LLM Agents](https://arxiv.org/abs/2612.15113v1)

Wang et al. · arXiv 2026 · Added 2026-12-14

Provisional tags: Execute | Confidentiality · Governance.

**Why track it?** In a shared multi-user context, the authors vary protected history while holding the current request and policy fixed, then test whether gating cached Values reduces disclosure during generation.

## MemCtrl

[MemCtrl: Do users have control over their agent's memory?](https://arxiv.org/abs/2612.16892v1)

Tong et al. · arXiv 2026 · Added 2026-12-14

Provisional tags: Write · Retrieve · Forget & Rollback | Confidentiality · Governance.

**Why track it?** It benchmarks whether memory systems and production chatbots honor users' instructions not to store, to forget, or to temporarily withhold information, and reports that none reliably follows all three.

## Systemic Prompt Injection

[Prompt Injection as a Systemic Vulnerability in LLM-Based Tools: Threat Models, Empirical Analysis, and Mitigation Strategies](https://doi.org/10.1109/SERA69989.2026.11618608)

Tripathi et al. · IEEE/ACIS SERA 2026 ([arXiv](https://arxiv.org/abs/2612.04847v1)) · Added 2026-12-07

Provisional tags: Write · Store | Integrity · Governance.

**Why track it?** In a GPT-4 agent with persistent memory, the authors compare write filtering and provenance tracking against prompt engineering and report lower memory-poisoning success with each of the two controls.

## DriftGuard

[DriftGuard: Online Memory-Drift Detection via Causal Attribution for LLM Agents](https://arxiv.org/abs/2611.25583v1)

Pan et al. · arXiv 2026 · Added 2026-12-01

Provisional tags: Retrieve · Execute | Integrity.

**Why track it?** It proposes an online detector that estimates which retrieved memory would change the agent's action if neutralized, without replaying the trajectory at serving time.

## Epistemic Guard

[Epistemic Guard: Out-of-Process MCP Receipt Proxying, Post-Turn Prose Supervision, and Provenance-Gated Memory for Tool-Using Autonomous Agents](https://arxiv.org/abs/2611.27095v1)

Maxwell · arXiv 2026 · Added 2026-12-01

Provisional tags: Write · Store · Execute | Integrity · Governance.

**Why track it?** It gates durable memory writes by provenance domain and binds tool receipts out of process, so unverified prose cannot enter memory as if it had been executed.

## Detectable Epistemic Attack Layers

[Detectable Epistemic Attack Layers: A Coverage Theorem and Standardized Harness for Conversation-History Integrity](https://arxiv.org/abs/2611.29449v1)

Giovanny et al. · arXiv 2026 · Added 2026-12-01

Provisional tags: Write · Store · Retrieve | Integrity · Governance.

**Why track it?** It separately evaluates provenance verification of stored history and instruction/data channel separation on session history.

## MIMPA

[When Successful Collaboration Becomes an Attack Surface: Insider Memory Poisoning in Multi-Agent Systems](https://arxiv.org/abs/2611.31307v1)

Ahn and Chang · arXiv 2026 · Added 2026-12-01

Provisional tags: Write · Retrieve · Execute · Share & Propagate | Integrity.

**Why track it?** It presents an insider attack that plants a payload in a successful shared-memory collaboration record, then later steers teammates when that record is retrieved.

## Authorization Across Context Compaction

[LLM Agent Authorization Across Context Compaction](https://arxiv.org/abs/2611.32194v1)

Fei et al. · arXiv 2026 · Added 2026-12-01

Provisional tags: Store · Execute | Integrity · Governance.

**Why track it?** It tests authorization attribution before and after session-context compaction; its relevance to cross-session summary reuse is an extension question.

## Memory Descendant Repair

[When Does a Memory Descendant Need Repair? Structural Lineage vs. Stale State in Persistent Agent Memory](https://arxiv.org/abs/2611.35443v1)

Chae et al. · arXiv 2026 · Added 2026-12-01

Provisional tags: Store · Forget & Rollback | Integrity · Governance.

**Why track it?** It measures when structural lineage over-repairs after a source correction, and when a smaller support certificate is enough to fix stale descendants.

## Ask, Forget, Repair

[Ask, Forget, Repair: What Provenance-Gated Agent Memory Costs Across Six Language Models](https://arxiv.org/abs/2611.36401v1)

Motwani · arXiv 2026 · Added 2026-12-01

Provisional tags: Store · Retrieve · Execute · Forget & Rollback | Integrity · Governance · Availability.

**Why track it?** It measures what provenance-gated memory costs across six models, and shows that labels without runtime enforcement leave some models largely unprotected.

## ForgetMeNot

[FORGETMENOT: Auditing Memory Driven Privacy Risks in Commercial AI Agents](https://arxiv.org/abs/2611.29804v1)

Jarin et al. · arXiv 2026 · Added 2026-11-30

Provisional tags: Retrieve · Forget & Rollback | Confidentiality · Governance.

**Why track it?** It brings product-level evidence to a question raised by the survey: what can a user still elicit after using the deletion controls available to them?

**Observed.** Audits disclosure after user-facing deletion in five commercial agents. The authors observed residual disclosure in each product under its tested settings.

**Condition.** Observes product responses after the deletion controls each product offers; what remains in storage needs separate verification. The available controls differ across products.

Source location: §VI-E and Appendix XI.
