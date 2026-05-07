FROM python:3.11-slim

WORKDIR /soc-ioc-enrichment-pipeline

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY db/ db/
COPY sample_data/ sample_data/
COPY scripts/ scripts/

RUN chmod +x scripts/run.sh

CMD ["./scripts/run.sh"]
