# Frontier papers

Candidate papers with provisional tags. Maintainers review the primary source before promotion.

[About this list](README.md)

- [Systemic Prompt Injection](#systemic-prompt-injection) · 2026-12-07
- [DriftGuard](#driftguard) · 2026-12-01
- [Epistemic Guard](#epistemic-guard) · 2026-12-01
- [Detectable Epistemic Attack Layers](#detectable-epistemic-attack-layers) · 2026-12-01
- [MIMPA](#mimpa) · 2026-12-01
- [Authorization Across Context Compaction](#authorization-across-context-compaction) · 2026-12-01
- [Memory Descendant Repair](#memory-descendant-repair) · 2026-12-01
- [Ask, Forget, Repair](#ask-forget-repair) · 2026-12-01
- [ForgetMeNot](#forgetmenot) · 2026-11-30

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
