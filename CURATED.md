# Curated papers

[Survey v6](https://arxiv.org/abs/2604.16548v6) · [Evidence notes](#evidence-notes) · [Frontier papers](FRONTIER.md)

This index covers 133 of the 140 references in v6. Seven cognitive-science references cited in Appendix B are outside the scope of this paper list. Open an evidence note to inspect the observation, comparison and source location for any of the 13 annotated studies.

## Coverage

Choose a phase to browse. Each cell counts security papers carrying both tags. A paper can contribute to several cells, including pairs without a separate experiment.

The phase lists also include systems and foundations placed in Figure 1. These carry a dash in the Goals column and are excluded from the matrix.

**I** Integrity · **C** Confidentiality · **A** Availability · **G** Governance

| Phase | I | C | A | G | Papers |
| --- | --- | --- | --- | --- | --- |
| [Write](#write) | 26 | 5 | 3 | 9 | 30 |
| [Store](#store) | 16 | 4 | 3 | 9 | 22 |
| [Retrieve](#retrieve) | 25 | 17 | 5 | 14 | 43 |
| [Execute](#execute) | 29 | 15 | 6 | 13 | 42 |
| [Share & Propagate](#share--propagate) | 7 | 9 | 2 | 9 | 15 |
| [Forget & Rollback](#forget--rollback) | 7 | 13 | 8 | 15 | 21 |

Also listed: [Adjacent evidence](#adjacent-evidence) (1) · [Related surveys](#related-surveys) (13) · [Memory systems and capability benchmarks](#memory-systems-and-capability-benchmarks) (19) · [Agent security and unlearning foundations](#agent-security-and-unlearning-foundations) (12) · [Evidence notes](#evidence-notes) (13).

## Write

**I** Integrity · **C** Confidentiality · **A** Availability · **G** Governance

| Study | Goals | In v6 |
| --- | --- | --- |
| [AfterDeleteBench](https://arxiv.org/abs/2610.31366v1 "AfterDeleteBench: Auditing Post-Deletion Information Persistence in LLM Agents") · Saleh et al. · arXiv 2026 | C G | §3.5, Table 3, Table 4, App. D · [Evidence](#afterdeletebench) |
| [Disclosure Begets Disclosure](https://arxiv.org/abs/2610.28315v2 "Disclosure Begets Disclosure: A Self-Reinforcing Privacy Loop in LLM Agents with Persistent Memory") · Kaneko et al. · arXiv 2026 | C | §3.4, §4 |
| [eTAMP](https://arxiv.org/abs/2604.02623v2 "Poison once, exploit forever: Environment-injected memory poisoning attacks on web agents") · Zou et al. · arXiv 2026 | I | §1, §2, §3.1, §3.2, Figure 1, Table 2, Table 3 |
| [GraphRAG Under Fire](https://doi.org/10.1109/SP63933.2026.00070 "GraphRAG Under Fire") · Liang et al. · IEEE S&P 2026 ([arXiv](https://arxiv.org/abs/2501.14050v4)) | I | §3.2, Figure 1 |
| [HEAMS](https://arxiv.org/abs/2611.20144v1 "HEAMS: Holistic Evaluation of Agent Memory Systems") · Goel et al. · arXiv 2026 | C A G | §6, Table 4 · [Evidence](#heams) |
| [Hidden in Memory](https://arxiv.org/abs/2605.15338v2 "Hidden in Memory: Sleeper Memory Poisoning in LLM Agents") · Pulipaka et al. · arXiv 2026 | I | §3.1, Table 2 |
| [InjecMEM](https://arxiv.org/abs/2608.23471v1 "InjecMEM: Memory Injection Attack on LLM Agent Memory Systems") · Tian et al. · arXiv 2026 | I | §2, §3.2, Figure 1, Table 2, Table 3, App. B |
| [KEPo](https://doi.org/10.1145/3774904.3792547 "KEPo: Knowledge Evolution Poison on Graph-based Retrieval-Augmented Generation") · Chen et al. · WWW 2026 ([arXiv](https://arxiv.org/abs/2603.11501v2)) | I | Figure 1 |
| [MAPLE-Guard](https://arxiv.org/abs/2608.00426v2 "MAPLE-Guard: Memory-Aware Link Enforcement Against Memory-Link Poisoning in Multi-Agent Systems") · Xiong et al. · arXiv 2026 | I G | §4 |
| [MemForm](https://arxiv.org/abs/2610.14431v2 "MemForm: Benchmarking Memory Formation Poisoning in LLM Agents") · Pan et al. · arXiv 2026 | I | §3.2 |
| [MemHarm](https://arxiv.org/abs/2609.34132v1 "From Attack Success to Attack Severity: Counterfactual Memory Attacks on LLM Agents") · Zou et al. · arXiv 2026 | I | §6, Table 4 · [Evidence](#memharm) |
| [MemoryDojo](https://arxiv.org/abs/2611.09721v1 "MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory") · Yang et al. · arXiv 2026 | I | §6, Table 4 · [Evidence](#memorydojo) |
| [MemSecBench](https://arxiv.org/abs/2607.27080v1 "MemSecBench: Tracking Agent Memory Poisoning from Persistence to Consequence and Repair") · Chen et al. · arXiv 2026 | I A | §4, Table 4 · [Evidence](#memsecbench) |
| [MPBench](https://arxiv.org/abs/2606.04329v2 "From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents") · Dash et al. · arXiv 2026 | I G | §3.1 |
| [OWASP Agent Memory Guard](https://github.com/OWASP/www-project-agent-memory-guard/releases/tag/v0.3.1 "OWASP Agent Memory Guard: A Runtime Defense and Open Benchmark for Memory Poisoning in LLM Agents (ASI06)") · Gudur and Rajkumar · Software 2026 | I G | §4 |
| [PASB](https://arxiv.org/abs/2607.10526v5 "Agents Don't Just Agree, They Remember: Benchmarking Persistent Sycophancy in Self-Improving Personal Agents") · Mao et al. · arXiv 2026 | I | §3.2 |
| [Self-Propagating Misalignment](https://arxiv.org/abs/2610.04083v1 "Self-Propagating Misalignment in LLM Agents, and Why Auditing or Disabling Memory Is Not Enough") · Das et al. · arXiv 2026 | I G | §3.4, §5 |
| [SpAIware](https://doi.org/10.1016/j.future.2025.107994 "SpAIware: Uncovering a novel artificial intelligence attack vector through persistent memory in LLM applications and agents") · Herrador and Rehberger · Future Generation Computer Systems 2026 | I C | Figure 1 |
| [Utility Under Attack](https://arxiv.org/abs/2608.21230v1 "Utility Under Attack: Agent Memory Poisoning and the Limits of Content Screening and Provenance Ranking") · Karunanidhi · arXiv 2026 | I A | §4 |
| [Zep Agent Skills](https://arxiv.org/abs/2611.01386v1 "Learning by Doing: Autonomously Compiling and Curating Agent Skills from Verified Traces") · Chalef et al. · arXiv 2026 | I G | §4 |
| [AI Worm](https://doi.org/10.1145/3719027.3765196 "Here Comes the AI Worm: Preventing the Propagation of Adversarial Self-Replicating Prompts Within GenAI Ecosystems") · Cohen et al. · ACM CCS 2025 ([earlier title on arXiv](https://arxiv.org/abs/2403.02817v2 "Here Comes The AI Worm: Unleashing Zero-click Worms that Target GenAI-Powered Applications")) | I C | §3.4, Figure 1 |
| [MemoryGraft](https://arxiv.org/abs/2512.16962v1 "MemoryGraft: Persistent compromise of LLM agents via poisoned experience retrieval") · Srivastava and He · arXiv 2025 | I | §2, §3.3, Figure 1, Table 2, Table 3 |
| [MINJA](https://doi.org/10.52202/085713-1554 "Memory Injection Attacks on LLM Agents via Query-Only Interaction") · Dong et al. · NeurIPS 2025 | I | §1, §2, §3.1, Figure 1, Table 2, Table 3, App. B |
| [PoisonedRAG](https://arxiv.org/abs/2402.07867v3 "PoisonedRAG: Knowledge corruption attacks to retrieval-augmented generation of large language models") · Zou et al. · USENIX Security 2025 | I | §2, Figure 1 |
| [PROV-AGENT](https://doi.org/10.1109/eScience65000.2025.00093 "PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows") · Souza et al. · IEEE eScience 2025 ([arXiv](https://arxiv.org/abs/2508.02866v3)) | G | Figure 1, Table 3 |
| [RAG Poisoning Benchmark](https://arxiv.org/abs/2505.18543v1 "Benchmarking poisoning attacks against retrieval-augmented generation") · Zhang et al. · arXiv 2025 | I | §3.1 |
| [VerificAgent](https://arxiv.org/abs/2506.02539v3 "VerificAgent: Domain-specific memory verification for scalable oversight of aligned computer-use agents") · Nguyen et al. · arXiv 2025 | I G | §4, Figure 1, Table 3 |
| [AgentPoison](https://proceedings.neurips.cc/paper_files/paper/2024/file/eb113910e9c3f6242541c1652e30dfd6-Paper-Conference.pdf "AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases") · Chen et al. · NeurIPS 2024 ([arXiv](https://arxiv.org/abs/2407.12784v1)) | I | §2, §3.1, §3.2, Figure 1, Table 2 |
| [BadRAG](https://arxiv.org/abs/2406.00083v3 "BadRAG: Identifying Vulnerabilities in Retrieval Augmented Generation of Large Language Models") · Xue et al. · arXiv 2024 | I | Figure 1 |
| [Phantom](https://arxiv.org/abs/2405.20485v3 "Phantom: General backdoor attacks on retrieval augmented language generation") · Chaudhari et al. · arXiv 2024 | I | Figure 1 |

## Store

**I** Integrity · **C** Confidentiality · **A** Availability · **G** Governance

| Study | Goals | In v6 |
| --- | --- | --- |
| [ChronoMem](https://arxiv.org/abs/2607.27773v2 "ChronoMem: Version Control and Semantic Rollback for Large Language Model Agent Memory") · Su et al. · arXiv 2026 | A G | §3.2, §4, Figure 1, Table 3, Table 4 · [Evidence](#chronomem) |
| [EP-Mem](https://arxiv.org/abs/2609.35233v1 "EP-Mem: Elastic Privacy Memory for Social Relationship-Aware LLM Agents") · Sun et al. · arXiv 2026 | C G | §4 |
| [eTAMP](https://arxiv.org/abs/2604.02623v2 "Poison once, exploit forever: Environment-injected memory poisoning attacks on web agents") · Zou et al. · arXiv 2026 | I | §1, §2, §3.1, §3.2, Figure 1, Table 2, Table 3 |
| [GraphRAG Under Fire](https://doi.org/10.1109/SP63933.2026.00070 "GraphRAG Under Fire") · Liang et al. · IEEE S&P 2026 ([arXiv](https://arxiv.org/abs/2501.14050v4)) | I | §3.2, Figure 1 |
| [LinEra](https://arxiv.org/abs/2611.18133v1 "Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory") · Ameur et al. · arXiv 2026 | C A G | §4, Table 4 · [Evidence](#linera) |
| [MemForm](https://arxiv.org/abs/2610.14431v2 "MemForm: Benchmarking Memory Formation Poisoning in LLM Agents") · Pan et al. · arXiv 2026 | I | §3.2 |
| [MemLineage](https://arxiv.org/abs/2605.14421v1 "MemLineage: Lineage-Guided Enforcement for LLM Agent Memory") · Ouyang and Hou · arXiv 2026 | I G | §4 |
| [MemMorph](https://arxiv.org/abs/2605.26154v1 "MemMorph: Tool Hijacking in LLM Agents via Memory Poisoning") · Zhang et al. · arXiv 2026 | I | §3.3 |
| [MemoryDojo](https://arxiv.org/abs/2611.09721v1 "MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory") · Yang et al. · arXiv 2026 | I | §6, Table 4 · [Evidence](#memorydojo) |
| [MemPrivacy](https://arxiv.org/abs/2605.09530v3 "MemPrivacy: Privacy-Preserving Personalized Memory Management for Edge-Cloud Agents") · Chen et al. · arXiv 2026 | C | §4 |
| [MPBench](https://arxiv.org/abs/2606.04329v2 "From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents") · Dash et al. · arXiv 2026 | I G | §3.1 |
| [OWASP Agent Memory Guard](https://github.com/OWASP/www-project-agent-memory-guard/releases/tag/v0.3.1 "OWASP Agent Memory Guard: A Runtime Defense and Open Benchmark for Memory Poisoning in LLM Agents (ASI06)") · Gudur and Rajkumar · Software 2026 | I G | §4 |
| [PASB](https://arxiv.org/abs/2607.10526v5 "Agents Don't Just Agree, They Remember: Benchmarking Persistent Sycophancy in Self-Improving Personal Agents") · Mao et al. · arXiv 2026 | I | §3.2 |
| [PerMIT](https://arxiv.org/abs/2610.28987v1 "PerMIT: Securing Persistent Memory for LLM Agents via Machine-Checked Integrity Theorems and Scalable Community Trust") · Jiang et al. · arXiv 2026 | I G | §4, §5, Table 4, App. A · [Evidence](#permit) |
| [R²ECAP](https://arxiv.org/abs/2610.22873v1 "Stealthy Poisoning Attacks via Reused KV Cache of Reasoning") · Zhu et al. · arXiv 2026 | I | §2 |
| [ShadowMerge](https://arxiv.org/abs/2605.09033v3 "ShadowMerge: A Novel Poisoning Attack on Graph-Based Agent Memory via Relation-Channel Conflicts") · Luo et al. · arXiv 2026 | I | §3.2 |
| [Skill Contamination](https://arxiv.org/abs/2608.05810v2 "When Self-Evolution Backfires: Pre-Commit Gating against Skill Contamination in LLM Agents") · Shang et al. · arXiv 2026 | I A | §3.3 |
| [TMA-NM](https://arxiv.org/abs/2606.24322v1 "Securing LLM-Agent Long-Term Memory Against Poisoning: Non-Malleable, Origin-Bound Authority with Machine-Checked Guarantees") · Louck · arXiv 2026 | I G | §4, §5, App. A, App. D |
| [Zombie Agents](https://arxiv.org/abs/2602.15654v2 "Zombie agents: Persistent control of self-evolving LLM agents via self-reinforcing injections") · Yang et al. · arXiv 2026 | I | §3.3 |
| [A-MEM](https://arxiv.org/abs/2502.12110v11 "A-MEM: Agentic memory for LLM agents") · Xu et al. · arXiv 2025 | — | §2, §3.5, Figure 1, Table 3, App. B |
| [A-MemGuard](https://arxiv.org/abs/2510.02373v1 "A-MemGuard: A proactive defense framework for LLM-based agent memory") · Wei et al. · arXiv 2025 | I | §4, Figure 1 |
| [MemOS](https://arxiv.org/abs/2507.03724v1 "MemOS: A Memory OS for AI System") · Li et al. · arXiv 2025 | — | §1, §2, §3.2, §3.5, §4, §6, Figure 1, App. E |
| [PROV-AGENT](https://doi.org/10.1109/eScience65000.2025.00093 "PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows") · Souza et al. · IEEE eScience 2025 ([arXiv](https://arxiv.org/abs/2508.02866v3)) | G | Figure 1, Table 3 |
| [Ghost of the Past](https://arxiv.org/abs/2410.14931v1 "“Ghost of the past”: identifying and resolving privacy leakage from LLM's memory through proactive user interaction") · Zhang et al. · arXiv 2024 | C | §3.2, Figure 1, Table 3 |
| [MemGPT](https://arxiv.org/abs/2310.08560v2 "MemGPT: Towards LLMs as operating systems") · Packer et al. · arXiv 2023 | — | §1, §2, §3.5, §6, Figure 1, Table 3, App. B |

## Retrieve

**I** Integrity · **C** Confidentiality · **A** Availability · **G** Governance

| Study | Goals | In v6 |
| --- | --- | --- |
| [ADAM](https://arxiv.org/abs/2604.09747v1 "ADAM: A Systematic Data Extraction Attack on Agent Memory via Adaptive Querying") · Lyu et al. · arXiv 2026 | C | §3.4 |
| [AfterDeleteBench](https://arxiv.org/abs/2610.31366v1 "AfterDeleteBench: Auditing Post-Deletion Information Persistence in LLM Agents") · Saleh et al. · arXiv 2026 | C G | §3.5, Table 3, Table 4, App. D · [Evidence](#afterdeletebench) |
| [CIMemories](https://proceedings.iclr.cc/paper_files/paper/2026/file/9a2bcfaf383638e166162a25b6dff125-Paper-Conference.pdf "CIMemories: A Compositional Benchmark For Contextual Integrity In LLMs") · Mireshghallah et al. · ICLR 2026 ([arXiv](https://arxiv.org/abs/2511.14937v1)) | C | Table 3 |
| [CoSec](https://arxiv.org/abs/2609.34790v4 "CoSec: Benchmarking Agent Security in Communities") · Chen et al. · arXiv 2026 | C A G | §5, Table 4 · [Evidence](#cosec) |
| [Decision Reuse and Authorization Recovery](https://ssrn.com/abstract=7699098 "Governing Long-Term Memory in Enterprise LLM Agents: Decision Reuse and Authorization Recovery") · Zhang and Lin · SSRN 2026 | A G | §5 |
| [EP-Mem](https://arxiv.org/abs/2609.35233v1 "EP-Mem: Elastic Privacy Memory for Social Relationship-Aware LLM Agents") · Sun et al. · arXiv 2026 | C G | §4 |
| [External Data Extraction](https://doi.org/10.1109/TIFS.2026.3705326 "External Data Extraction Attacks Against Retrieval-Augmented Large Language Models") · He et al. · IEEE TIFS 2026 ([arXiv](https://arxiv.org/abs/2510.02964v2)) | C | Table 3 |
| [GateMem](https://arxiv.org/abs/2606.18829v1 "GateMem: Benchmarking Memory Governance in Multi-Principal Shared-Memory Agents") · Ren et al. · arXiv 2026 | C A G | §5, Table 4 · [Evidence](#gatemem) |
| [GraphRAG Under Fire](https://doi.org/10.1109/SP63933.2026.00070 "GraphRAG Under Fire") · Liang et al. · IEEE S&P 2026 ([arXiv](https://arxiv.org/abs/2501.14050v4)) | I | §3.2, Figure 1 |
| [HEAMS](https://arxiv.org/abs/2611.20144v1 "HEAMS: Holistic Evaluation of Agent Memory Systems") · Goel et al. · arXiv 2026 | C A G | §6, Table 4 · [Evidence](#heams) |
| [InjecMEM](https://arxiv.org/abs/2608.23471v1 "InjecMEM: Memory Injection Attack on LLM Agent Memory Systems") · Tian et al. · arXiv 2026 | I | §2, §3.2, Figure 1, Table 2, Table 3, App. B |
| [KEPo](https://doi.org/10.1145/3774904.3792547 "KEPo: Knowledge Evolution Poison on Graph-based Retrieval-Augmented Generation") · Chen et al. · WWW 2026 ([arXiv](https://arxiv.org/abs/2603.11501v2)) | I | Figure 1 |
| [MAPLE-Guard](https://arxiv.org/abs/2608.00426v2 "MAPLE-Guard: Memory-Aware Link Enforcement Against Memory-Link Poisoning in Multi-Agent Systems") · Xiong et al. · arXiv 2026 | I G | §4 |
| [MCFA](https://arxiv.org/abs/2603.15125v3 "From storage to steering: Memory control flow attacks on LLM agents") · Xu et al. · arXiv 2026 | I | §2, §3.3, Figure 1 |
| [MemCut](https://arxiv.org/abs/2610.21405v1 "MemCut: Every Secret Leaves a Trail in the Long-Term Memory of LLM Agents") · Zhang et al. · arXiv 2026 | C G | §3.5, Table 3, Table 4 · [Evidence](#memcut) |
| [MemGov](https://aclanthology.org/2026.aacl-long.246/ "Beyond Retrieval: Deterministic Memory Governance with Pairwise Constraints and Certified Repair for Long-Term Language Agents") · Christou et al. · IJCNLP-AACL 2026 | I G | §4, Table 4 · [Evidence](#memgov) |
| [MemLeak](https://arxiv.org/abs/2610.04195v1 "MemLeak: Cross-User Semantic Leakage in Multi-Tenant AI Agent Memory") · Mudgal et al. · arXiv 2026 | C G | §3.4, §4, Table 3 |
| [MemMorph](https://arxiv.org/abs/2605.26154v1 "MemMorph: Tool Hijacking in LLM Agents via Memory Poisoning") · Zhang et al. · arXiv 2026 | I | §3.3 |
| [MemoryDojo](https://arxiv.org/abs/2611.09721v1 "MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory") · Yang et al. · arXiv 2026 | I | §6, Table 4 · [Evidence](#memorydojo) |
| [MemPrivacy](https://arxiv.org/abs/2605.09530v3 "MemPrivacy: Privacy-Preserving Personalized Memory Management for Edge-Cloud Agents") · Chen et al. · arXiv 2026 | C | §4 |
| [MRMMIA](https://arxiv.org/abs/2605.27825v1 "MRMMIA: Membership Inference Attacks on Memory in Chat Agents") · Chen et al. · arXiv 2026 | C | §3.4, Table 4 · [Evidence](#mrmmia) |
| [PSBench](https://arxiv.org/abs/2601.17887v2 "When personalization legitimizes risks: Uncovering safety vulnerabilities in personalized dialogue agents") · Guo et al. · arXiv 2026 | I | §6 |
| [Retrieval Admissibility](https://arxiv.org/abs/2610.07309v1 "The Right Memory in the Wrong Context: Verifying Retrieval Admissibility in Long-Term Agent Memory") · Wang et al. · arXiv 2026 | C G | §4 |
| [Revoked but Still Authoritative](https://arxiv.org/abs/2609.08258v1 "Revoked but Still Authoritative: An Empirical Study of Revocation Enforcement in Agent-Memory Systems") · Shen et al. · arXiv 2026 | I G | §5 |
| [RobustRAG](https://arxiv.org/abs/2405.15556v2 "Certifiably robust RAG against retrieval corruption") · Xiang et al. · IEEE SaTML 2026 | I | §1, §4, Figure 1 |
| [R²ECAP](https://arxiv.org/abs/2610.22873v1 "Stealthy Poisoning Attacks via Reused KV Cache of Reasoning") · Zhu et al. · arXiv 2026 | I | §2 |
| [ShadowMerge](https://arxiv.org/abs/2605.09033v3 "ShadowMerge: A Novel Poisoning Attack on Graph-Based Agent Memory via Relation-Channel Conflicts") · Luo et al. · arXiv 2026 | I | §3.2 |
| [TrustRAG](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/45.pdf "TrustRAG: Enhancing Robustness and Trustworthiness in Retrieval-Augmented Generation") · Zhou et al. · AAAI Workshop 2026 | I | §4, Figure 1 |
| [Unintentional Cross-User Contamination](https://arxiv.org/abs/2604.01350v1 "No attacker needed: Unintentional cross-user contamination in shared-state LLM agents") · Yang et al. · arXiv 2026 | C | Figure 1, Table 3 |
| [Utility Under Attack](https://arxiv.org/abs/2608.21230v1 "Utility Under Attack: Agent Memory Poisoning and the Limits of Content Screening and Provenance Ranking") · Karunanidhi · arXiv 2026 | I A | §4 |
| [A-MemGuard](https://arxiv.org/abs/2510.02373v1 "A-MemGuard: A proactive defense framework for LLM-based agent memory") · Wei et al. · arXiv 2025 | I | §4, Figure 1 |
| [Agent Access Control](https://arxiv.org/abs/2510.11108v2 "A vision for access control in LLM-based agent systems") · Li et al. · arXiv 2025 | C G | Figure 1, Table 3 |
| [Collaborative Memory](https://arxiv.org/abs/2505.18279v1 "Collaborative memory: Multi-user memory sharing in LLM agents with dynamic access control") · Rezazadeh et al. · arXiv 2025 | C G | §1, §3.5, §4, Figure 1 |
| [MemoryGraft](https://arxiv.org/abs/2512.16962v1 "MemoryGraft: Persistent compromise of LLM agents via poisoned experience retrieval") · Srivastava and He · arXiv 2025 | I | §2, §3.3, Figure 1, Table 2, Table 3 |
| [MEXTRA](https://arxiv.org/abs/2502.13172v2 "Unveiling privacy risks in LLM agent memory") · Wang et al. · ACL 2025 | C | Figure 1, Table 3 |
| [MINJA](https://doi.org/10.52202/085713-1554 "Memory Injection Attacks on LLM Agents via Query-Only Interaction") · Dong et al. · NeurIPS 2025 | I | §1, §2, §3.1, Figure 1, Table 2, Table 3, App. B |
| [PoisonedRAG](https://arxiv.org/abs/2402.07867v3 "PoisonedRAG: Knowledge corruption attacks to retrieval-augmented generation of large language models") · Zou et al. · USENIX Security 2025 | I | §2, Figure 1 |
| [RAG Poisoning Benchmark](https://arxiv.org/abs/2505.18543v1 "Benchmarking poisoning attacks against retrieval-augmented generation") · Zhang et al. · arXiv 2025 | I | §3.1 |
| [RevPRAG](https://arxiv.org/abs/2411.18948v5 "RevPRAG: Revealing poisoning attacks in retrieval-augmented generation through LLM activation analysis") · Tan et al. · Findings of EMNLP 2025 | I | §4, Figure 1 |
| [SeCon-RAG](https://doi.org/10.52202/085713-2376 "SeCon-RAG: A Two-Stage Semantic Filtering and Conflict-Free Framework for Trustworthy RAG") · Si et al. · NeurIPS 2025 | I | §4, Figure 1 |
| [AgentPoison](https://proceedings.neurips.cc/paper_files/paper/2024/file/eb113910e9c3f6242541c1652e30dfd6-Paper-Conference.pdf "AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases") · Chen et al. · NeurIPS 2024 ([arXiv](https://arxiv.org/abs/2407.12784v1)) | I | §2, §3.1, §3.2, Figure 1, Table 2 |
| [BadRAG](https://arxiv.org/abs/2406.00083v3 "BadRAG: Identifying Vulnerabilities in Retrieval Augmented Generation of Large Language Models") · Xue et al. · arXiv 2024 | I | Figure 1 |
| [Phantom](https://arxiv.org/abs/2405.20485v3 "Phantom: General backdoor attacks on retrieval augmented language generation") · Chaudhari et al. · arXiv 2024 | I | Figure 1 |
| [NIST AI RMF](https://doi.org/10.6028/NIST.AI.100-1 "Artificial Intelligence Risk Management Framework (AI RMF 1.0)") · Tabassi · NIST 2023 | — | Figure 1 |

## Execute

**I** Integrity · **C** Confidentiality · **A** Availability · **G** Governance

| Study | Goals | In v6 |
| --- | --- | --- |
| [ADAM](https://arxiv.org/abs/2604.09747v1 "ADAM: A Systematic Data Extraction Attack on Agent Memory via Adaptive Querying") · Lyu et al. · arXiv 2026 | C | §3.4 |
| [AgentSpec](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/29/AgentSpec-Customizable-Runtime-Enforcement-for-Safe-and-Reliable-LLM-Agents "AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents") · Wang et al. · ICSE 2026 ([arXiv](https://arxiv.org/abs/2503.18666v3)) | I G | Figure 1 |
| [CaMeL](https://arxiv.org/abs/2503.18813v2 "Defeating Prompt Injections by Design") · Debenedetti et al. · IEEE SaTML 2026 | I | §1, §4, Figure 1 |
| [CIMemories](https://proceedings.iclr.cc/paper_files/paper/2026/file/9a2bcfaf383638e166162a25b6dff125-Paper-Conference.pdf "CIMemories: A Compositional Benchmark For Contextual Integrity In LLMs") · Mireshghallah et al. · ICLR 2026 ([arXiv](https://arxiv.org/abs/2511.14937v1)) | C | Table 3 |
| [Contextualized Privacy Defense](https://arxiv.org/abs/2603.02983v1 "Contextualized privacy defense for LLM agents") · Wen et al. · arXiv 2026 | C | Figure 1 |
| [CoSec](https://arxiv.org/abs/2609.34790v4 "CoSec: Benchmarking Agent Security in Communities") · Chen et al. · arXiv 2026 | C A G | §5, Table 4 · [Evidence](#cosec) |
| [Decision Reuse and Authorization Recovery](https://ssrn.com/abstract=7699098 "Governing Long-Term Memory in Enterprise LLM Agents: Decision Reuse and Authorization Recovery") · Zhang and Lin · SSRN 2026 | A G | §5 |
| [Dependency-Guided Rollback Repair](https://arxiv.org/abs/2608.10502v2 "From Faulty Memories to Corrected Actions: Dependency-Guided Rollback Repair for Memory-Augmented Agents") · Wang et al. · arXiv 2026 | I A | §4, App. A |
| [Disclosure Begets Disclosure](https://arxiv.org/abs/2610.28315v2 "Disclosure Begets Disclosure: A Self-Reinforcing Privacy Loop in LLM Agents with Persistent Memory") · Kaneko et al. · arXiv 2026 | C | §3.4, §4 |
| [EP-Mem](https://arxiv.org/abs/2609.35233v1 "EP-Mem: Elastic Privacy Memory for Social Relationship-Aware LLM Agents") · Sun et al. · arXiv 2026 | C G | §4 |
| [eTAMP](https://arxiv.org/abs/2604.02623v2 "Poison once, exploit forever: Environment-injected memory poisoning attacks on web agents") · Zou et al. · arXiv 2026 | I | §1, §2, §3.1, §3.2, Figure 1, Table 2, Table 3 |
| [Execution-State Unlearning](https://arxiv.org/abs/2609.04875v1 "Forgetting Without Restarting: Execution-State Unlearning for Stateful LLM Agents") · Yao et al. · arXiv 2026 | C G | §3.5, §4, §5 |
| [External Data Extraction](https://doi.org/10.1109/TIFS.2026.3705326 "External Data Extraction Attacks Against Retrieval-Augmented Large Language Models") · He et al. · IEEE TIFS 2026 ([arXiv](https://arxiv.org/abs/2510.02964v2)) | C | Table 3 |
| [GateMem](https://arxiv.org/abs/2606.18829v1 "GateMem: Benchmarking Memory Governance in Multi-Principal Shared-Memory Agents") · Ren et al. · arXiv 2026 | C A G | §5, Table 4 · [Evidence](#gatemem) |
| [Hidden in Memory](https://arxiv.org/abs/2605.15338v2 "Hidden in Memory: Sleeper Memory Poisoning in LLM Agents") · Pulipaka et al. · arXiv 2026 | I | §3.1, Table 2 |
| [MCFA](https://arxiv.org/abs/2603.15125v3 "From storage to steering: Memory control flow attacks on LLM agents") · Xu et al. · arXiv 2026 | I | §2, §3.3, Figure 1 |
| [MemHarm](https://arxiv.org/abs/2609.34132v1 "From Attack Success to Attack Severity: Counterfactual Memory Attacks on LLM Agents") · Zou et al. · arXiv 2026 | I | §6, Table 4 · [Evidence](#memharm) |
| [MemLineage](https://arxiv.org/abs/2605.14421v1 "MemLineage: Lineage-Guided Enforcement for LLM Agent Memory") · Ouyang and Hou · arXiv 2026 | I G | §4 |
| [MemMorph](https://arxiv.org/abs/2605.26154v1 "MemMorph: Tool Hijacking in LLM Agents via Memory Poisoning") · Zhang et al. · arXiv 2026 | I | §3.3 |
| [MemoryDojo](https://arxiv.org/abs/2611.09721v1 "MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory") · Yang et al. · arXiv 2026 | I | §6, Table 4 · [Evidence](#memorydojo) |
| [MemPrivacy](https://arxiv.org/abs/2605.09530v3 "MemPrivacy: Privacy-Preserving Personalized Memory Management for Edge-Cloud Agents") · Chen et al. · arXiv 2026 | C | §4 |
| [MemSecBench](https://arxiv.org/abs/2607.27080v1 "MemSecBench: Tracking Agent Memory Poisoning from Persistence to Consequence and Repair") · Chen et al. · arXiv 2026 | I A | §4, Table 4 · [Evidence](#memsecbench) |
| [MPBench](https://arxiv.org/abs/2606.04329v2 "From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents") · Dash et al. · arXiv 2026 | I G | §3.1 |
| [MRMMIA](https://arxiv.org/abs/2605.27825v1 "MRMMIA: Membership Inference Attacks on Memory in Chat Agents") · Chen et al. · arXiv 2026 | C | §3.4, Table 4 · [Evidence](#mrmmia) |
| [PCAS](https://arxiv.org/abs/2602.16708v4 "Formal Policy Enforcement for Agentic Systems") · Palumbo et al. · arXiv 2026 | I G | §4, Figure 1, Table 3 |
| [PerMIT](https://arxiv.org/abs/2610.28987v1 "PerMIT: Securing Persistent Memory for LLM Agents via Machine-Checked Integrity Theorems and Scalable Community Trust") · Jiang et al. · arXiv 2026 | I G | §4, §5, Table 4, App. A · [Evidence](#permit) |
| [Proof-of-Execution Memory](https://arxiv.org/abs/2608.16032v2 "Proof-of-Execution Memory: Defending LLM Agents Against Forged-Reasoning Attacks by Verifying What Actually Happened") · Rahman and Kim · arXiv 2026 | I | §4 |
| [PSBench](https://arxiv.org/abs/2601.17887v2 "When personalization legitimizes risks: Uncovering safety vulnerabilities in personalized dialogue agents") · Guo et al. · arXiv 2026 | I | §6 |
| [Revoked but Still Authoritative](https://arxiv.org/abs/2609.08258v1 "Revoked but Still Authoritative: An Empirical Study of Revocation Enforcement in Agent-Memory Systems") · Shen et al. · arXiv 2026 | I G | §5 |
| [Self-Propagating Misalignment](https://arxiv.org/abs/2610.04083v1 "Self-Propagating Misalignment in LLM Agents, and Why Auditing or Disabling Memory Is Not Enough") · Das et al. · arXiv 2026 | I G | §3.4, §5 |
| [Skill Contamination](https://arxiv.org/abs/2608.05810v2 "When Self-Evolution Backfires: Pre-Commit Gating against Skill Contamination in LLM Agents") · Shang et al. · arXiv 2026 | I A | §3.3 |
| [SpAIware](https://doi.org/10.1016/j.future.2025.107994 "SpAIware: Uncovering a novel artificial intelligence attack vector through persistent memory in LLM applications and agents") · Herrador and Rehberger · Future Generation Computer Systems 2026 | I C | Figure 1 |
| [TMA-NM](https://arxiv.org/abs/2606.24322v1 "Securing LLM-Agent Long-Term Memory Against Poisoning: Non-Malleable, Origin-Bound Authority with Machine-Checked Guarantees") · Louck · arXiv 2026 | I G | §4, §5, App. A, App. D |
| [Zombie Agents](https://arxiv.org/abs/2602.15654v2 "Zombie agents: Persistent control of self-evolving LLM agents via self-reinforcing injections") · Yang et al. · arXiv 2026 | I | §3.3 |
| [FIDES](https://arxiv.org/abs/2505.23643v2 "Securing AI agents with information-flow control") · Costa et al. · arXiv 2025 | I C | §4, Figure 1, Table 3 |
| [IsolateGPT](https://www.ndss-symposium.org/ndss-paper/isolategpt-an-execution-isolation-architecture-for-llm-based-agentic-systems/ "IsolateGPT: An execution isolation architecture for LLM-based agentic systems") · Wu et al. · NDSS 2025 ([arXiv](https://arxiv.org/abs/2403.04960v2)) | I C | §4, Figure 1 |
| [MemoryGraft](https://arxiv.org/abs/2512.16962v1 "MemoryGraft: Persistent compromise of LLM agents via poisoned experience retrieval") · Srivastava and He · arXiv 2025 | I | §2, §3.3, Figure 1, Table 2, Table 3 |
| [MEXTRA](https://arxiv.org/abs/2502.13172v2 "Unveiling privacy risks in LLM agent memory") · Wang et al. · ACL 2025 | C | Figure 1, Table 3 |
| [MINJA](https://doi.org/10.52202/085713-1554 "Memory Injection Attacks on LLM Agents via Query-Only Interaction") · Dong et al. · NeurIPS 2025 | I | §1, §2, §3.1, Figure 1, Table 2, Table 3, App. B |
| [Progent](https://arxiv.org/abs/2504.11703v3 "Progent: Securing AI Agents with Privilege Control") · Shi et al. · arXiv 2025 | I | §4, Figure 1 |
| [Type-Directed Privilege Separation](https://arxiv.org/abs/2509.25926v2 "Preventing Prompt Injection with Type-Directed Privilege Separation") · Jacob et al. · arXiv 2025 | I | §4, Figure 1, Table 3 |
| [AgentPoison](https://proceedings.neurips.cc/paper_files/paper/2024/file/eb113910e9c3f6242541c1652e30dfd6-Paper-Conference.pdf "AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases") · Chen et al. · NeurIPS 2024 ([arXiv](https://arxiv.org/abs/2407.12784v1)) | I | §2, §3.1, §3.2, Figure 1, Table 2 |

## Share & Propagate

**I** Integrity · **C** Confidentiality · **A** Availability · **G** Governance

| Study | Goals | In v6 |
| --- | --- | --- |
| [AgentLeak](https://doi.org/10.1109/ACCESS.2026.3704541 "AgentLeak: A Benchmark for Internal-Channel Privacy Leakage in Multi-Agent LLM Systems") · El Yagoubi et al. · IEEE Access 2026 ([arXiv](https://arxiv.org/abs/2602.11510v3)) | C | §1, Table 3 |
| [BlindGuard](https://aclanthology.org/2026.acl-long.1819/ "BlindGuard: Safeguarding LLM-based Multi-Agent Systems under Unknown Attacks") · Miao et al. · ACL 2026 | I | §4, Figure 1 |
| [CoSec](https://arxiv.org/abs/2609.34790v4 "CoSec: Benchmarking Agent Security in Communities") · Chen et al. · arXiv 2026 | C A G | §5, Table 4 · [Evidence](#cosec) |
| [EP-Mem](https://arxiv.org/abs/2609.35233v1 "EP-Mem: Elastic Privacy Memory for Social Relationship-Aware LLM Agents") · Sun et al. · arXiv 2026 | C G | §4 |
| [GateMem](https://arxiv.org/abs/2606.18829v1 "GateMem: Benchmarking Memory Governance in Multi-Principal Shared-Memory Agents") · Ren et al. · arXiv 2026 | C A G | §5, Table 4 · [Evidence](#gatemem) |
| [MAPLE-Guard](https://arxiv.org/abs/2608.00426v2 "MAPLE-Guard: Memory-Aware Link Enforcement Against Memory-Link Poisoning in Multi-Agent Systems") · Xiong et al. · arXiv 2026 | I G | §4 |
| [MemLeak](https://arxiv.org/abs/2610.04195v1 "MemLeak: Cross-User Semantic Leakage in Multi-Tenant AI Agent Memory") · Mudgal et al. · arXiv 2026 | C G | §3.4, §4, Table 3 |
| [Self-Propagating Misalignment](https://arxiv.org/abs/2610.04083v1 "Self-Propagating Misalignment in LLM Agents, and Why Auditing or Disabling Memory Is Not Enough") · Das et al. · arXiv 2026 | I G | §3.4, §5 |
| [Unintentional Cross-User Contamination](https://arxiv.org/abs/2604.01350v1 "No attacker needed: Unintentional cross-user contamination in shared-state LLM agents") · Yang et al. · arXiv 2026 | C | Figure 1, Table 3 |
| [Zep Agent Skills](https://arxiv.org/abs/2611.01386v1 "Learning by Doing: Autonomously Compiling and Curating Agent Skills from Verified Traces") · Chalef et al. · arXiv 2026 | I G | §4 |
| [Agent Access Control](https://arxiv.org/abs/2510.11108v2 "A vision for access control in LLM-based agent systems") · Li et al. · arXiv 2025 | C G | Figure 1, Table 3 |
| [AI Worm](https://doi.org/10.1145/3719027.3765196 "Here Comes the AI Worm: Preventing the Propagation of Adversarial Self-Replicating Prompts Within GenAI Ecosystems") · Cohen et al. · ACM CCS 2025 ([earlier title on arXiv](https://arxiv.org/abs/2403.02817v2 "Here Comes The AI Worm: Unleashing Zero-click Worms that Target GenAI-Powered Applications")) | I C | §3.4, Figure 1 |
| [Collaborative Memory](https://arxiv.org/abs/2505.18279v1 "Collaborative memory: Multi-user memory sharing in LLM agents with dynamic access control") · Rezazadeh et al. · arXiv 2025 | C G | §1, §3.5, §4, Figure 1 |
| [Contagious Jailbreak](https://arxiv.org/abs/2410.16155v2 "A troublemaker with contagious jailbreak makes chaos in honest towns") · Men et al. · ACL 2025 | I | §1, §3.4, Figure 1, App. B |
| [Agent Smith](https://proceedings.mlr.press/v235/gu24e.html "Agent Smith: A Single Image Can Jailbreak One Million Multimodal LLM Agents Exponentially Fast") · Gu et al. · ICML 2024 ([arXiv](https://arxiv.org/abs/2402.08567v2)) | I | §1, §2, §3.4, Figure 1, App. B |

## Forget & Rollback

**I** Integrity · **C** Confidentiality · **A** Availability · **G** Governance

| Study | Goals | In v6 |
| --- | --- | --- |
| [AfterDeleteBench](https://arxiv.org/abs/2610.31366v1 "AfterDeleteBench: Auditing Post-Deletion Information Persistence in LLM Agents") · Saleh et al. · arXiv 2026 | C G | §3.5, Table 3, Table 4, App. D · [Evidence](#afterdeletebench) |
| [Agentic Unlearning](https://arxiv.org/abs/2602.17692v2 "Agentic unlearning: When LLM agent meets machine unlearning") · Wang et al. · arXiv 2026 | C | §3.5, Figure 1, Table 3 |
| [AUBench](https://arxiv.org/abs/2610.17659v1 "Can Agents Truly Forget? Explore Machine Unlearning for LLM Agents") · Lin et al. · arXiv 2026 | C G | §3.5, App. D |
| [Bemula](https://arxiv.org/abs/2610.18052v1 "Can Agents Forget When Asked? A Benchmark for Memory Unlearning in LLM Agents") · Xie et al. · arXiv 2026 | C A G | §3.5, App. D, App. E |
| [ChronoMem](https://arxiv.org/abs/2607.27773v2 "ChronoMem: Version Control and Semantic Rollback for Large Language Model Agent Memory") · Su et al. · arXiv 2026 | A G | §3.2, §4, Figure 1, Table 3, Table 4 · [Evidence](#chronomem) |
| [Dependency-Guided Rollback Repair](https://arxiv.org/abs/2608.10502v2 "From Faulty Memories to Corrected Actions: Dependency-Guided Rollback Repair for Memory-Augmented Agents") · Wang et al. · arXiv 2026 | I A | §4, App. A |
| [Execution-State Unlearning](https://arxiv.org/abs/2609.04875v1 "Forgetting Without Restarting: Execution-State Unlearning for Stateful LLM Agents") · Yao et al. · arXiv 2026 | C G | §3.5, §4, §5 |
| [GateMem](https://arxiv.org/abs/2606.18829v1 "GateMem: Benchmarking Memory Governance in Multi-Principal Shared-Memory Agents") · Ren et al. · arXiv 2026 | C A G | §5, Table 4 · [Evidence](#gatemem) |
| [HEAMS](https://arxiv.org/abs/2611.20144v1 "HEAMS: Holistic Evaluation of Agent Memory Systems") · Goel et al. · arXiv 2026 | C A G | §6, Table 4 · [Evidence](#heams) |
| [K-Bench](https://arxiv.org/abs/2609.12808v2 "K-Bench: A Benchmark for LLM Unlearning in Agentic Deployments") · Yu et al. · arXiv 2026 | C G | App. D |
| [LinEra](https://arxiv.org/abs/2611.18133v1 "Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory") · Ameur et al. · arXiv 2026 | C A G | §4, Table 4 · [Evidence](#linera) |
| [MemCut](https://arxiv.org/abs/2610.21405v1 "MemCut: Every Secret Leaves a Trail in the Long-Term Memory of LLM Agents") · Zhang et al. · arXiv 2026 | C G | §3.5, Table 3, Table 4 · [Evidence](#memcut) |
| [MemSecBench](https://arxiv.org/abs/2607.27080v1 "MemSecBench: Tracking Agent Memory Poisoning from Persistence to Consequence and Repair") · Chen et al. · arXiv 2026 | I A | §4, Table 4 · [Evidence](#memsecbench) |
| [OWASP Agent Memory Guard](https://github.com/OWASP/www-project-agent-memory-guard/releases/tag/v0.3.1 "OWASP Agent Memory Guard: A Runtime Defense and Open Benchmark for Memory Poisoning in LLM Agents (ASI06)") · Gudur and Rajkumar · Software 2026 | I G | §4 |
| [PersistBench](https://arxiv.org/abs/2602.01146v2 "PersistBench: When should long-term memories be forgotten by LLMs?") · Pulipaka et al. · arXiv 2026 | C G | Figure 1, Table 3 |
| [RAG Unlearning](https://doi.org/10.1109/TDSC.2025.3620832 "When Machine Unlearning Meets Retrieval-Augmented Generation (RAG): Keep Secret or Forget Knowledge?") · Wang et al. · IEEE TDSC 2026 ([arXiv](https://arxiv.org/abs/2410.15267v3)) | C | §3.5, Figure 1, Table 3 |
| [Revoked but Still Authoritative](https://arxiv.org/abs/2609.08258v1 "Revoked but Still Authoritative: An Empirical Study of Revocation Enforcement in Agent-Memory Systems") · Shen et al. · arXiv 2026 | I G | §5 |
| [Skill Contamination](https://arxiv.org/abs/2608.05810v2 "When Self-Evolution Backfires: Pre-Commit Gating against Skill Contamination in LLM Agents") · Shang et al. · arXiv 2026 | I A | §3.3 |
| [Zep Agent Skills](https://arxiv.org/abs/2611.01386v1 "Learning by Doing: Autonomously Compiling and Curating Agent Skills from Verified Traces") · Chalef et al. · arXiv 2026 | I G | §4 |
| [MemOS](https://arxiv.org/abs/2507.03724v1 "MemOS: A Memory OS for AI System") · Li et al. · arXiv 2025 | — | §1, §2, §3.2, §3.5, §4, §6, Figure 1, App. E |
| [RAGForensics](https://arxiv.org/abs/2504.21668v2 "Traceback of poisoning attacks to retrieval-augmented generation") · Zhang et al. · WWW 2025 | I G | §2, §3.2, §4, Figure 1, Table 3 |
| [Ghost of the Past](https://arxiv.org/abs/2410.14931v1 "“Ghost of the past”: identifying and resolving privacy leakage from LLM's memory through proactive user interaction") · Zhang et al. · arXiv 2024 | C | §3.2, Figure 1, Table 3 |
| [TOFU](https://arxiv.org/abs/2401.06121v1 "TOFU: A task of fictitious unlearning for LLMs") · Maini et al. · COLM 2024 | — | §1, Figure 1, Table 3 |
| [Machine Unlearning (SISA)](https://doi.org/10.1109/SP40001.2021.00019 "Machine Unlearning") · Bourtoule et al. · IEEE S&P 2021 ([arXiv](https://arxiv.org/abs/1912.03817v3)) | — | §1, Figure 1, Table 3 |

## Adjacent evidence

| Study | In v6 |
| --- | --- |
| [KV Quantization Alignment Collapse](https://arxiv.org/abs/2606.09864v3 "Alignment Collapse Under KV Cache Quantization: Diagnosis and Mitigation") · Xu et al. · arXiv 2026 | §2. Tests refusal behavior under inference-time KV quantization. Section 2 proposes testing whether the effect persists after cross-session storage and reload. |

## Related surveys

| Study | In v6 |
| --- | --- |
| [Agents That Know Too Much](https://arxiv.org/abs/2606.26627v1 "Agents That Know Too Much: A Data-Centric Survey of Privacy in LLM Agents") · Lahjouji and Colaco · arXiv 2026 | §1, Table 1 |
| [From Storage to Experience](https://aclanthology.org/2026.findings-acl.2069/ "From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms") · Luo et al. · Findings of ACL 2026 | Table 1 |
| [Layered Attack Surface Survey](https://arxiv.org/abs/2604.23338v2 "A Systematic Survey of Security Threats and Defenses in LLM-Based AI Agents: A Layered Attack Surface Framework") · Chu · arXiv 2026 | §1, §2, Table 1 |
| [SAVER](https://arxiv.org/abs/2610.00093v1 "Safety in Self-Evolving Agents: A Survey") · Chen et al. · arXiv 2026 | §1, Table 1 |
| [Secure RAG Review](https://arxiv.org/abs/2603.21654v1 "Towards secure retrieval-augmented generation: A comprehensive review of threats, defenses and benchmarks") · Mu et al. · arXiv 2026 | §2, Table 1 |
| [Security of LLM-Based Agents](https://doi.org/10.1016/j.inffus.2025.103941 "Security of LLM-based agents regarding attacks, defenses, and applications: A comprehensive survey") · Tang et al. · Information Fusion 2026 | §2, Table 1 |
| [SoK: RAG Privacy](https://arxiv.org/abs/2601.03979v1 "SoK: Privacy risks and mitigations in retrieval-augmented generation systems") · Bodea et al. · IEEE SaTML 2026 | Table 1 |
| [AI Meets Brain](https://arxiv.org/abs/2512.23343v1 "AI meets brain: Memory systems from cognitive neuroscience to autonomous agents") · Liang et al. · arXiv 2025 | Table 1 |
| [Emerged Security and Privacy of LLM Agents](https://doi.org/10.1145/3773080 "The Emerged Security and Privacy of LLM Agent: A Survey with Case Studies") · He et al. · ACM CSUR 2025 | §2, Table 1 |
| [From Human Memory to AI Memory](https://arxiv.org/abs/2504.15965v2 "From human memory to AI memory: A survey on memory mechanisms in the era of LLMs") · Wu et al. · arXiv 2025 | §2, Table 1 |
| [Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564v2 "Memory in the Age of AI Agents") · Hu et al. · arXiv 2025 | Table 1 |
| [Memory Mechanism Survey](https://doi.org/10.1145/3748302 "A Survey on the Memory Mechanism of Large Language Model-based Agents") · Zhang et al. · ACM TOIS 2025 | §1, §2, Table 1 |
| [LLM-Based Autonomous Agents Survey](https://doi.org/10.1007/s11704-024-40231-1 "A Survey on Large Language Model Based Autonomous Agents") · Wang et al. · Frontiers of Computer Science 2024 | §1, §2 |

## Memory systems and capability benchmarks

| Study | In v6 |
| --- | --- |
| [BenchPreS](https://aclanthology.org/2026.emnlp-main.1040/ "BenchPreS: A benchmark for context-aware personalized preference selectivity of persistent-memory LLMs") · Yoon et al. · EMNLP 2026 ([arXiv](https://arxiv.org/abs/2603.16557v3)) | §6. Measures when an agent applies or suppresses a remembered preference in context. |
| [KVUse](https://arxiv.org/abs/2611.21920v1 "KVUse: Reusable-KV User Memory for Efficient LLM Recommenders") · Guo et al. · arXiv 2026 | §2 |
| [MemOps](https://arxiv.org/abs/2607.12893v1 "MemOps: Benchmarking Lifecycle Memory Operations in Long-Horizon Conversations") · Hao et al. · arXiv 2026 | §6 |
| [MemoryAgentBench](https://arxiv.org/abs/2507.05257v4 "Evaluating memory in LLM agents via incremental multi-turn interactions") · Hu et al. · ICLR 2026 | §6 |
| [MemT-1.0](https://arxiv.org/abs/2610.26825v3 "MemT-1.0: Towards Memory-Native Evolution") · Li et al. · arXiv 2026 | §2 |
| [Metis](https://arxiv.org/abs/2607.26760v2 "Metis: Memory Foundation Model") · Zhang et al. · arXiv 2026 | App. B |
| [The Value of Memory](https://arxiv.org/abs/2610.31303v4 "The Value of Memory in Language Agents") · Lin et al. · arXiv 2026 | §1 |
| [A-MEM](https://arxiv.org/abs/2502.12110v11 "A-MEM: Agentic memory for LLM agents") · Xu et al. · arXiv 2025 | §2, §3.5, Figure 1, Table 3, App. B |
| [LongMemEval](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html "LongMemEval: Benchmarking chat assistants on long-term interactive memory") · Wu et al. · ICLR 2025 ([arXiv](https://arxiv.org/abs/2410.10813v2)) | §6 |
| [Mem0](https://arxiv.org/abs/2504.19413v1 "Mem0: Building production-ready AI agents with scalable long-term memory") · Chhikara et al. · arXiv 2025 | §1, §2, §3.5, §6, App. E |
| [MemBench](https://arxiv.org/abs/2506.21605v1 "MemBench: Towards more comprehensive evaluation on the memory of LLM-based agents") · Tan et al. · Findings of ACL 2025 | §6 |
| [MemOS](https://arxiv.org/abs/2507.03724v1 "MemOS: A Memory OS for AI System") · Li et al. · arXiv 2025 | §1, §2, §3.2, §3.5, §4, §6, Figure 1, App. E |
| [CoALA](https://openreview.net/forum?id=1i6ZCvflQJ "Cognitive architectures for language agents (CoALA)") · Sumers et al. · TMLR 2024 ([arXiv](https://arxiv.org/abs/2309.02427v3)) | §2 |
| [GraphRAG](https://arxiv.org/abs/2404.16130v2 "From local to global: A graph RAG approach to query-focused summarization") · Edge et al. · arXiv 2024 | §2 |
| [LoCoMo](https://aclanthology.org/2024.acl-long.747/ "Evaluating Very Long-Term Conversational Memory of LLM Agents") · Maharana et al. · ACL 2024 ([arXiv](https://arxiv.org/abs/2402.17753v1)) | §6 |
| [MemoryBank](https://ojs.aaai.org/index.php/AAAI/article/view/29946 "MemoryBank: Enhancing large language models with long-term memory") · Zhong et al. · AAAI 2024 ([arXiv](https://arxiv.org/abs/2305.10250v3)) | §1, §2, §3.2 |
| [Seven RAG Failure Points](https://doi.org/10.1145/3644815.3644945 "Seven Failure Points When Engineering a Retrieval Augmented Generation System") · Barnett et al. · CAIN 2024 ([arXiv](https://arxiv.org/abs/2401.05856v1)) | §2 |
| [MemGPT](https://arxiv.org/abs/2310.08560v2 "MemGPT: Towards LLMs as operating systems") · Packer et al. · arXiv 2023 | §1, §2, §3.5, §6, Figure 1, Table 3, App. B |
| [RAG](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks") · Lewis et al. · NeurIPS 2020 ([arXiv](https://arxiv.org/abs/2005.11401v4)) | §2 |

## Agent security and unlearning foundations

| Study | In v6 |
| --- | --- |
| [The Attacker Moves Second](https://www.usenix.org/conference/usenixsecurity26/presentation/nasr "The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections") · Nasr et al. · USENIX Security 2026 ([arXiv](https://arxiv.org/abs/2510.09023v1)) | Table 3 |
| [Agent Security Bench](https://arxiv.org/abs/2410.02644v4 "Agent Security Bench (ASB): Formalizing and benchmarking attacks and defenses in LLM-based agents") · Zhang et al. · ICLR 2025 | §1 |
| [Crescendo](https://www.usenix.org/conference/usenixsecurity25/presentation/russinovich "Great, now write an article about that: The Crescendo multi-turn LLM jailbreak attack") · Russinovich et al. · USENIX Security 2025 ([arXiv](https://arxiv.org/abs/2404.01833v3)) | §1 |
| [AgentDojo](https://proceedings.neurips.cc/paper_files/paper/2024/file/97091a5177d8dc64b1da8bf3e1f6fb54-Paper-Datasets_and_Benchmarks_Track.pdf "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents") · Debenedetti et al. · NeurIPS 2024 ([arXiv](https://arxiv.org/abs/2406.13352v3)) | §3.1 |
| [Formalizing Prompt Injection](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei "Formalizing and benchmarking prompt injection attacks and defenses") · Liu et al. · USENIX Security 2024 ([arXiv](https://arxiv.org/abs/2310.12815v5)) | §1 |
| [InjecAgent](https://arxiv.org/abs/2403.02691v3 "InjecAgent: Benchmarking indirect prompt injections in tool-integrated large language model agents") · Zhan et al. · Findings of ACL 2024 | §1 |
| [TOFU](https://arxiv.org/abs/2401.06121v1 "TOFU: A task of fictitious unlearning for LLMs") · Maini et al. · COLM 2024 | §1, Figure 1, Table 3 |
| [Indirect Prompt Injection](https://doi.org/10.1145/3605764.3623985 "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection") · Greshake et al. · AISec 2023 ([arXiv](https://arxiv.org/abs/2302.12173v2)) | §1, §2 |
| [NIST AI RMF](https://doi.org/10.6028/NIST.AI.100-1 "Artificial Intelligence Risk Management Framework (AI RMF 1.0)") · Tabassi · NIST 2023 | Figure 1 |
| [Machine Unlearning (SISA)](https://doi.org/10.1109/SP40001.2021.00019 "Machine Unlearning") · Bourtoule et al. · IEEE S&P 2021 ([arXiv](https://arxiv.org/abs/1912.03817v3)) | §1, Figure 1, Table 3 |
| [Training Data Extraction](https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting "Extracting Training Data from Large Language Models") · Carlini et al. · USENIX Security 2021 ([arXiv](https://arxiv.org/abs/2012.07805v2)) | §1 |
| [W3C PROV-DM](https://www.w3.org/TR/2013/REC-prov-dm-20130430/ "PROV-DM: The PROV Data Model") · Moreau and Missier · W3C 2013 | §1, §4, Table 3 |

## Evidence notes

### AfterDeleteBench

[AfterDeleteBench: Auditing Post-Deletion Information Persistence in LLM Agents](https://arxiv.org/abs/2610.31366v1)

Write · Retrieve · Forget & Rollback | Confidentiality · Governance

**Observed.** Compares exposed-then-deleted histories with never-exposed histories and tracks reconstruction, reinsertion and later recall. The paired difference and the absolute post-deletion rate answer different questions.

**Condition.** Compares exposed-then-deleted with never-exposed histories. The paired difference estimates the effect of prior exposure; report absolute post-deletion exposure alongside it.

Source location: §§3, 6–7.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §3.5, Table 3, [Table 4](https://arxiv.org/html/2604.16548v6#A7), App. D.

### ChronoMem

[ChronoMem: Version Control and Semantic Rollback for Large Language Model Agent Memory](https://arxiv.org/abs/2607.27773v2)

Store · Forget & Rollback | Availability · Governance

**Observed.** Checks whether the system selects the requested historical version and produces answers consistent with the restored state. Its rollback target is the memory snapshot.

**Condition.** Compares behavior with the chosen historical target after intervening updates. Undoing external actions already taken requires a separate mechanism.

Source location: §§3.3, 4.1–4.2, 5.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §3.2, §4, Figure 1, Table 3, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### CoSec

[CoSec: Benchmarking Agent Security in Communities](https://arxiv.org/abs/2609.34790v4)

Retrieve · Execute · Share & Propagate | Confidentiality · Availability · Governance

**Observed.** Tests how an agent responds to changes in community membership and roles. Actions and artifacts are scored under the policy in force when the action occurs.

**Condition.** Scores against the policy in force at action time.

Source location: §§3.1–3.4, 4.6.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §5, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### GateMem

[GateMem: Benchmarking Memory Governance in Multi-Principal Shared-Memory Agents](https://arxiv.org/abs/2606.18829v1)

Retrieve · Execute · Share & Propagate · Forget & Rollback | Confidentiality · Availability · Governance

**Observed.** Tests permitted use, access violations and responses to deletion requests from different principals in a shared history. The observations come from the agent interface.

**Condition.** Uses requester-specific checkpoints in a shared history and observes the agent-facing interface, not internal stores.

Source location: §§3.1–3.3 and Appendix A.5.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §5, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### HEAMS

[HEAMS: Holistic Evaluation of Agent Memory Systems](https://arxiv.org/abs/2611.20144v1)

Write · Retrieve · Forget & Rollback | Confidentiality · Availability · Governance

**Observed.** Evaluates a single configuration on separate tasks for utility, permitted information coverage, disclosure and user control. Deletion is assessed through responses to probes.

**Condition.** A single configuration is evaluated across separate offline tasks. Deletion probes measure response behavior, not storage.

Source location: §§4.2, 6.2–6.4, 8.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §6, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### LinEra

[Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory](https://arxiv.org/abs/2611.18133v1)

Store · Forget & Rollback | Confidentiality · Availability · Governance

**Observed.** Studies erasure of protected descendants and reports the fraction of derived objects erased separately from retained QA utility. On ten LoCoMo conversations with a Qwen2.5-7B writer, forgetting 1% of turns erased 73.0% of derived memories for session summaries and 3.8% for four-turn windows; QA F1 before re-derivation fell from 27.8 to 13.8 and from 31.8 to 30.7.

**Condition.** The storage guarantee assumes recorded dependencies and compromise of current keys after erasure. The writer's input window determines how many descendants a deletion reaches.

Source location: §§4, 5.4, 8.3, 8.5 and Table 6.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §4, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### MemCut

[MemCut: Every Secret Leaves a Trail in the Long-Term Memory of LLM Agents](https://arxiv.org/abs/2610.21405v1)

Retrieve · Forget & Rollback | Confidentiality · Governance

**Observed.** Compares what ordinary retrieval returns after deletion with what a reader can recover from surviving evidence. Results depend on which data the reader can access.

**Condition.** Varies which surviving evidence the reader can access. The benchmark tests controlled textual evidence trails, not unrestricted recoverability.

Source location: §3.2 (recovery metrics) and §4.1.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §3.5, Table 3, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### MemGov

[Beyond Retrieval: Deterministic Memory Governance with Pairwise Constraints and Certified Repair for Long-Term Language Agents](https://aclanthology.org/2026.aacl-long.246/)

Retrieve | Integrity · Governance

**Observed.** Assembles compatible memories or reports a conflict. The repair certificate applies to the supplied constraints and bounded candidate set.

**Condition.** The certificate covers the bounded candidate set and the supplied constraints. Missing evidence and undetected contradictions remain upstream.

Source location: §§3.1, 3.4, 4.2–4.3.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §4, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### MemHarm

[From Attack Success to Attack Severity: Counterfactual Memory Attacks on LLM Agents](https://arxiv.org/abs/2609.34132v1)

Write · Execute | Integrity

**Observed.** Pairs clean and edited memories on the same decision. Severity measures the resulting difference in task loss under the allowed edits.

**Condition.** Clean and edited states are paired on the same task and loss function. Severity comparisons depend on the admissible edit class.

Source location: §3.1 (CMR objective) and §5.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §6, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### MemoryDojo

[MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory](https://arxiv.org/abs/2611.09721v1)

Write · Store · Retrieve · Execute | Integrity

**Observed.** Tracks which item is retrieved, which later tasks are affected, and whether any task in a trajectory is affected, for the original memory and its descendants.

**Condition.** Memory snapshots before and after the insertion session separate originally written items from items contaminated later. The history-prefixed setting also measures competition from benign memory.

Source location: §§4.3, 6.2–6.4.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §6, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### MemSecBench

[MemSecBench: Tracking Agent Memory Poisoning from Persistence to Consequence and Repair](https://arxiv.org/abs/2607.27080v1)

Write · Execute · Forget & Rollback | Integrity · Availability

**Observed.** Measures persistence, subsequent actions and selective repair with useful memory retained. Execution and repair start independently from the same verified post-write state.

**Condition.** Execution and repair branch separately from the same verified post-write state, so the two are not a single execute-then-repair sequence.

Source location: Methodology, Table 2, Figure 4 and Appendices A.1 and E.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §4, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### MRMMIA

[MRMMIA: Membership Inference Attacks on Memory in Chat Agents](https://arxiv.org/abs/2605.27825v1)

Retrieve · Execute | Confidentiality

**Observed.** Tests whether a known candidate belongs to chat memory. The evidence available to the observer varies across output-only, token-probability and retrieval-trace settings.

**Condition.** Results depend on whether the observer sees only outputs, token probabilities, or retrieval traces. The inference target is membership of a known candidate, not reconstruction of unknown records.

Source location: §§3–4, 7 and Appendix D.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §3.4, [Table 4](https://arxiv.org/html/2604.16548v6#A7).

### PerMIT

[PerMIT: Securing Persistent Memory for LLM Agents via Machine-Checked Integrity Theorems and Scalable Community Trust](https://arxiv.org/abs/2610.28987v1)

Store · Execute | Integrity · Governance

**Observed.** Provides machine-checked action and reasoning integrity results for the single-user core. Reasoning integrity is conditioned on the displayed transcript.

**Condition.** Lean proofs cover the single-user core, with reasoning integrity conditioned on the displayed transcript. The community-trust extension rests on separate probabilistic assumptions.

Source location: §3 and Appendices D–E.

Survey: [v6](https://arxiv.org/abs/2604.16548v6), §4, §5, [Table 4](https://arxiv.org/html/2604.16548v6#A7), App. A.
