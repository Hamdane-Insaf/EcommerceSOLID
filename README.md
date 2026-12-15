# E-Commerce Order Management System

A Python project demonstrating the application of the **SOLID principles** through an e-commerce order management system.

## 1. Project Overview

This project illustrates how SOLID principles improve software design, maintainability, extensibility, and testability.

The application simulates the processing of e-commerce orders, including:

- Order creation and total calculation.
- Customer discounts.
- Payment processing.
- Order persistence.
- Customer notifications.

The project starts from a simple implementation and progressively improves its architecture by applying the five SOLID principles.

## 2. SOLID Principles

| Principle | Description | Application in This Project |
|---|---|---|
| **S – SRP** | Single Responsibility Principle | Each class has a specific responsibility. |
| **O – OCP** | Open/Closed Principle | New discounts and payment methods can be added without modifying existing business logic. |
| **L – LSP** | Liskov Substitution Principle | Implementations respect their common contracts and can replace one another. |
| **I – ISP** | Interface Segregation Principle | Interfaces are separated according to their responsibilities. |
| **D – DIP** | Dependency Inversion Principle | High-level services depend on abstractions rather than concrete implementations. |

## 3. Project Architecture

```text
EcommerceSOLID/
│
├── ecommerce/
│   ├── __init__.py
│   ├── models.py
│   ├── discounts.py
│   ├── payments.py
│   ├── interfaces.py
│   ├── repositories.py
│   ├── notifications.py
│   └── service.py
│
├── tests/
│   └── test_solid.py
│
├── main.py
├── README.md
└── venv/
```

### Main Components

| File | Responsibility |
|---|---|
| `models.py` | Defines the order model and subtotal calculation. |
| `discounts.py` | Implements discount strategies. |
| `payments.py` | Implements payment methods. |
| `interfaces.py` | Defines the application contracts using Python Protocols. |
| `repositories.py` | Handles order persistence. |
| `notifications.py` | Handles customer notifications. |
| `service.py` | Coordinates the order processing workflow. |
| `main.py` | Application entry point. |
| `test_solid.py` | Contains unit and contract tests. |

## 4. Technologies Used

- **Python 3.14+** – Main programming language.
- **Object-Oriented Programming (OOP)** – Application design.
- **ABC** – Abstract base classes.
- **typing.Protocol** – Interface definitions.
- **pytest** – Unit testing framework.

## 5. Installation and Setup

### Prerequisites

- Python 3.14 or later.
- Visual Studio Code (recommended).

### Step 1: Clone the repository

```bash
git clone <repository-url>
cd EcommerceSOLID
```

### Step 2: Create a virtual environment

```bash
py -m venv venv
```

### Step 3: Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
py -m pip install pytest
```

## 6. Running the Application

Execute the following command from the project root directory:

```bash
py main.py
```

The application will process an example order, apply the selected discount, perform the payment operation, save the order in memory, and display a notification.

## 7. Running Tests

To execute the unit and contract tests:

```bash
py -m pytest -v
```

The tests verify:

- Discount rules and their expected behavior.
- Contract compliance between implementations.
- Correct order processing.
- Correct persistence and notification behavior.

## 8. Design Patterns

The project also demonstrates the use of the **Strategy Design Pattern**.

It is applied to:

- Discount strategies (`RemiseVIP`, `RemiseEtudiant`, `RemiseBlackFriday`).
- Payment strategies (`Carte`, `PayPal`, `Virement`).

This allows new behaviors to be introduced without changing the main order processing service.

## 9. Expected Benefits

Applying SOLID principles provides several benefits:

- **Maintainability:** Each component has a clear responsibility.
- **Extensibility:** New features can be introduced with minimal changes.
- **Testability:** Business logic can be tested without external infrastructure.
- **Flexibility:** Implementations can be replaced through common abstractions.
- **Reduced Coupling:** Components are less dependent on concrete implementations.

## 10. Scope and Limitations

This project is an educational simulation of an e-commerce order management system.

It uses an in-memory repository and console-based notifications. It does not integrate a real payment gateway, production database, or SMTP server.

The primary objective is to demonstrate software design principles rather than implement a complete commercial e-commerce platform.

---

**Project Purpose:** Practical implementation and demonstration of the five SOLID principles in Python.

**Category:** Software Engineering / Object-Oriented Programming / Software Design Principles