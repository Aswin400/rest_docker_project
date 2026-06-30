FROM python:3.14.4-slim

WORKDIR /app

COPY requriments.txt .

RUN pip install --no-cache-dir -r requriments.txt

COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
