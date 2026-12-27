class InMemoryRepository:
    def __init__(self):
        self._commandes = []

    def sauvegarder(self, commande):
        self._commandes.append(commande.copy())

    def lister(self):
        return [commande.copy() for commande in self._commandes]
