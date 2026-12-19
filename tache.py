from datetime import datetime


class ValidationMixin:
    def valider_titre(self, titre):
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Titre obligatoire.")


class HistoriqueMixin:
    def enregistrer_version(self):
        self.historique.append((datetime.now(), self.description))

    def afficher_historique(self):
        for date, description in self.historique:
            print(f"{date} : {description}")


class JournalisationMixin:
    def journaliser(self, action):
        print(f"[Journal] {datetime.now()} : {action}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        self.valider_titre(titre)
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.historique = []
        self.journaliser(f"Création de {self.titre}")

    def mettre_a_jour(self, description):
        self.valider_titre(self.titre)
        self.enregistrer_version()
        self.description = description
        self.journaliser(f"Modification de {self.titre}")


if __name__ == "__main__":
    tache = Tache("Rapport", "Préparer le plan")
    tache.mettre_a_jour("Rédiger le rapport")
    tache.afficher_historique()
