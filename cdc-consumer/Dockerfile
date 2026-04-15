FROM python:3.10

WORKDIR /app
COPY . .

RUN pip install psycopg2-binary requests faker

CMD ["python", "-u", "app.py"]