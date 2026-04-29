# Food Order System

A command-line based food ordering system implemented in Python using OOP and several Design Patterns.

## Features

- Create and manage food orders
- Different food categories
- Multiple payment methods
- Modular and extensible architecture

# Design Patterns Used

- Singleton - for system configuration or cli instance
- Factory / Abstract Factory - for creating different types of food
- Builder - for constructing complex orders
- Strategy - for payment methods (online, cash, etc.)
- Command - for CLI commands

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
# Running Tests
```bash
uv run main.py test
```
or:
```bash
python main.py test
```
