# exam-days — кількість днів у місяці

Веб-застосунок на Flask, який за назвою місяця повертає кількість днів у ньому.
Якщо вказати неіснуючий місяць, програма генерує виняток `MonthNotFoundError`
(у вебі це відповідь 404 з повідомленням про помилку).

Для лютого можна додатково вказати рік, щоб врахувати високосний рік.
Якщо рік не вказано, використовується 2025 (лютий = 28 днів).

## Можливості

- Веб-сторінка з формою: введіть місяць (наприклад, `березень`) і за потреби рік.
- JSON API: `GET /api/days?month=лютий&year=2024` → `{"month": "лютий", "days": 29}`
- Перевірка стану сервісу: `GET /health`
- Помилки: неіснуючий місяць → 404, некоректний рік → 400

## Технології

Python 3.12, Flask, Gunicorn, pytest, Docker (база alpine), Jenkins, Docker Hub.

## Структура проєкту

```
app/
  main.py        # Flask-застосунок (сторінка та API)
  months.py      # логіка: days_in_month() і MonthNotFoundError
tests/
  test_app.py    # модульні та функціональні тести
Dockerfile       # збірка образу
Jenkinsfile      # CI/CD-конвеєр
requirements.txt # залежності
```

## Запуск локально

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```

Застосунок буде доступний на http://localhost:5000

## Запуск у Docker

Готовий образ береться з Docker Hub:

```
docker run -d --name exam-days -p 5000:5000 vkdevinfo/exam-days:latest
```

Або можна зібрати образ самостійно:

```
docker build -t vkdevinfo/exam-days .
docker run -d --name exam-days -p 5000:5000 vkdevinfo/exam-days
```

## Тестування

```
python -m pytest -v
```

- **Модульні тести** перевіряють функцію `days_in_month`: місяці з 31 і 30 днями,
  лютий у високосному році, виняток для неіснуючого місяця.
- **Функціональні тести** працюють за принципом «чорної скриньки»: тестовий клієнт
  Flask надсилає HTTP-запити до `/api/days` і перевіряє код відповіді та результат
  (200 для правильного місяця, 404 для неіснуючого).

## CI/CD (Jenkins)

Конвеєр описаний у `Jenkinsfile` і запускається з репозиторію GitHub:

1. **Build** — збірка Docker-образу (база `alpine:3.20`, залежності з `requirements.txt`).
2. **Test** — запуск `pytest` усередині контейнера.
3. **Push to Docker Hub** — публікація образу `vkdevinfo/exam-days` з тегами
   `latest` та номером збірки.
4. **Deploy** — запуск контейнера у фоновому режимі на порту 5000.

Дані для входу в Docker Hub зберігаються в Jenkins Credentials (`dockerhub-creds`),
у репозиторії їх немає.

## Робота з git

Гілка `main` містить стабільний код. Нові функції розробляються в окремих гілках
і зливаються через pull request.
