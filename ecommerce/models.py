class Commande:
    """Données d'une commande et calcul de son sous-total."""

    def __init__(self, client, articles):
        self.client = client
        self.articles = articles

    def sous_total(self):
        return round(sum(article["prix"] * article["quantite"] for article in self.articles), 2)
