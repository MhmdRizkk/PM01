*This project has been created as part of the 42 curriculum by morizk.*

# Growing Code – Python Fundamentals

## Description

This project introduces the fundamentals of Python programming through a series of small exercises built around a garden theme.

The objectives are to understand:

- Variables and type annotations
- Classes and objects
- Methods and instance state
- Iteration (loops)
- Input validation and conditional statements
- Inheritance and polymorphism
- Advanced OOP (class variables, static methods, class methods, nested classes)

Each exercise is implemented in a separate file and contains only the requested code, as required by the subject.

---

## Exercises

| Exercise | File | Concepts |
|----------|------|----------|
| ex00 | `ft_garden_intro.py` | Variables, type annotations, basic output |
| ex01 | `ft_garden_data.py` | Classes, objects, instance methods |
| ex02 | `ft_plant_growth.py` | Mutating state with methods, loops |
| ex03 | `ft_plant_factory.py` | Collections, iteration, factory pattern |
| ex04 | `ft_garden_security.py` | Input validation, conditional statements |
| ex05 | `ft_plant_types.py` | Inheritance, polymorphism, method overriding |
| ex06 | `ft_garden_analytics.py` | Class variables, static/class methods, nested classes |

---

## Instructions

### Requirements

- Python 3.10+
- flake8

Check Python version:

```bash
python3 --version
```

Install flake8:

```bash
pip install flake8
```

---

### Running an exercise

```bash
python3 ex00/ft_garden_intro.py
```

Replace `ex00` and the filename with the exercise you want to run.

---

### Linting

Each file must pass flake8 with no errors:

```bash
flake8 ex00/ft_garden_intro.py
```

To check all exercises at once:

```bash
flake8 ex*/
```
