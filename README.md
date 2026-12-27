# EcommerceSOLID — version avec SOLID

Cette branche refactorise `sans-solid` en réutilisant et en améliorant
l'architecture initiale de la branche `main`. L'application présente le même
catalogue, le même formulaire et le même comportement fonctionnel.

## Aperçu de l'application

![Interface EcommerceSOLID avec SOLID](docs/screenshots/avec-solid.png)

*Application refactorisée selon les cinq principes SOLID,
conservant les mêmes fonctionnalités et la même interface.*

## Démarrage (Windows ou Linux)

Python 3.10+ suffit ; aucune dépendance externe n'est nécessaire.

```powershell
python app.py
```

Ouvrir http://127.0.0.1:8000. Arrêter le serveur avec Ctrl+C avant de changer de branche.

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

## Les cinq principes appliqués

| Principe | Application | Preuve |
|---|---|---|
| S – SRP | Commande, services de remise, paiement, dépôt, notification séparés. | Calcul du sous-total testable indépendamment. |
| O – OCP | Stratégies Remise et MoyenPaiement injectées dans une table de configuration. | RemiseFidelite et PaiementMobile ajoutés dans les tests sans modifier le service métier. Pour proposer ces choix dans l'interface, compléter aussi le catalogue d'options. |
| L – LSP | Les remises respectent la même plage de montants ; tous les paiements renvoient une confirmation textuelle. | Tests de contrat sans traitement spécifique à Virement. |
| I – ISP | Protocoles CommandeEcriture, CommandeLecture, Notifieur distincts ; MoyenPaiement ne gère que le paiement. | FakeWriter n'a pas besoin de lister et FakeNotifieur n'a pas besoin de payer. |
| D – DIP | ServiceCommande reçoit ses dépendances via des abstractions (Protocol, ABC). | Les tests injectent un dépôt et un notifieur factices. |

```mermaid
flowchart TD
    UI[Interface web] --> F[Checkout : sélection des stratégies]
    F --> S[ServiceCommande : orchestration]
    S --> M[Commande : calcul]
    S --> R[Remise ABC]
    S --> P[MoyenPaiement ABC]
    S --> E[CommandeEcriture Protocol]
    S --> N[Notifieur Protocol]
    R -.-> RV[VIP / Etudiant / Black Friday / Aucune]
    P -.-> PV[Carte / PayPal / Virement]
    E -.-> DB[InMemoryRepository]
    N -.-> NV[ConsoleNotifieur]
    F --> L[CommandeLecture Protocol]
    L -.-> DB
```

## Organisation

- `app.py`, `web/index.html` : même interface et API que la branche sans SOLID.
- `checkout.py` : façade et assemblage de dépendances dans creer_checkout.
- `models.py` : entité Commande et calcul du sous-total.
- `discounts.py`, `payments.py` : contrats et stratégies.
- `interfaces.py` : contrats spécialisés de lecture, écriture et notification.
- `repositories.py`, `notifications.py` : implémentations techniques.
- `service.py` : orchestration du cas d'utilisation.
- `tests/test_workflow.py` : mêmes tests fonctionnels sur les deux branches.
- `tests/test_architecture.py` : tests des contrats, de l'injection et de l'extension.

## Comparer les branches

```powershell
git diff sans-solid..avec-solid -- ecommerce
git switch sans-solid
python main.py
git switch avec-solid
python main.py
```

Les deux branches doivent produire le même total, mais ajouter une remise
dans sans-solid nécessite de modifier le code central, contrairement à
avec-solid, où une nouvelle stratégie peut simplement être enregistrée.

Démonstration locale à usage pédagogique : les données sont perdues à l'arrêt
du serveur, et cette application n'est pas destinée à la production.
