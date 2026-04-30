# Food Order System

A command-line based food ordering system implemented in Python using OOP and several Design Patterns.

## Features

- Create and manage food orders
- Different food categories
- Multiple payment methods
- Modular and extensible architecture

# Design Patterns Used

This project demonstrates the use of several **Gang of Four (GoF)** design patterns.

### Singleton
Used for managing global configuration or shared instances such as CLI or system state.

### Factory Method
Responsible for creating individual food items such as:
- Pizza
- Burger
- Soup
- Salad
- Drinks
- Desserts

Each item is created through its corresponding factory class.

### Abstract Factory
Used for creating **meal packages** composed of multiple menu items, such as:

- Economic package
- Normal package
- Pro package
- Luxury package
- Breakfast packages

This allows creating consistent product families.

### Builder
Used to construct complex **Order** objects step-by-step by adding items or packages.

This separates the construction process from the final representation.

### Strategy
Used to handle **payment and pricing strategies**, for example:

- Online payment
- Cash payment
- Wallet payment
- Price processing strategies (tax / discount)

The algorithm can change at runtime without modifying the client code.

### Command
Used for implementing the **CLI command system** similar to Django's `manage.py`.

Each command is encapsulated in a separate class, such as:

- demo
- menu
- order-package
- test
- interactive CLI

---
# Project Structure
```text
food_order-system/
│
├── cli/
├── commands/
├── models/
├── patterns/
├── tests/
├── main.py
└── pyproject.toml


```

## Installation

clone the repository:
```bash
git clone https://github.com/MahdiAbedi1384/food-order-system.git/
cd ‫‪food-order-system‬‬
```
Install dependencies:
```bash
uv sync
```
if not installed uv:
```bash
pip install uv
```
or :
```bash
# on mac os or linux.
curl -LsSf https://astral.sh/uv/install.sh | sh
```
```bash
# On Windows.
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

and then:
```bash
uv python install
```

# Running the program in demo mode
```bash
uv run main.py demo
```
or:
```bash
python main.py demo
```
The demo command shows a complete example of the ordering process and how the system components interact.
# Running Tests
```bash
uv run main.py test
```
or:
```bash
python main.py test
```

# Running the CLI

The system provides a CLI interface implemented using the Command Pattern.
Example commands:
```bash
python main.py menu
python main.py order-package economic
python main.py cli
```
Interactive CLI mode allows users to:
```bash
menu
add pizza
add tea
add-package luxury
checkout
exit
```
CLI output example:
```text
Welcome to Food Order System CLI
Type 'help' to see available commands

> menu

Available Foods:
- pizza
- burger
- salad

Available Drinks:
- tea
- coffee

Available Desserts:
- cake

Available Packages:
- economic
- pro
- luxury

> add pizza
Pizza added to order.

> add tea
Tea added to order.

> add-package economic
Economic package added to order.

> checkout

Order Summary:
Pizza
Tea
Burger
Salad
Tea

Total Price: $23

Thank you for your order!

> exit
Goodbye!
```
# Test Coverage
The project includes comprehensive unit tests covering:

- Factory Method
- Abstract Factory
- Builder
- Strategy
- Models
- Coverage is above 90% across the core modules.

# Extending the System
The architecture is designed to be easily extensible.

Examples:

Add a new food item:

- Create a new factory in factory_method.py
- Implement the creation method
- The CLI can automatically discover new factories

Add a new pricing strategy:

- Create a new strategy class
- Implement the pricing algorithm
- Inject it into the price processor

# Requirements
- Python 3.10+
- uv (recommended) or pip
- pytest for testing

# Author
Mahdi Abedi \
Computer Science Student

