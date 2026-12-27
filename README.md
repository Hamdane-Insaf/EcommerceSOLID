# EcommerceSOLID — version sans SOLID

Application pédagogique de gestion des commandes e-commerce. Cette branche
fonctionne, mais son architecture viole volontairement les cinq principes SOLID.
Elle est à comparer avec la branche `avec-solid`, qui propose exactement les
mêmes fonctionnalités.

## Aperçu de l'application

![Interface EcommerceSOLID sans SOLID](docs/screenshots/sans-solid.png)

Cette version permet de gérer les commandes, les remises
et les paiements simulés sans appliquer les principes SOLID.

## Démarrage (Windows ou Linux)

Python 3.10+ suffit ; aucune dépendance externe n'est nécessaire.

```powershell
python app.py
```

Ouvrir http://127.0.0.1:8000. Arrêter le serveur avec Ctrl+C avant de changer de branche.

Autres commandes :

```powershell
python main.py
python -m unittest discover -v
```

## Fonctionnalités

Catalogue de trois articles, quantités, remise (aucune, VIP 20 %, étudiant 10 %,
Black Friday 30 %), paiement simulé (carte, PayPal, virement), notification console,
historique des commandes en mémoire. Aucun paiement ni e-mail réel.

Exemple : 2 claviers à 50 € et 1 souris à 30 €, soit 130 € avant remise.
Avec VIP, la commande coûte 104 € quel que soit le moyen de paiement.

## Les cinq violations

| Principe | Où ? | Problème concret |
|---|---|---|
| S – SRP | Checkout.traiter | Calcule, applique les remises, sélectionne le paiement, enregistre et notifie. |
| O – OCP | Checkout.traiter | Ajouter une remise ou un paiement exige d'éditer les conditions centrales. |
| L – LSP | Virement.payer | Retourne un dictionnaire malgré le contrat textuel. Le client ajoute une correction spécifique. |
| I – ISP | OperationsCommerce | Carte hérite de sauvegarder et notifier, opérations inutiles qui échouent si appelées. |
| D – DIP | Checkout.__init__ | Le service instancie le stockage et la notification concrets au lieu de recevoir des abstractions. |

```mermaid
flowchart TD
    UI[Interface web] --> C[Checkout : calcul + remises + orchestration]
    C --> P[Carte / PayPal / Virement]
    C --> R[StockageMemoire]
    C --> N[NotificationConsole]
    P --> I[OperationsCommerce : interface trop large]
    R --> I
    N --> I
```

## Comparer

```powershell
git switch sans-solid
python main.py
python -m unittest discover -v
git switch avec-solid
python main.py
python -m unittest discover -v
git diff sans-solid..avec-solid -- ecommerce
```

Les tests fonctionnels sont communs aux deux branches. Les tests d'architecture
de cette branche documentent les défauts intentionnels, et non des fonctionnalités
cassées. La version avec SOLID vérifiera les contrats et l'extensibilité.

Démonstration locale à usage pédagogique : les données sont perdues à l'arrêt
du serveur, et cette application n'est pas destinée à la production.
