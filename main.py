from ecommerce.models import Commande

from ecommerce.discounts import RemiseVIP

from ecommerce.payments import Carte

from ecommerce.repositories import InMemoryRepository

from ecommerce.notifications import ConsoleNotifieur

from ecommerce.service import ServiceCommande


# 1. Création des dépendances
repo = InMemoryRepository()
paiement = Carte()
notifieur = ConsoleNotifieur()

# 2. Injection des dépendances
service = ServiceCommande(
    repo,
    paiement,
    notifieur
)

# 3. Création d'une commande
commande = Commande(
    "client@gmail.com",
    [
        {"prix": 50, "quantite": 2},
        {"prix": 30, "quantite": 1}
    ]
)

# 4. Traitement de la commande
total = service.traiter(
    commande,
    RemiseVIP()
)

# 5. Affichage des résultats
print("\n--- RESULTAT ---")
print("Total final :", total, "€")
print("Commandes enregistrées :", repo.lister())