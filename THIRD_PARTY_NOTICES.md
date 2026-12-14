# Third-Party Notices

## `agent-skills-main`

Nova-shell includes a curated subset of skill source material derived from:

- Project: `vercel-labs/agent-skills`
- Repository: `https://github.com/vercel-labs/agent-skills`
- License: `MIT`

The vendored subset is intentionally reduced to the files needed for Nova-shell
to generate standalone `.ns` agents:

- `skills/<skill>/SKILL.md`
- optional `skills/<skill>/rules/*.md`

Nova-shell does not automatically convert every upstream skill into a portable
runtime agent. Skills that depend on external vendor-specific workflows,
external deploy scripts, external CLIs, service credentials, or foreign runtime
state are excluded from standalone `.ns` generation by default.

For the local vendored copy, see:

- `agent-skills-main/README.md`
- `agent-skills-main/LICENSE`

## Portable R4 context vectors

nova/context.nsv contains a derived table of 160,000 English word vectors from
GloVe 6B (Wikipedia 2014 + Gigaword 5), Jeffrey Pennington, Richard Socher and
Christopher D. Manning, Stanford NLP, 2014. The table is centered, projected
and quantized by scripts/build_r4_vectors.py. No Gensim code is bundled.

- Project https://nlp.stanford.edu/projects/glove/
- Source https://github.com/RaRe-Technologies/gensim-data/releases/download/glove-wiki-gigaword-100/glove-wiki-gigaword-100.gz
- Dataset license per Gensim data catalog https://opendatacommons.org/licenses/pddl/1-0/
- Catalog https://github.com/piskvorky/gensim-data/blob/master/list.json
- Original compressed SHA-256 4934d4708bf3d65f28fc984dbbfa18af9cbd2505d166a7258a1a957808559b43
- Derived SHA-256 dc969b93c4da0f8219406d3205ad48880edf43b9c9d22b55ee358af3b3f57dee

Associations may reflect biases in the corpus. These static vectors are
neither a generative model nor an authoritative source of facts.
