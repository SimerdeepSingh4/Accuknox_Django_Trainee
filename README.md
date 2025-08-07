# Accuknox Django Trainee - Coding Assignment

This project contains solutions to the assignment questions provided for the Django Trainee role.

---

## 📁 Folder Structure
```
Accuknox_Django_Trainee/
|
├── custom_class/
│ ├── rectangle.py ← Code for Rectangle custom class
│ └── README.md ← How to run and output
├── Django_Signal/
| ├── config
│ ├── signals_demo/
│ │ ├── init.py
│ │ ├── models.py
│ │ └── apps.py
│ ├── db.sqlite3
│ ├── manage.py
│ └── README.md ← Explanation and output of first 3 questions
│
└── README.md ← This file
```
---

## 🧠 Question Summary

### Topic: Django Signals
`Question 1:` By default are django signals executed synchronously or asynchronously? Please support your answer with a code snippet that conclusively proves your stance. The code does not need to be elegant and production ready, we just need to understand your logic.

`Question 2:` Do django signals run in the same thread as the caller? Please support your answer with a code snippet that conclusively proves your stance. The code does not need to be elegant and production ready, we just need to understand your logic.

`Question 3:` By default do django signals run in the same database transaction as the caller? Please support your answer with a code snippet that conclusively proves your stance. The code does not need to be elegant and production ready, we just need to understand your logic.

### ✅ Topic: Custom Classes in Python

`Description:` You are tasked with creating a `Rectangle` class with the following requirements:

1. An instance of the Rectangle class requires `length:int` and `width:int` to be initialized.

2. We can iterate over an instance of the Rectangle class

3. When an instance of the Rectangle class is iterated over, we first get its length in the format: `{'length': <VALUE_OF_LENGTH>}` followed by the width `{width: <VALUE_OF_WIDTH>}`

---

## ▶️ How to Run Each Section

### 1. Django Signal Questions

Go to `Django_Signal` folder and run:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py shell
```
Then in the shell:

```python
from signals_demo.models import Item
Item.objects.create(name="Laptop")
```


### 2. Custom Class (Rectangle)
Go to custom_class folder and run:

```bash
python rectangle.py
```
---

### 📌 Final Notes

The first three Django Signal questions are implemented and explained in the Django_Signal/ folder.

- The custom class question is implemented in the custom_class/ folder.

- All code has been written with clarity and simplicity for ease of understanding and evaluation.

- If you have any questions or need further clarification, feel free to reach out. Thank you for the opportunity!

---

Thank you for taking the time to review my submission. Please feel free to reach out if any clarification is needed.
---