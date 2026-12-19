"""flask-hello — маленькое веб-приложение для задания по Docker."""
from datetime import datetime

from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    now = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    return f"""
    <h1>Привет из Docker-контейнера!</h1>
    <p>Приложение <b>flask-hello</b> работает внутри контейнера.</p>
    <p>Текущее время сервера: {now} (обновите страницу — время изменится).</p>
    """


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    # host="0.0.0.0" обязателен для Docker: по умолчанию Flask слушает
    # 127.0.0.1, и контейнер не отдаст страницу наружу через проброс портов.
    app.run(host="0.0.0.0", port=5000)
