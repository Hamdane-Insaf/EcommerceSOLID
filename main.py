"""Démonstration console (python main.py)."""
from ecommerce.checkout import ARCHITECTURE, creer_checkout


def main():
    checkout = creer_checkout()
    commande = checkout.traiter("client@example.com", [
        {"prix": 50, "quantite": 2}, {"prix": 30, "quantite": 1}
    ], "vip", "carte")
    print(f"--- {ARCHITECTURE} ---")
    print(f"Total final : {commande['total']:.2f} €")
    print("Commandes enregistrées :", checkout.historique())


if __name__ == "__main__":
    main()
