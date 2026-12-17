---
id: references
title: Références
status: draft
category: reference
---
# Références et portée

Sources primaires consultées le 2026-10-08. Les liens externes sont explicites et ne chargent aucune ressource automatiquement.

<h2 id="git-worktree">Git worktree</h2>

Classification : `tool-reference`. [Git worktree](https://git-scm.com/docs/git-worktree).

Des arbres de travail séparés partagent les objets et références du dépôt ; ils ne constituent pas une sandbox de sécurité.

<h2 id="git-merge-base">Git merge-base</h2>

Classification : `tool-reference`. [Git merge-base](https://git-scm.com/docs/git-merge-base).

`--is-ancestor` vérifie l’ascendance : le code de sortie 1 signifie « faux » ; les autres erreurs sont traitées séparément.

<h2 id="python-unittest">Python unittest</h2>

Classification : `tool-reference`. [Python unittest](https://docs.python.org/3/library/unittest.html).

Les tests établissent le résultat de scénarios explicites, pas l’exhaustivité.

<h2 id="python-statistics">Python statistics</h2>

Classification : `tool-reference`. [Python statistics](https://docs.python.org/3/library/statistics.html#statistics.median).

Le calcul d’une médiane ne prouve pas qu’un échantillon est représentatif.

<h2 id="wcag22">WCAG 2.2</h2>

Classification : `external-standard`. [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

Référence normative d’accessibilité ; ce corpus ne certifie aucune conformité.

<h2 id="diataxis">Diátaxis</h2>

Classification : `recommendation`. [Diátaxis](https://diataxis.fr/).

Cadre de structuration documentaire, et non norme externe d’ingénierie.

<h2 id="decision-journal">Journal de décision</h2>

Classification : `recommendation`. Un journal daté conserve le propriétaire, le périmètre, la preuve et la limite d’une décision. Une entrée révoquée n’efface pas l’entrée d’origine.

<h2 id="reversibility">Réversibilité</h2>

Classification : `proposed-principle`. Une action réversible nomme son artefact de repli avant d’être appliquée. L’absence de repli exige une autorité explicite distincte.

<h2 id="canonical-origin">Origine canonique</h2>

Classification : `recommendation`. L’hôte canonique fait foi en cas de divergence ; un miroir diffuse la même source sans créer une seconde autorité éditoriale.

<h2 id="artifact-hash">Empreinte d’artefact</h2>

Classification : `tool-reference`. Une empreinte verrouille des octets exacts ; elle doit être accompagnée d’une révision source nommée pour identifier une édition.

<h2 id="mirror">Miroir de publication</h2>

Classification : `recommendation`. Un miroir rend une source accessible ; il n’autorise ni modification éditoriale ni déploiement.

<h2 id="locale-parity">Parité de locale</h2>

Classification : `proposed-principle`. Les champs verrouillés d’un document sont égaux entre langues ; la prose peut différer sans changer l’autorité du document.

<h2 id="semantic-bundle">Bundle sémantique</h2>

Classification : `recommendation`. Un export déterministe ne transporte que des nœuds et attributs autorisés, jamais de HTML exécutable.

<h2 id="fail-closed">Refus par défaut</h2>

Classification : `proposed-principle`. Un consommateur refuse l’artefact entier sur toute divergence d’empreinte, de révision ou d’inventaire, au lieu de réparer silencieusement.
