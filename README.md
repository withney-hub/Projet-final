# Machine virtuelle typée

Projet d'évaluation finale: une petite machine virtuelle à pile qui exécute une suite d'instructions sur trois types de valeurs (`Nombre`, `Texte`, `Booleen`).

## Fonctionnement

    programme → instruction suivante → opération sur la pile → résultat

- **Valeurs** : `Nombre`, `Texte` et `Booleen` sont des dataclasses qui vérifient leur type à la création.
- **Instructions** : l'enum `CodeOperation` regroupe 8 opérations (`CHARGER_CONSTANTE`, `ADDITION`, `SOUSTRACTION`, `MULTIPLICATION`, `DIVISION`, `EGAL`, `NON`, `RETIRER`).
- **Programme** : une liste d'instructions et une table de constantes.
- **MachineVirtuelle** : empile et dépile les valeurs, exécute chaque instruction avec `match` et retourne le dernier résultat retiré.

## Lancer le projet

Python 3.12 ou plus récent (syntaxe `type Valeur = ...`). Aucune dépendance externe.

    uv run python vm.py

## Exemples inclus

| Programme | Résultat |
| --- | --- |
| `(2 + 3) * 4` | `Nombre(20.0)` |
| `"Py" + "thon"` | `Texte("Python")` |
| `NON (2 == 3)` | `Booleen(True)` |

## Auteurs

AMON Withney - AZANKPO Francis
