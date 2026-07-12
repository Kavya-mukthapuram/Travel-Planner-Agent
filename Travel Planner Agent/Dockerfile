FROM python:3.11-slim

WORKDIR /app

# Copy dependencies first for layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY . .

# Don't run as root
RUN useradd -m -u 1001 voyager && chown -R voyager:voyager /app
USER voyager

EXPOSE 5000

# Production: Gunicorn with 4 workers, 120s timeout for AI calls
CMD ["gunicorn", \
     "--workers", "4", \
     "--bind", "0.0.0.0:5000", \
     "--timeout", "120", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "--log-level", "info", \
     "app:app"]
