# Звіт до лабораторної роботи

## Тема: Тестування з бібліотекою pytest


### Мета роботи

Ознайомитися з бібліотекою `pytest` для автоматизованого тестування програм на Python, навчитися створювати тести, перевіряти винятки, використовувати параметризацію, fixtures, маркери та запускати тести за допомогою командного рядка.

---
![alt text](https://github.com/BobasB/it_college/raw/main/reports/pictures/logo-lit.jpg "ІТ Коледж")
    
## Виконання роботи
[![Manual workflow](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/manual.yml/badge.svg)](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/manual.yml)

[![Python application](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/python-app.yml/badge.svg)](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/python-app.yml)

[![codecov](https://codecov.io/github/MariaPetrashchuk/pytest_lab/graph/badge.svg?token=W4GRSA9LP6)](https://codecov.io/github/MariaPetrashchuk/pytest_lab)
### 1. Встановлення бібліотеки pytest

Для виконання лабораторної роботи було використано віртуальне середовище Python.

Бібліотеку `pytest` було встановлено за допомогою команди:

```bash
pip install pytest
```

Для перевірки встановлення виконано:

```bash
pytest --version
```

У результаті було отримано інформацію про встановлену версію бібліотеки `pytest`.

---

### 2. Створення тестів

Було створено файл `test_app.py`. Pytest автоматично знаходить файли, назви яких відповідають шаблону `test_*.py`, а тестові функції повинні починатися з `test_`.

Приклад простого тесту:

```python
def test_triangle_type():
    triangle = Figure("трикутник", 4)
    assert triangle.type == "трикутник"
```

За допомогою `assert` перевіряється відповідність фактичного результату очікуваному.

---

### 3. Перевірка винятків

Для перевірки неправильних значень використано `pytest.raises`.

```python
def test_invalid_length():
    with pytest.raises(AssertionError):
        Figure("квадрат", 0)
```

Тест перевіряє, що під час створення фігури з неправильною довжиною виникає виняток `AssertionError`.

---

### 4. Запуск тестів

Для запуску всіх тестів було використано команду:

```bash
pytest -v
```

Параметр `-v` дозволяє отримати детальну інформацію про виконання кожного тесту.

Успішне виконання тесту позначається:

```text
PASSED
```

а невдале:

```text
FAILED
```

**Результат виконання:**

```text
pytest -v

============================= test session starts =============================
collected tests
...
PASSED
PASSED
PASSED
...
============================== tests passed ==============================
```

![alt text](<Знімок екрана 2026-10-08 103534.png>)
`pytest -v`**

---

### 5. Параметризація тестів

Для перевірки всіх дозволених типів фігур було використано `pytest.mark.parametrize`.

```python
@pytest.mark.parametrize("figure", Figure.FIGURES)
def test_allowed_figure(figure):
    assert Figure(figure, 1).type == figure
```

Параметризація дозволяє виконати один тест для декількох наборів даних.

Таким чином не потрібно створювати окрему функцію для перевірки кожного типу фігури.

![alt text](<Знімок екрана 2026-10-08 103701.png>)дозволених фігур**

---

### 6. Створення fixture

Було створено fixture, яка повертає квадрат із довжиною сторони `10`.

```python
@pytest.fixture
def square():
    return Figure("квадрат", 10)
```

Після цього fixture можна передати безпосередньо в тест:

```python
def test_square_length(square):
    assert square.get_figure_length == 10
```

Pytest автоматично створює fixture та передає її результат у тест.

![alt text](<Знімок екрана 2026-10-08 103819.png>)

---

### 7. Fixture із залежністю

Було розглянуто можливість створення fixture, яка використовує іншу fixture.

```python
@pytest.fixture
def length():
    return 10


@pytest.fixture
def square(length):
    return Figure("квадрат", length)


def test_square_length(square):
    assert square.get_figure_length == 10
```

У цьому випадку fixture `square` залежить від fixture `length`.

Pytest сам визначає порядок їх створення.
![alt text](<Знімок екрана 2026-10-08 103744.png>)

---

### 8. Робота з тимчасовими файлами

Для роботи з тимчасовими файлами використовується вбудована fixture `tmp_path`.

Приклад:

```python
@pytest.fixture
def text_file(tmp_path):
    path = tmp_path / "result.txt"
    path.write_text("готово", encoding="utf-8")

    yield path

    path.unlink()


def test_text_file(text_file):
    assert text_file.read_text(encoding="utf-8") == "готово"
```

`tmp_path` створює окрему тимчасову папку для кожного тесту.

Після виконання тесту створений файл видаляється за допомогою:

```python
path.unlink()
```

---

### 9. Fixture з областю дії module

Було розглянуто використання параметра `scope`.

```python
@pytest.fixture(scope="module")
def allowed_figures():
    return Figure.FIGURES
```

Значення `scope="module"` означає, що fixture створюється один раз для всього тестового модуля.

Її можна використовувати в декількох тестах:

```python
def test_first(allowed_figures):
    assert "квадрат" in allowed_figures


def test_second(allowed_figures):
    assert "трикутник" in allowed_figures
```

---

### 10. Використання маркерів

Для групування тестів було використано маркер `unit`.

```python
@pytest.mark.unit
def test_triangle_type():
    triangle = Figure("трикутник", 4)
    assert triangle.type == "трикутник"
```

Маркер було зареєстровано у `pyproject.toml`:

```toml
[tool.pytest.ini_options]
markers = [
    "unit: швидкі юніт-тести",
    "slow: повільні тести"
]
```

Для запуску тільки тестів із маркером `unit` використовується:

```bash
pytest -m unit -v
```

![alt text](<Знімок екрана 2026-10-08 104347.png>)

---

### 11. Корисні команди pytest

Для роботи з тестами було розглянуто такі команди:

#### Перегляд знайдених тестів

```bash
pytest --collect-only
```

Команда показує тести, які pytest знайшов у проєкті, але не запускає їх.

#### Зупинка після першої помилки

```bash
pytest -x
```

Після першого невдалого тесту виконання припиняється.

#### Скорочений traceback

```bash
pytest --tb=short
```

Команда скорочує інформацію про помилку.

Також можна поєднати параметри:

```bash
pytest -x --tb=short
```

---

### 12. Навмисна помилка тесту

Для перевірки роботи pytest було навмисно змінено очікуване значення:

```python
def test_square_length(square):
    assert square.get_figure_length == 20
```

Фактична довжина дорівнює `10`, тому тест завершується зі статусом `FAILED`.

Після запуску:

```bash
pytest -x --tb=short
```

pytest зупиняє виконання після першої помилки та показує інформацію про причину невдалого тесту.

Після виправлення очікуваного значення тест знову проходить успішно.

![alt text](<Знімок екрана 2026-10-08 104642.png>)
---

## 13. Порівняння pytest та unittest

`unittest` є стандартною бібліотекою Python для написання тестів. При використанні `unittest` тести зазвичай створюються у класах, які успадковують `unittest.TestCase`.

Приклад `unittest`:

```python
import unittest


class TestFigure(unittest.TestCase):

    def test_triangle_type(self):
        triangle = Figure("трикутник", 4)
        self.assertEqual(triangle.type, "трикутник")
```

Аналогічний тест у `pytest`:

```python
def test_triangle_type():
    triangle = Figure("трикутник", 4)
    assert triangle.type == "трикутник"
```

Основні відмінності:

| unittest                                   | pytest                                 |
| ------------------------------------------ | -------------------------------------- |
| Використовуються класи `TestCase`          | Можна використовувати звичайні функції |
| Використовується `self.assertEqual()`      | Використовується звичайний `assert`    |
| Використовуються `setUp()` та `tearDown()` | Використовуються fixtures              |
| Менше можливостей параметризації           | Зручна параметризація                  |
| Входить до стандартної бібліотеки Python   | Встановлюється окремо                  |

`pytest` дозволяє писати більш короткі та зрозумілі тести, а fixtures і параметризація спрощують підготовку тестових даних.

---

## Результати виконання роботи

У ході лабораторної роботи було:

1. Встановлено бібліотеку `pytest`.
2. Створено файл `test_app.py`.
3. Створено прості тестові функції.
4. Виконано перевірку винятків за допомогою `pytest.raises`.
5. Створено параметризований тест.
6. Створено та використано fixture.
7. Розглянуто залежність однієї fixture від іншої.
8. Використано `tmp_path` для роботи з тимчасовими файлами.
9. Розглянуто `scope="module"`.
10. Створено маркер `unit`.
11. Виконано вибірковий запуск тестів.
12. Перевірено команди `--collect-only`, `-x` та `--tb=short`.
13. Навмисно створено помилку та перевірено її відображення.
14. Порівняно `pytest` та `unittest.TestCase`.

---

## Індивідуальне завдання

Було створено параметризований тест для всіх дозволених фігур:

```python
@pytest.mark.parametrize("figure", Figure.FIGURES)
def test_allowed_figure(figure):
    assert Figure(figure, 1).type == figure
```

Створено fixture для квадрата з довжиною сторони `10`:

```python
@pytest.fixture
def square():
    return Figure("квадрат", 10)
```

Також додано перевірку неправильного значення довжини:

```python
def test_invalid_length():
    with pytest.raises(AssertionError):
        Figure("квадрат", 0)
```

Таким чином було перевірено правильну роботу програми як із коректними, так і з некоректними даними.

---

# Висновок

Під час виконання лабораторної роботи було ознайомленоcя з бібліотекою `pytest` та її можливостями для автоматизованого тестування програм на Python.

**Що зроблено в роботі?**
Було встановлено бібліотеку `pytest`, створено тестові функції, перевірено правильні та неправильні значення, реалізовано параметризацію, fixtures і маркери.

**Чи досягнуто мети роботи?**
Так, мети роботи досягнуто. Було отримано практичні навички створення та запуску автоматизованих тестів за допомогою `pytest`.

**Які нові знання отримано?**
Було вивчено використання `assert`, `pytest.raises`, `pytest.mark.parametrize`, `pytest.fixture`, `yield`, `tmp_path`, `scope` та маркерів.

**Чи вдалося відповісти на всі питання завдання?**
Так, було розглянуто основні питання щодо використання бібліотеки `pytest` та її можливостей.

**Чи виконано всі завдання?**
Так, основні та додаткові завдання було виконано: створено параметризований тест, fixture, маркер `unit` та перевірено роботу pytest у випадку помилки.

**Чи виникли складності під час виконання завдань?**
Найбільшою складністю було зрозуміти принцип роботи fixtures та їхніх областей дії. Після опрацювання прикладів ці можливості стали зрозумілими.

**Чи подобається такий формат здачі роботи?**
Так, такий формат є зручним, оскільки дозволяє продемонструвати код, результати його виконання та додати скріншоти.

**Побажання для покращення:**
Було б корисно додати більше практичних прикладів та поступово ускладнювати завдання. Також корисно мати приклад повної структури тестового проєкту з файлами `test_app.py`, `conftest.py` та `pyproject.toml`.
