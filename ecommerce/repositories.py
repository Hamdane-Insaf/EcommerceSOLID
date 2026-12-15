class InMemoryRepository:

    def __init__(self):
        self.commandes = []

    def sauvegarder(self, commande):
        self.commandes.append(commande)

    def lister(self):
        return self.commandes