FROM python:3.12-slim AS socle

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /atelier

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

EXPOSE 8888

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]

FROM socle AS orchestration
RUN pip install --no-cache-dir "prefect>=3.9,<4"

# Le dernier étage est celui du démarrage standard.
FROM socle AS atelier
