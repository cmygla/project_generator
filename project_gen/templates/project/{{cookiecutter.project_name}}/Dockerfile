FROM python:latest

RUN pip install poetry

COPY pyproject.toml poetry.lock* ./
COPY . .

RUN poetry install

CMD ["poetry", "run", "pytest", "/tests"]
