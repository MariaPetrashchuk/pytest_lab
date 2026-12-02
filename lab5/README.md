# Звіт до лабораторної роботи №5

## Тема: Автоматизація за допомогою GitHub Actions

### Мета роботи:

Навчитися працювати з GitHub Actions, створювати та налаштовувати робочі процеси, автоматизувати запуск програм і тестування, використовувати ручний запуск та запуск за розкладом, працювати з умовами виконання завдань та інтегрувати сервіс Codecov.

---

### Виконання роботи

#### 1. Створення першого робочого процесу з шаблону

Для виконання лабораторної роботи я використала створений раніше репозиторій pytest_lab на GitHub.

Перейшла у вкладку Actions, обрала шаблон Python application та натиснула Configure. Після цього відкрився файл python-app.yml, який містив налаштування автоматичного запуску тестування Python.

Зберегла файл у папці .github/workflows/ та виконала Commit changes.

Після створення робочого процесу він автоматично запустився та відобразився у вкладці Actions.

<img width="912" height="970" alt="image" src="https://github.com/user-attachments/assets/175fe9ea-429b-4537-9ce3-8f6b312e877f" />
<img width="917" height="547" alt="image" src="https://github.com/user-attachments/assets/c1c6e415-7225-4bb6-bb5d-cb4d60406786" />


Під час першого запуску виникла помилка, пов'язана з відсутністю бібліотеки Flask.

```
ModuleNotFoundError: No module named 'flask'
```
<img width="921" height="875" alt="image" src="https://github.com/user-attachments/assets/ffd864b4-93e8-4e43-abb7-22eeb5981cd7" />


#### 2. Редагування Workflow

Ознайомилася зі структурою файлу python-app.yml та призначенням його основних команд.

Внесла зміни до робочого процесу, додала встановлення необхідних бібліотек та налаштувала запуск програм і тестів із попередніх лабораторних робіт.

Робочий процес містить такі основні кроки:

- Checkout repository – отримання файлів репозиторію;
- Set up Python – налаштування середовища Python;
- Install dependencies – встановлення необхідних бібліотек;
- Run Python – запуск програми;
- Run unit tests – запуск модульних тестів;
- Run integration tests – запуск інтеграційних тестів;
- Run pytest tests – запуск тестів за допомогою pytest.

Після внесення змін робочий процес запустився повторно. Усі кроки виконалися успішно.

```
Status: Success
Total duration: 18s
```

<img width="1280" height="673" alt="image" src="https://github.com/user-attachments/assets/f391f443-4917-4eb1-ac12-84d8364d18bd" />

<img width="1280" height="670" alt="image" src="https://github.com/user-attachments/assets/0870948b-3ea3-4592-a531-5d2fe7714f7a" />


[Файл Python application](../.github/workflows/python-app.yml)

#### 3. Запуск робочого процесу вручну та за допомогою Cron

Створила новий файл manual.yml для ручного запуску робочого процесу.

Для налаштування ручного запуску використала директиву workflow_dispatch.

Також додала можливість передавання вхідного параметра з іменем користувача.

Під час запуску передала ім'я Maria та отримала наступний результат:

```
Hello, Maria!
```

Робочий процес завершився успішно за 13 секунд.

<img width="1280" height="571" alt="image" src="https://github.com/user-attachments/assets/1f63a5e6-c61f-47fd-a646-5239aabc411e" />


<img width="1280" height="601" alt="image" src="https://github.com/user-attachments/assets/8a3def4b-a089-4747-811f-9ec09c840f1a" />


Для налаштування запуску за розкладом скористалася онлайн-сервісом Crontab Guru.

Створила наступний Cron-вираз:

```yaml
schedule:
  - cron: '0 14 * * 5'
```

Цей вираз відповідає запуску робочого процесу щоп'ятниці о 14:00. За стандартним налаштуванням GitHub Actions час зазначається в UTC.

Ознайомилася з принципом формування розкладу автоматичного запуску. Фактичний запуск за розкладом не перевіряла.

<img width="703" height="641" alt="image" src="https://github.com/user-attachments/assets/03a2a854-4533-420d-9e1b-89df602976bc" />


#### 4. Створення кількох робочих процесів та завдань

У папці .github/workflows/ створила два окремі файли:

- python-app.yml;
- manual.yml.

У вкладці Actions відображаються два робочі процеси:

- Python application;
- Manual workflow.

У файлі manual.yml створила два окремі завдання:

1. Greeting Job – виведення привітання користувача.
2. Python Test Job – запуск тестування програми Python.

Запустила робочий процес вручну та отримала успішний результат виконання обох завдань.

<img width="447" height="437" alt="image" src="https://github.com/user-attachments/assets/b6ae0cfe-515c-4766-b17c-022736f7a18d" />

<img width="1280" height="676" alt="image" src="https://github.com/user-attachments/assets/9f9b18bd-7fe9-4c7f-b49a-f507d84b25b1" />


[Файл Manual workflow](../.github/workflows/manual.yml)

#### 5. Перевірка умов для запуску завдань або кроків

Для керування виконанням окремих кроків використала директиву if.

Налаштувала умову, за якої крок Send greeting виконується залежно від переданого імені користувача.

Під час першого запуску крок виконався та вивів привітання.

Під час другого запуску умова не виконалася, тому крок Send greeting було пропущено. Інші кроки продовжили виконуватися, а робочий процес завершився успішно.

Таким чином, перевірила можливість керування виконанням окремих кроків за допомогою умов.

<img width="1280" height="676" alt="image" src="https://github.com/user-attachments/assets/8ecb7046-2b4a-484e-8ccb-25636662c325" />


<img width="1280" height="665" alt="image" src="https://github.com/user-attachments/assets/9c6d1c31-b316-4588-9061-cdafc5891845" />


#### 6. Створення баджів та статусів

Для відображення результатів автоматичного тестування створила статусні баджі.

У вкладці Actions обрала робочий процес та скористалася функцією Create status badge.

Скопіювала згенерований Markdown-код та додала його до головного файлу README.md.

Створила баджі для двох робочих процесів:

[![Manual workflow](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/manual.yml/badge.svg)](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/manual.yml)

[![Python application](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/python-app.yml/badge.svg)](https://github.com/MariaPetrashchuk/pytest_lab/actions/workflows/python-app.yml)

Обидва баджі відображають статус passing, що свідчить про успішне виконання робочих процесів.


#### 7. Інтеграція з Codecov (додаткове завдання)

Для автоматичного аналізу покриття програмного коду тестами використала сервіс Codecov.

Перейшла на сайт Codecov та здійснила авторизацію за допомогою облікового запису GitHub.

Обрала репозиторій pytest_lab та налаштувала його інтеграцію із сервісом.


До робочого процесу Python application додала встановлення необхідних бібліотек, формування звіту покриття та його завантаження до Codecov.

Для формування звіту покриття використовуються команди:

```bash
coverage run -m unittest -v
coverage xml
```

Після збереження змін робочий процес автоматично запустився.

Усі основні кроки виконалися успішно, зокрема:

- Generate Coverage Report;
- Upload Coverage to Codecov.


Перейшла на сайт Codecov та перевірила отримані результати.

| Показник | Результат |
|---|---|
| Гілка репозиторію | main |
| Кількість рядків у звіті | 26 |
| Покрито рядків | 26 |
| Непокрито рядків | 0 |
| Покриття коду | 100% |
| Статус робочого процесу | Success |

Отриманий результат показав, що всі 26 рядків програмного коду, включених до звіту, були покриті тестами.
<img width="1280" height="670" alt="image" src="https://github.com/user-attachments/assets/aa9c9ec2-a581-4706-b025-a75a0148df62" />


Після цього створила бадж Codecov та додала його до головного файлу README.md.

У результаті на головній сторінці репозиторію відображаються три баджі:

- Manual workflow – passing;
- Python application – passing;
- Codecov – 100%.

<img width="452" height="190" alt="image" src="https://github.com/user-attachments/assets/1f2f3bab-b7ee-4239-b644-7acd4da00d0f" />


---

### Посилання на виконану роботу

- [Репозиторій GitHub](https://github.com/MariaPetrashchuk/pytest_lab)
- [GitHub Actions](https://github.com/MariaPetrashchuk/pytest_lab/actions)
- [Python application](../.github/workflows/python-app.yml)
- [Manual workflow](../.github/workflows/manual.yml)
- [Codecov](https://app.codecov.io/gh/MariaPetrashchuk/pytest_lab)

---

### Висновок:

Під час виконання лабораторної роботи я ознайомилася з можливостями GitHub Actions та навчилася створювати і налаштовувати робочі процеси для автоматизації запуску програм і тестування.

Навчилася працювати з файлами YAML, створювати декілька робочих процесів та завдань, передавати вхідні параметри, використовувати умови виконання кроків і формувати Cron-вирази.

Також виконала додаткове завдання з інтеграції сервісу Codecov. За результатами тестування отримала 100% покриття коду, включеного до звіту.

Під час виконання роботи виникла складність із відсутністю бібліотеки Flask, яку вдалося усунути шляхом зміни налаштувань робочого процесу.

Основної мети роботи досягнуто. Автоматичне та ручне тестування виконуються успішно. Фактичний запуск за розкладом окремо не перевіряла.

Такий формат здачі лабораторної роботи мені подобається, оскільки всі файли, результати тестування та звіти зберігаються в одному репозиторії. Для покращення роботи можна додати більше прикладів налаштування GitHub Actions та пояснення поширених помилок.
