# EcommerceSOLID

**Étude comparative des cinq principes SOLID appliqués à une application e-commerce en Python.**

Ce projet pédagogique présente deux implémentations fonctionnellement équivalentes d'un système de gestion des commandes. La première viole volontairement les principes SOLID. La seconde refactorise la logique métier pour améliorer la séparation des responsabilités, l'extensibilité, la substituabilité et la testabilité.

**Technologies :** Python 3.10+, programmation orientée objet, ABC, Protocol, HTML, CSS, JavaScript, HTTP et unittest. Aucune dépendance Python externe n'est nécessaire pour les deux applications comparées.

## 1. Organisation du dépôt

| Branche | Description | Tests automatisés |
|---|---|---:|
| [`main`](https://github.com/Hamdane-Insaf/EcommerceSOLID/tree/main) | Présentation générale et code historique du projet | — |
| [`sans-solid`](https://github.com/Hamdane-Insaf/EcommerceSOLID/tree/sans-solid) | Application avec violations SOLID intentionnelles | 9/9 |
| [`avec-solid`](https://github.com/Hamdane-Insaf/EcommerceSOLID/tree/avec-solid) | Application refactorisée avec les cinq principes SOLID | 12/12 |

Les deux implémentations restent sur leurs branches dédiées afin de permettre une comparaison directe, sans fusionner leurs codes sources. Pour lancer l'application web, sélectionner `sans-solid` ou `avec-solid`.

## 2. Fonctionnalités communes

- Catalogue de produits informatiques et choix des quantités.
- Calcul du sous-total, de la réduction et du montant final.
- Quatre options de remise : aucune, VIP (20 %), étudiant (10 %) et Black Friday (30 %).
- Paiement simulé par carte bancaire, PayPal ou virement.
- Enregistrement en mémoire de la commande et consultation de l'historique.
- Notification simulée dans la console.
- Validation des données envoyées à l'API HTTP.

### Exemple de commande

| Produit | Prix unitaire | Quantité | Montant |
|---|---:|---:|---:|
| Clavier mécanique | 50 € | 2 | 100 € |
| Souris sans fil | 30 € | 1 | 30 € |
| **Sous-total** | | | **130 €** |

| Remise | Réduction | Total final |
|---|---:|---:|
| Aucune | 0 € | 130 € |
| VIP (20 %) | 26 € | 104 € |
| Étudiant (10 %) | 13 € | 117 € |
| Black Friday (30 %) | 39 € | 91 € |

Les résultats sont identiques dans les deux implémentations, quel que soit le moyen de paiement simulé.

## 3. Aperçu des applications

### Version sans SOLID

![Interface web de la branche sans-solid](https://raw.githubusercontent.com/Hamdane-Insaf/EcommerceSOLID/sans-solid/docs/screenshots/sans-solid.png)

### Version avec SOLID

![Interface web de la branche avec-solid](https://raw.githubusercontent.com/Hamdane-Insaf/EcommerceSOLID/avec-solid/docs/screenshots/avec-solid.png)

La refactorisation concerne l'architecture logicielle : le catalogue, le formulaire de commande et les règles métier restent identiques.

## 4. Installation et exécution

### Prérequis

- Python 3.10 ou version ultérieure.
- Git.
- Navigateur web.

### Cloner le dépôt

Si le projet est déjà présent sur la machine, ouvrir son dossier et exécuter seulement `git fetch origin` pour actualiser les références distantes.

```bash
git clone https://github.com/Hamdane-Insaf/EcommerceSOLID.git
cd EcommerceSOLID
```

### Lancer la version sans SOLID

```bash
git switch sans-solid
python app.py
```

Ouvrir [http://127.0.0.1:8000](http://127.0.0.1:8000).

### Lancer la version avec SOLID

Arrêter d'abord le serveur précédent avec Ctrl+C, puis :

```bash
git switch avec-solid
python app.py
```

Ouvrir la même adresse.

### Démonstration en console et tests

Sur chacune des deux branches :

```bash
python main.py
python -m unittest discover -v
```

## 5. Architecture avant refactorisation

Fichier principal : [ecommerce/checkout.py — sans-solid](https://github.com/Hamdane-Insaf/EcommerceSOLID/blob/sans-solid/ecommerce/checkout.py).

```mermaid
flowchart TD
    UI["Interface web"] --> API["API HTTP"]
    API --> C["Checkout : calcul, remises,<br/>paiement, stockage, notification"]
    C --> P["Carte / PayPal / Virement"]
    C --> R["StockageMemoire"]
    C --> N["NotificationConsole"]
    P -. "hérite" .-> I["OperationsCommerce<br/>interface trop large"]
    R -. "hérite" .-> I
    N -. "hérite" .-> I
```

Le service central concentre plusieurs responsabilités, sélectionne les stratégies à l'aide de conditions et construit lui-même ses dépendances concrètes. Le code fonctionne, mais une évolution peut nécessiter plusieurs modifications dans le même composant.

## 6. Architecture après refactorisation

Fichiers principaux : [checkout.py](https://github.com/Hamdane-Insaf/EcommerceSOLID/blob/avec-solid/ecommerce/checkout.py) et [service.py](https://github.com/Hamdane-Insaf/EcommerceSOLID/blob/avec-solid/ecommerce/service.py).

```mermaid
flowchart TD
    UI["Interface web"] --> API["API HTTP"]
    API --> F["Checkout : façade"]
    F --> S["ServiceCommande : orchestration"]
    F --> L["CommandeLecture"]
    S --> M["Commande : sous-total"]
    S --> A["Remise ABC"]
    S --> P["MoyenPaiement ABC"]
    S --> E["CommandeEcriture"]
    S --> N["Notifieur"]
    R["Remises concrètes"] -. "implémente" .-> A
    PC["Carte / PayPal / Virement"] -. "implémente" .-> P
    DB["InMemoryRepository"] -. "implémente" .-> E
    DB -. "implémente" .-> L
    NC["ConsoleNotifieur"] -. "implémente" .-> N
```

La façade adapte les choix de l'utilisateur aux stratégies métier. Le service orchestre les opérations sans connaître directement les classes concrètes. La fonction `creer_checkout()` assemble les dépendances.

### Structure de la version refactorisée

```text
EcommerceSOLID/
├── docs/screenshots/
│   └── avec-solid.png
├── ecommerce/
│   ├── __init__.py
│   ├── checkout.py
│   ├── models.py
│   ├── discounts.py
│   ├── payments.py
│   ├── interfaces.py
│   ├── repositories.py
│   ├── notifications.py
│   └── service.py
├── tests/
│   ├── __init__.py
│   ├── test_workflow.py
│   └── test_architecture.py
├── web/index.html
├── app.py
├── main.py
└── README.md
```

## 7. Comparaison détaillée des cinq principes SOLID

Les extraits suivants sont réduits aux lignes utiles pour illustrer chaque principe. Le code complet est accessible sur les branches correspondantes.

### S — Single Responsibility Principle (SRP)

**Responsabilité unique :** un composant ne doit avoir qu'une seule raison de changer.

**Avant :** la méthode `Checkout.traiter()` calcule le panier, traite les remises, choisit le paiement, enregistre la commande et notifie le client.

```python
sous_total = round(sum(a["prix"] * a["quantite"] for a in articles), 2)
# Conditions de remise et de paiement...
self.stockage.sauvegarder(commande)
self.notification.notifier(client, confirmation)
```

**Après :** `Commande` porte le calcul du sous-total ; les remises, paiements, stockage et notifications sont des composants séparés. `ServiceCommande` se limite à orchestrer le traitement.

```python
sous_total = commande.sous_total()
total = remise.appliquer(sous_total)
confirmation = paiement.payer(total)
# Construction du résultat...
self.repo.sauvegarder(resultat)
self.notifieur.notifier(commande.client, confirmation)
```

**Résultat :** le calcul, la persistance et les notifications peuvent évoluer indépendamment.

### O — Open/Closed Principle (OCP)

**Ouvert/fermé :** un composant doit être ouvert à l'extension, mais fermé à la modification de sa logique stable.

**Avant :** ajouter une remise oblige à modifier les conditions de `Checkout.traiter()`.

```python
if remise == "vip":
    total = round(sous_total * 0.8, 2)
elif remise == "etudiant":
    total = round(sous_total * 0.9, 2)
elif remise == "blackfriday":
    total = round(sous_total * 0.7, 2)
```

**Après :** la classe abstraite `Remise` définit un contrat commun et les stratégies concrètes implémentent leur comportement.

```python
class RemiseVIP(Remise):
    def appliquer(self, montant):
        return round(montant * 0.8, 2)
```

Une extension, telle que la stratégie de fidélité vérifiée dans les tests, peut être créée :

```python
class RemiseFidelite(Remise):
    def appliquer(self, montant):
        return round(montant * 0.85, 2)
```

Le service continue à utiliser :

```python
total = remise.appliquer(sous_total)
```

**Résultat :** une stratégie peut être enregistrée dans la configuration du checkout sans modifier le service métier. Pour proposer un nouveau choix dans l'interface web, il faut aussi compléter les options de l'API et de l'interface.

### L — Liskov Substitution Principle (LSP)

**Substitution de Liskov :** une implémentation doit respecter le contrat de son abstraction afin d'être substituable aux autres.

**Avant :** la carte retourne une chaîne de caractères alors que le virement retourne un dictionnaire.

```python
class Virement(OperationsCommerce):
    def payer(self, montant):
        return {"confirmation": f"Paiement par virement de {montant:.2f} €"}
```

Le client doit donc extraire spécialement la confirmation :

```python
confirmation = Virement().payer(total)
confirmation = confirmation["confirmation"]
```

**Après :** tous les moyens de paiement retournent une confirmation textuelle conformément à `MoyenPaiement.payer()`.

```python
class Virement(MoyenPaiement):
    def payer(self, montant):
        return f"Paiement par virement de {montant:.2f} €"
```

Le service utilise la même opération pour chaque paiement :

```python
confirmation = paiement.payer(total)
```

**Résultat :** Carte, PayPal et Virement sont substituables dans ce cas d'utilisation. Les tests contrôlent également le contrat des remises.

### I — Interface Segregation Principle (ISP)

**Ségrégation des interfaces :** une classe ne doit pas dépendre d'opérations dont elle n'a pas besoin.

**Avant :** le contrat `OperationsCommerce` expose `payer()`, `sauvegarder()` et `notifier()`. La classe Carte hérite donc d'opérations non pertinentes qui peuvent lever `NotImplementedError`.

**Après :** les contrats sont spécialisés.

```python
class CommandeEcriture(Protocol):
    def sauvegarder(self, commande: dict) -> None:
        ...

class CommandeLecture(Protocol):
    def lister(self) -> list[dict]:
        ...

class Notifieur(Protocol):
    def notifier(self, destinataire: str, message: str) -> None:
        ...
```

Les moyens de paiement disposent de leur propre abstraction `MoyenPaiement`.

**Résultat :** le service d'écriture peut fonctionner avec un dépôt qui ne sait pas lire ; un notifieur n'a pas besoin de gérer un paiement.

### D — Dependency Inversion Principle (DIP)

**Inversion des dépendances :** les modules de haut niveau doivent dépendre d'abstractions plutôt que de composants techniques concrets.

**Avant :** le service crée ses dépendances directement.

```python
class Checkout:
    def __init__(self):
        self.stockage = StockageMemoire()
        self.notification = NotificationConsole()
```

**Après :** le service reçoit ses dépendances par son constructeur.

```python
class ServiceCommande:
    def __init__(self, repo: CommandeEcriture, notifieur: Notifieur):
        self.repo = repo
        self.notifieur = notifieur
```

La racine de composition construit les implémentations :

```python
repo = InMemoryRepository()
service = ServiceCommande(repo, ConsoleNotifieur())
```

**Résultat :** un autre dépôt ou un notifieur factice respectant le contrat peut être injecté, sans modifier le service métier.

## 8. Synthèse de la comparaison

| Principe | Sans SOLID | Avec SOLID | Bénéfice |
|---|---|---|---|
| SRP | Responsabilités concentrées | Composants spécialisés | Maintenabilité |
| OCP | Conditions dans le service | Stratégies extensibles | Évolution facilitée |
| LSP | Contrat incohérent pour Virement | Contrats communs | Substituabilité |
| ISP | Interface générale trop large | Protocoles séparés | Dépendances ciblées |
| DIP | Dépendances concrètes internes | Abstractions injectées | Couplage réduit et testabilité |

La refactorisation met également en œuvre le **design pattern Strategy** pour les remises et les paiements. L'injection par constructeur et la façade Checkout contribuent à séparer l'orchestration de la composition technique.

## 9. Validation et tests

Résultats des tests réussis sur les deux branches :

| Type de tests | Sans SOLID | Avec SOLID |
|---|---:|---:|
| Tests fonctionnels et HTTP communs | 6/6 | 6/6 |
| Tests d'architecture spécifiques | 3/3 | 6/6 |
| **Total** | **9/9** | **12/12** |

Les tests fonctionnels vérifient notamment les douze combinaisons remise/paiement, la consultation de l'historique, les options invalides, le catalogue HTTP et les commandes POST. Chaque combinaison est un sous-test, et non un test supplémentaire dans le total.

Les tests d'architecture sans SOLID exposent volontairement les problèmes de LSP, ISP et DIP. Leur réussite ne signifie pas que SOLID est respecté.

La branche avec SOLID vérifie les contrats des remises et paiements, le calcul indépendant, la possibilité d'ajouter des stratégies, l'injection de dépendances factices et l'absence d'enregistrement et de notification après un paiement refusé.

- [Tests communs sans SOLID](https://github.com/Hamdane-Insaf/EcommerceSOLID/blob/sans-solid/tests/test_workflow.py)
- [Tests d'architecture sans SOLID](https://github.com/Hamdane-Insaf/EcommerceSOLID/blob/sans-solid/tests/test_architecture.py)
- [Tests communs avec SOLID](https://github.com/Hamdane-Insaf/EcommerceSOLID/blob/avec-solid/tests/test_workflow.py)
- [Tests d'architecture avec SOLID](https://github.com/Hamdane-Insaf/EcommerceSOLID/blob/avec-solid/tests/test_architecture.py)

### Comparer directement les sources

```bash
git fetch origin
git diff --stat origin/sans-solid..origin/avec-solid -- ecommerce
git diff origin/sans-solid..origin/avec-solid -- ecommerce
```

## 10. Limites et conclusion

EcommerceSOLID est une démonstration locale à vocation pédagogique. Les paiements sont simulés, les notifications sont affichées dans la console et les commandes sont stockées uniquement en mémoire. Les données sont perdues à l'arrêt du serveur. Le projet ne constitue pas une plateforme e-commerce de production.

La comparaison montre qu'une application peut fonctionner sans SOLID. L'intérêt de la refactorisation ne réside pas dans l'ajout de nouvelles fonctionnalités, mais dans l'organisation du code, le respect des contrats et la possibilité de faire évoluer le système en limitant les modifications des composants existants.
