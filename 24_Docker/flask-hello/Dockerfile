# Базовый образ: официальный образ Python 3.12 на Debian (slim — компактнее полного)
FROM python:3.12-slim

# Рабочая директория внутри контейнера
WORKDIR /app

# Сначала копируем только список зависимостей: этот слой кэшируется,
# и pip не запускается заново при каждом изменении кода
COPY requirements.txt .

# Зависимости ставим одним слоем RUN; --no-cache-dir не хранит кэш pip (образ меньше)
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Копируем код приложения
COPY app.py .

# Приложение слушает порт 5000
EXPOSE 5000

# Запуск через CMD (exec-форма): команду можно переопределить при docker run
CMD ["python", "app.py"]
