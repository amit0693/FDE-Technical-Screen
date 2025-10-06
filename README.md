# Thoughtful Robotics – Package Sorting System

This project implements an automated **package sorting function** for Thoughtful’s robotic dispatch arm.  
It determines whether a package should be sent to the **STANDARD**, **SPECIAL**, or **REJECTED** stack based on its **volume** and **mass**.

---

## 🚀 Features

- Classifies packages into three categories:
    - **STANDARD** – Not bulky and not heavy
    - **SPECIAL** – Either bulky or heavy
    - **REJECTED** – Both bulky and heavy
- Uses a clear, maintainable design.
- Includes a full `unittest` suite for validation.

---

## ⚙️ Requirements

- Python 3.8+
- No external dependencies

---

## 🧠 Logic

| Condition | Description | Stack |
|------------|-------------|--------|
| Bulky if `volume >= 1,000,000 cm³` **or** any dimension ≥ 150 cm | Large size | SPECIAL |
| Heavy if `mass >= 20 kg` | High mass | SPECIAL |
| Both bulky **and** heavy | Unmanageable | REJECTED |
| Neither bulky nor heavy | Normal | STANDARD |

---

## 🧩 Example

```python
from sort import sort

print(sort(50, 50, 50, 10))     # STANDARD
print(sort(150, 50, 50, 10))    # SPECIAL
print(sort(50, 50, 50, 25))     # SPECIAL
print(sort(200, 200, 200, 25))  # REJECTED
print(sort(100, 100, 100, 10))  # SPECIAL
