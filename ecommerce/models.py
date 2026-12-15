class Commande:

    def __init__(self, client, articles):
        self.client = client
        self.articles = articles

    def sous_total(self):
        return sum(
            article["prix"] * article["quantite"]
            for article in self.articles
        )


commande = Commande(
    "client@gmail.com",
    [
        {"prix": 50, "quantite": 2},
        {"prix": 30, "quantite": 1}
    ]
)

print(commande.sous_total())