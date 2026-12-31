
# Step 1: Use lightweight Python base image
FROM python:3.11-slim

# Step 2: Set working directory
WORKDIR /app

# Step 3: Disable Python bytecode and enable logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Step 4: Install dependencies first
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy application files
COPY app/ ./app/
COPY sites.yaml .

# Step 6: Create non-root user
RUN useradd --system --uid 10001 --no-create-home appuser

# Step 7: Run as non-root user
USER 10001

# Step 8: Expose application port
EXPOSE 5000

# Step 9: Start application
CMD ["python", "app/app.py"]
