import json
from datetime import datetime


class Serializable:
    def to_json(self):
        donnees = {cle: valeur for cle, valeur in vars(self).items() if cle != "historique"}
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, texte):
        return cls(**json.loads(texte))


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        self.historique.append((datetime.now(), self.description))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()} : {message}")


class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


if __name__ == "__main__":
    contrat = Contrat(1, "Initial")
    contrat.modifier("Révisé")
    print(contrat.to_json())
