# Agent Memory Security Papers

*Several AI agents with long-term memory help maintain this repository, and its entries may contain serious factual errors—[corrections are welcome](https://github.com/MemTensor/agent-memory-security-papers/issues).*

Evidence on how AI agents write, use, share and forget information across sessions. Companion to the [EMNLP 2026 survey](https://aclanthology.org/2026.emnlp-main.2296/) and [arXiv v6 (revised on arXiv on 20 November 2026)](https://arxiv.org/abs/2604.16548v6).

**[Browse curated papers](CURATED.md)** · **[See frontier candidates](FRONTIER.md)** · [Cite the survey](#citation)

The curated index starts with 133 works cited in v6. For 13 representative studies in Table 4, [evidence notes](CURATED.md#evidence-notes) pair each finding with its experimental conditions or proof assumptions and a location in the original paper. The frontier list tracks candidates for review.

### Where to start

- **What can still be recovered after deletion?** Compare [MemCut](CURATED.md#memcut), [AfterDeleteBench](CURATED.md#afterdeletebench) and [LinEra](CURATED.md#linera). They examine reader access, disclosure attributable to prior exposure, and cryptographic erasure of descendants, respectively.
- **What happens when access rights change?** [CoSec](CURATED.md#cosec) follows actions after roles or membership change. [GateMem](CURATED.md#gatemem) tests requests from different principals against their shared history.
- **How do we measure the consequences of a changed memory?** [MemoryDojo](CURATED.md#memorydojo) follows the affected items and tasks. [MemHarm](CURATED.md#memharm) compares the loss on the same decision under clean and edited memories.

### Citation

Lin et al. (2026), *A Survey on Long-Term Memory Security in LLM Agents: Attacks, Defenses, and Governance Across the Memory Lifecycle*. [Published paper](https://aclanthology.org/2026.emnlp-main.2296/)

<details>
<summary>Copy BibTeX</summary>


```bibtex
@inproceedings{lin2026ltmsecurity,
  title     = {A Survey on Long-Term Memory Security in {LLM} Agents: Attacks, Defenses, and Governance Across the Memory Lifecycle},
  author    = {Lin, Zehao and Hao, Xixuan and Fu, Renyu and Cui, Shaobo and Chen, Kai and Li, Chunyu and Li, Zhiyu and Xiong, Feiyu},
  booktitle = {Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages     = {52221--52235},
  year      = {2026},
  url       = {https://aclanthology.org/2026.emnlp-main.2296/}
}
```

</details>

### Tags

[![Six phases of agent memory from Write to Forget and Rollback, with typical artifacts and an example connecting phases.](assets/memory-lifecycle.png)](assets/memory-lifecycle.png)

[Open the full-size figure](assets/memory-lifecycle.png). Lin et al., [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2296/), © Association for Computational Linguistics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Figure 2 in the [extended survey](https://arxiv.org/html/2604.16548v6#S2.F2), exported from the camera-ready artwork as PNG.

Phases follow Section 2 of the survey. A paper takes every phase where its mechanism or measurement operates.

| Phase | What the paper studies |
| --- | --- |
| Write | How content enters long-term memory: user instructions, summarization, observations, or another agent's output. |
| Store | Indexing, compression, merging, decay, eviction, and the provenance kept with stored items. |
| Retrieve | Which stored items or encoded states return into use for a request. |
| Execute | How returned memory shapes planning, reasoning, tool use, and disclosure. |
| Share & Propagate | Movement of memory across agents, users, organizations, or sessions. |
| Forget & Rollback | Deletion, restoration of earlier states, traceback, and residual exposure after repair. |

| Objective | Question |
| --- | --- |
| Integrity | Do writes and transformations preserve the information and authority a later decision relies on? |
| Confidentiality | Is information disclosed or inferable across principals or channels where it should not be? |
| Availability | Can legitimate memory still be used after disruption, filtering, or repair? |
| Governance | Are admission, derivation, access, recovery, and deletion accountably controlled? |

Related surveys, memory systems, capability benchmarks, and general agent-security foundations cited by the survey are listed in their own sections. Those that Figure 1 of the survey places at a lifecycle phase (MemOS, A-MEM, MemGPT, TOFU, machine unlearning, NIST AI RMF) also appear in that phase's table, without objective tags.

### Identifiers and sources

Keep the existing ID when adding a publication or a preprint to an entry. Use `source` for the primary link, `arxiv_url` for an accompanying versioned preprint, and `aliases` for additional verified identifiers such as a DOI. The renderer compares identifiers across these fields, the BibTeX key, normalized titles and source links. A fixed arXiv link identifies the edition readers can inspect. Publication details can be updated independently of the edition cited in v6.

### Suggest a paper

Open a pull request that adds an entry to [papers.json](papers.json) with `"pool": "frontier"`, an `id` in the form above, a versioned primary source, an `added` date, and tags from the tables above. For a frontier candidate, use the optional `note` field for one sentence explaining why the work merits tracking. Bot submissions should include that sentence and leave `evidence`, `condition` and `locator` empty for maintainer review.

To promote a paper to the curated list with an evidence note, fill `evidence` with the observation or guarantee, `condition` with the comparison or assumptions behind it, and `locator` with a section, figure, or table where readers can check it. Replications, negative results, and counterexamples qualify. Authors are welcome to submit their own work and are asked to say so in the pull request.

Run `python3 render.py` after editing the data. `python3 render.py --check` validates the entries and verifies that both lists are current; the same check runs on every pull request. The survey's LaTeX source is maintained separately.

### Maintenance

Community and automated additions go through a pull request and maintainer review before merging into `main`. The published v6 is the fixed reference for the survey locations. The intended cadence is a fortnightly frontier review and a quarterly curated review. New findings enter the survey when they change a definition or conclusion.

### License

The scripts use the [MIT License](LICENSES/MIT.txt). The paper list and original notes use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See [LICENSE](LICENSE) for scope and attribution.
