FROM python:3.14-slim

WORKDIR /app
COPY pyproject.toml requirements.lock ./
COPY src ./src
RUN python -m pip install --no-cache-dir -r requirements.lock \
    && python -m pip install --no-cache-dir --no-deps .

EXPOSE 8000
CMD ["uvicorn", "filechecker.api.app:app", "--host", "0.0.0.0", "--port", "8000"]

