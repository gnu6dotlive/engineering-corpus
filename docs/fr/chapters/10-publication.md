---
id: 10-publication
title: Publication, provenance et miroirs
duration: 16
status: draft
category: core
method_id: EC-M10
classification: proposed-principle
prerequisites:
- Chapitres 05, 06 et 08
artifacts:
- Manifeste de publication
- Registre machine versionné
- Empreinte de l'artefact et révision source
- Preuve de gate local datée
success_criteria:
- La source canonique, le miroir de publication et le consommateur verrouillé sont distingués.
- Une fusion verte n'est jamais présentée comme un déploiement.
references:
- canonical-origin
- artifact-hash
- mirror
---
# Publication, provenance et miroirs

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

Publier n'est pas un seul geste. C'est une chaîne d'objets distincts : une source canonique, un artefact construit, un miroir qui diffuse, un consommateur qui verrouille, un déploiement qui expose. Chaque objet a une autorité différente ; les confondre produit des phrases fausses comme « c'est en ligne » alors que seul un dépôt a été poussé.

Ce chapitre propose une discipline de publication : nommer l'hôte canonique, construire localement, verrouiller l'artefact par empreinte et révision, décider séparément chaque écriture publique et chaque mise en ligne, et dire explicitement ce qui n'est pas en ligne.

## Un hôte canonique, un miroir

Une édition documentaire nomme un hôte canonique. Un miroir de publication rend la même source plus accessible ; il ne crée pas une seconde autorité éditoriale. Les deux sont reliés par une révision de source et une empreinte d'artefact, jamais par une supposition.

| Objet | Rôle | Ce qu'il ne fait pas |
|---|---|---|
| Source canonique | Fait foi en cas de divergence | Ne garantit pas la disponibilité |
| Miroir de publication | Diffuse la source | N'autorise pas une modification éditoriale |
| Artefact verrouillé | Fixe des octets et une révision | Ne prouve pas un déploiement |
| Déploiement | Rend l'artefact accessible | N'est pas déduit d'une fusion |

### Local d'abord

Construire et vérifier hors ligne avant toute écriture distante permet de séparer une erreur de méthode d'une erreur d'infrastructure. Une gate distante n'est pas un banc d'essai : elle atteste un état déjà prouvé localement. Si la CI échoue alors que le local passe, la différence d'environnement est une information ; si la CI passe alors que le local échoue, elle ne doit pas être utilisée pour contourner le problème.

### Provenance et verrou

Un consommateur vérifie l'empreinte exacte de l'artefact, la révision de la source, la liste des routes et le nombre de documents. Toute divergence échoue fermé. Une empreinte sans révision nommée n'identifie pas une édition : deux constructions peuvent produire le même hash par hasard, ou la même révision produire deux artefacts différents.

### Décision de publication

Pousser sur un miroir public, changer un DNS, émettre un certificat ou exposer un service sont des actes distincts. Chacun demande son propre propriétaire, sa date et son repli. Une section « état de publication » doit dire explicitement ce qui n'est pas en ligne, sans euphémisme.

## Exemple travaillé : la chaîne de docs.gnu6.live

La forge `gnu6/engineering-corpus` est la source canonique. Le dépôt GitHub `gnu6dotlive/engineering-corpus` est le miroir de publication : il reçoit `main` par poussée et redirige l'ancienne adresse. Un consommateur statique verrouille le bundle par son SHA-256 et sa révision source. L'hôte `docs.gnu6.live` est déclaré **hors ligne** ; le hub construit reste consultable sous `dist/`.

La chaîne vérifiée ressemble à ceci :

```text
source canonique : forge gnu6/engineering-corpus @ a3355bc
bundle           : exports/gnu6-docs-content.v1.json
sha256           : 7e8ef33b… (46 documents)
consommateur     : gnu6-docs-portal, content/bundle.lock.json
contrôles        : empreinte exacte, révision source, nombre de documents
refus            : sha256 altéré, révision erronée, compte 40 au lieu de 46
miroir           : github.com/gnu6dotlive/engineering-corpus @ a3355bc
hôte public      : docs.gnu6.live — hors ligne, non déployé
```

Trois contrôles négatifs sont exigés : une empreinte altérée, une révision erronée et un compte de documents modifié doivent chacun faire échouer le consommateur avec un motif explicite. Un consommateur qui répare silencieusement le verrou ne protège rien.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Fusion verte = en ligne | « c'est déployé » après une MR | séparer merge, miroir et déploiement |
| Miroir = seconde autorité | deux versions divergentes | nommer l'hôte canonique, lier par révision |
| Empreinte seule | révision inconnue | joindre la révision source au hash |
| Consommateur qui répare | écart corrigé en silence | refus fermé et motif explicite |
| État de publication flou | « bientôt en ligne » | dire hors ligne et ce qui reste local |
| CI comme banc d'essai | erreurs découvertes à distance | prouver localement avant de pousser |

## Méthode reproductible

1. **Nommer l'hôte canonique et le miroir dans le contrat de documentation.** Qui fait foi, qui diffuse.
2. **Construire l'artefact hors ligne et enregistrer son empreinte.** Le build est déterministe et ne dépend d'aucun réseau.
3. **Épingler la révision source dans le consommateur.** Le verrou contient empreinte, révision et nombre de documents.
4. **Vérifier le refus du consommateur sur un artefact altéré.** Trois mutations, trois refus explicites.
5. **Décider séparément de chaque écriture distante et de chaque mise en ligne.** Chaque acte a son propriétaire, sa date et son repli.
6. **Documenter l'état réel de publication, y compris hors ligne.** Le lecteur ne doit pas deviner si le site répond.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Un artefact est construit en local, une revue est verte et le miroir est à jour. Peut-on affirmer que le site est en ligne ?

<details><summary>Auto-évaluation</summary>Non. La construction, la revue et le miroir prouvent une édition disponible sous forme de source. La mise en ligne exige une décision de déploiement séparée, une vérification de l'hôte et un repli connu. Ajoute ce que tu vérifierais après le déploiement : certificat, routes, en-têtes, 404 exact.</details>

## Artefacts et qualification

Les livrables sont le manifeste de publication, le registre machine versionné, l'empreinte de l'artefact avec sa révision source et la preuve de gate local datée. La qualification exige que source canonique, miroir et consommateur verrouillé soient distingués et qu'une fusion verte ne soit jamais présentée comme un déploiement.

**Limites.** Ce chapitre décrit une discipline de publication, pas une procédure d'hébergement ni une garantie de disponibilité. Il ne certifie aucun service, aucun certificat et aucune infrastructure.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple un miroir mis à jour avant la source canonique, ou un déploiement qui sert un artefact construit depuis un autre commit.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
