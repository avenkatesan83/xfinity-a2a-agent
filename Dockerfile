FROM python:3.13-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir "google-adk[a2a]" -r requirements.txt

# --- THE AGGRESSIVE FIX ---
# Instead of symlinks or PYTHONPATH, we physically copy the nested a2a 
# package to the top level site-packages so Python CANNOT miss it.
RUN cp -r /usr/local/lib/python3.13/site-packages/google/adk/a2a /usr/local/lib/python3.13/site-packages/a2a

COPY . .

# Use JSON format for CMD to properly handle the port variable
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8080}"]