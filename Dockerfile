FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Initialize git and DVC if not already done
RUN git config --global user.email "user@example.com" && \
    git config --global user.name "DVC User" && \
    git config --global init.defaultBranch main

CMD ["/bin/bash"]