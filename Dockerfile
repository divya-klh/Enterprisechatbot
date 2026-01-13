FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .
COPY chatbot ./chatbot
COPY tests ./tests
COPY main.py .
COPY run_tests.sh .

RUN pip install --upgrade pip \
    && pip install .[dev]

CMD ["python3", "main.py"]
