# Frontier papers

Candidate papers with provisional tags. Maintainers review the primary source before promotion.

[About this list](README.md)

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
