# TP4 – Polymorphisme en Python

- `exercice_01_animaux/animaux.py` : polymorphisme, Vache et duck typing avec Robot.
- `exercice_02_formes/formes.py` : classe abstraite Forme et trois formes concrètes.
- `exercice_03_paiements/paiements.py` : interface abstraite Paiement et trois moyens de paiement.
- `tests/test_tp4.py` : tests unitaires.

## Exécution
Depuis ce dossier :
```bash
python3 exercice_01_animaux/animaux.py
python3 exercice_02_formes/formes.py
python3 exercice_03_paiements/paiements.py
python3 -m unittest discover -s tests -v
```
Les informations de paiement sont fictives. Aucune transaction réelle n'est effectuée.
