FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends graphviz && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir graphviz==0.20.3 diagrams==0.24.4
WORKDIR /out
