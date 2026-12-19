# flask-hello

Маленькое веб-приложение на Python/Flask для задания по Docker.

- `/` — страница с приветствием и текущим временем сервера;
- `/health` — JSON `{"status": "ok"}` для проверки живости.

## Запуск без Docker

```bash
pip install -r requirements.txt
python app.py          # слушает http://localhost:5000
```

## Запуск в Docker

```bash
docker build -t flask-hello:1.0 .
docker run -d --name flask-hello -p 8080:5000 flask-hello:1.0
```

Открыть в браузере: http://localhost:8080

Проверка:

```bash
docker ps
docker logs flask-hello
curl http://localhost:8080/health
```

Остановка и удаление:

```bash
docker stop flask-hello && docker rm flask-hello
```
