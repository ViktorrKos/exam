from flask import Flask, jsonify, request, render_template_string
from app.months import days_in_month, MonthNotFoundError

app = Flask(__name__)

PAGE = """
<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>Дні в місяці</title></head>
<body>
  <h2>Скільки днів у місяці?</h2>
  <form>
    <input name="month" placeholder="березень" value="{{ month }}">
    <input name="year" placeholder="рік (необов'язково)" value="{{ year }}">
    <button>Перевірити</button>
  </form>
  {% if result %}<p>{{ month }}: {{ result }} днів</p>{% endif %}
  {% if error %}<p style="color:red">Помилка: {{ error }}</p>{% endif %}
</body></html>
"""


@app.route("/")
def index():
    month = request.args.get("month", "")
    year = request.args.get("year", "")
    result, error = None, None
    if month:
        try:
            result = days_in_month(month, int(year) if year else None)
        except MonthNotFoundError as e:
            error = str(e)
        except ValueError:
            error = "Рік має бути числом"
    return render_template_string(PAGE, month=month, year=year, result=result, error=error)


@app.route("/api/days")
def api_days():
    month = request.args.get("month", "")
    year = request.args.get("year")
    try:
        days = days_in_month(month, int(year) if year else None)
    except MonthNotFoundError as e:
        return jsonify(error=str(e)), 404
    except ValueError:
        return jsonify(error="Рік має бути числом"), 400
    return jsonify(month=month, days=days)


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)