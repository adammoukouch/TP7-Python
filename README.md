# TP 7 - Mixins

Ce TP montre comment partager des methodes entre plusieurs classes avec des mixins.

## Fichiers

- document.py : validation et date des actions sur un document.
- contrat.py : JSON, historique et journal des contrats.
- tache.py : validation du titre, historique et journal des taches.
- tests_mixins.py : tests automatiques.

## Execution

Ouvrir PowerShell dans ce dossier et lancer :

```powershell
python document.py
python contrat.py
python tache.py
```

## Tests

```powershell
python -m unittest discover -v
```
