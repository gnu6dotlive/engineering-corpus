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

## Un hôte canonique, un miroir
Une édition documentaire nomme un hôte canonique. Un miroir de publication rend la même source plus accessible ; il ne crée pas une seconde autorité éditoriale. Les deux sont reliés par une révision de source et une empreinte d'artefact, jamais par une supposition.

| Objet | Rôle | Ce qu'il ne fait pas |
|---|---|---|
| Source canonique | Fait foi en cas de divergence | Ne garantit pas la disponibilité |
| Miroir de publication | Diffuse la source | N'autorise pas une modification éditoriale |
| Artefact verrouillé | Fixe des octets et une révision | Ne prouve pas un déploiement |
| Déploiement | Rend l'artefact accessible | N'est pas déduit d'une fusion |

### Local d'abord
Construire et vérifier hors ligne avant toute écriture distante permet de séparer une erreur de méthode d'une erreur d'infrastructure. Une gate distante n'est pas un banc d'essai : elle atteste un état déjà prouvé localement.

### Provenance et verrou
Un consommateur vérifie l'empreinte exacte de l'artefact, la révision de la source, la liste des routes et le nombre de documents. Toute divergence échoue fermé. Une empreinte sans révision nommée n'identifie pas une édition.

### Décision de publication
Pousser sur un miroir public, changer un DNS, émettre un certificat ou exposer un service sont des actes distincts. Chacun demande son propre propriétaire, sa date et son repli. Une section «Publication state» doit dire explicitement ce qui n'est pas en ligne.

### Exercice
Un artefact est construit en local, une revue est verte et le miroir est à jour. Peut-on affirmer que le site est en ligne ?

<details><summary>Auto-évaluation</summary>Non. La construction, la revue et le miroir prouvent une édition disponible sous forme de source. La mise en ligne exige une décision de déploiement séparée, une vérification de l'hôte et un repli connu.</details>

## Problème traité
Une fusion verte et un miroir à jour peuvent faire croire à tort qu'un service est publié et exploitable.

## Méthode reproductible
1. Nommer l'hôte canonique et le miroir dans le contrat de documentation.
2. Construire l'artefact hors ligne et enregistrer son empreinte.
3. Épingler la révision source dans le consommateur.
4. Vérifier le refus du consommateur sur un artefact altéré.
5. Décider séparément de chaque écriture distante et de chaque mise en ligne.
6. Documenter l'état réel de publication, y compris hors ligne.

## Qualification et limites
Ce chapitre décrit une discipline de publication, pas une procédure d'hébergement ni une garantie de disponibilité. Il ne certifie aucun service, aucun certificat et aucune infrastructure.
