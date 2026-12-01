# prixpierre-data

Dépôt data de **PrixPierre**, un SaaS **fictif** de données immobilières créé par Atheïa pour la formation « Claude AI pour la tech Flash ». Les données sont générées : elles ne décrivent aucun bien réel.

## Contenu

| Chemin | Description |
| :- | :- |
| `data/annonces.csv` | 2 840 annonces publiées entre janvier 2025 et octobre 2026 |
| `data/prixpierre.db` | Base SQLite : tables `annonces`, `villes` et `historique_prix` |
| `data/echantillon_descriptions.csv` | 40 descriptions à annoter (la vérité terrain est remise par le formateur pendant l'atelier) |
| `docs/note_conjoncture_octobre_2026.md` | Note de conjoncture interne |
| `src/prixpierre_data/chargement.py` | Chargement des annonces avec pandas |
| `src/prixpierre_data/extraction_legacy.py` | Extraction historique de l'état du bien et de l'étage par expressions régulières |
| `tests/` | Tests pytest |

## Dictionnaire des données

**annonces**

| Colonne | Type | Description |
| :- | :- | :- |
| `id_annonce` | texte | Identifiant de l'annonce (`PP-000001`) |
| `date_publication` | date | Date de publication |
| `ville` | texte | Ville |
| `code_postal` | texte | Code postal |
| `type_bien` | texte | `appartement` ou `maison` |
| `surface` | réel | Surface en m² |
| `nb_pieces` | entier | Nombre de pièces |
| `etage` | entier, peut être vide | Étage quand il est renseigné de façon structurée |
| `prix` | entier | Prix affiché en euros |
| `source` | texte | `agence` ou `particulier` |
| `description` | texte | Texte libre de l'annonce |

**villes** : `code_postal` (clé), `ville`, `departement`, `region`.

**historique_prix** : `id_annonce`, `date_changement`, `prix` (un enregistrement par changement de prix affiché).

**echantillon_descriptions.csv** : `id_annonce`, `description`. États possibles : `refait à neuf`, `bon état`, `à rafraîchir`, `à rénover` ; étage : `0` pour le rez-de-chaussée.

## Installation

Python 3.11 ou plus récent :

```
pip install -r requirements.txt
pytest
```
