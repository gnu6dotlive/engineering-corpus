---
id: references
title: References
status: draft
category: reference
---
# References and scope

Primary sources consulted on 2026-10-08. External links are explicit; they load no resource automatically.

<h2 id="git-worktree">Git worktree</h2>

Classification: `tool-reference`. [Git worktree](https://git-scm.com/docs/git-worktree).

Separate working trees share repository objects and refs; they are not a security sandbox.

<h2 id="git-merge-base">Git merge-base</h2>

Classification: `tool-reference`. [Git merge-base](https://git-scm.com/docs/git-merge-base).

--is-ancestor distinguishes ancestry, with exit 1 for false and other errors handled separately.

<h2 id="python-unittest">Python unittest</h2>

Classification: `tool-reference`. [Python unittest](https://docs.python.org/3/library/unittest.html).

Tests prove explicit scenarios, not completeness.

<h2 id="python-statistics">Python statistics</h2>

Classification: `tool-reference`. [Python statistics](https://docs.python.org/3/library/statistics.html#statistics.median).

Median calculation does not establish a representative sample.

<h2 id="wcag22">WCAG 2.2</h2>

Classification: `external-standard`. [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

Normative accessibility reference; this corpus makes no conformance certification.

<h2 id="diataxis">Diátaxis</h2>

Classification: `recommendation`. [Diátaxis](https://diataxis.fr/).

Documentation framework, not an external engineering standard.

<h2 id="decision-journal">Decision journal</h2>

Classification: `recommendation`. A dated journal keeps the owner, scope, evidence and limit of a decision. A revoked entry does not erase the original entry.

<h2 id="reversibility">Reversibility</h2>

Classification: `proposed-principle`. A reversible action names its fallback artifact before it is applied. No fallback requires separate explicit authority.

<h2 id="canonical-origin">Canonical origin</h2>

Classification: `recommendation`. The canonical host prevails in case of divergence; a mirror distributes the same source without creating a second editorial authority.

<h2 id="artifact-hash">Artifact hash</h2>

Classification: `tool-reference`. A hash pins exact bytes; it must be paired with a named source revision to identify an edition.

<h2 id="mirror">Publication mirror</h2>

Classification: `recommendation`. A mirror makes a source accessible; it authorizes neither editorial change nor deployment.

<h2 id="locale-parity">Locale parity</h2>

Classification: `proposed-principle`. Locked fields are equal across languages; prose may differ without changing the authority of the document.

<h2 id="semantic-bundle">Semantic bundle</h2>

Classification: `recommendation`. A deterministic export carries only approved nodes and attributes, never executable HTML.

<h2 id="fail-closed">Fail closed</h2>

Classification: `proposed-principle`. A consumer refuses the whole artifact on any hash, revision or inventory divergence instead of silently repairing it.
