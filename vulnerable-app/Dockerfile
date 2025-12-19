# VULNERABILITY: Using outdated base image
FROM python:3.7-slim

# VULNERABILITY: Running as root
WORKDIR /app

COPY requirements.txt .

# VULNERABILITY: Installing packages as root
RUN pip install -r requirements.txt

COPY app.py .

# VULNERABILITY: Exposing unnecessary ports
EXPOSE 5000 22 3306

# VULNERABILITY: No healthcheck
# VULNERABILITY: Running as root user
CMD ["python", "app.py"]
