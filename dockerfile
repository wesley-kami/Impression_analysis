FROM python:3.11-slim

ARG INSTALL_TORCH=""

WORKDIR /app

# Install minimal system deps needed by some Python packages
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        ca-certificates \
        git \
        libgomp1 \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p files  # Ensure files directory exists

# Copy requirements and install Python deps
COPY requirements.txt .

# Upgrade pip and install requirements. Use --prefer-binary to avoid building from source when wheels are available.
RUN python -m pip install --upgrade pip setuptools wheel \
		&& PIP_DEFAULT_TIMEOUT=1000 pip install --no-cache-dir --prefer-binary -r requirements.txt

# Optional: install torch from official PyTorch index if requested at build time
RUN if [ "$INSTALL_TORCH" = "cpu" ]; then \
			pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu "torch==2.2.0"; \
		elif [ "$INSTALL_TORCH" = "cu118" ]; then \
			pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cu118 "torch==2.2.0+cu118"; \
		else \
			echo "Skipping torch installation (set BUILD ARG INSTALL_TORCH=cpu or cu118 to enable)"; \
		fi

# First, copy only the reviews.json file if it exists
# COPY files/reviews.json /app/files/reviews.json || true

RUN if [ -f files/reviews.json ]; then cp files/reviews.json /app/files/reviews.json; fi

# Then copy the rest of the project files
COPY . .

# Ensure scripts are executable and setup files directory
RUN chmod +x utils/manage_reports.sh || true \
    && mkdir -p /app/files \
    # Create default reviews.json only if it doesn't exist
    && if [ ! -f /app/files/reviews.json ]; then \
         echo '[{"review_id":REV_001 ,"review_text": "Exemple de commentaire"}]' > /app/files/reviews.json; \
       fi

# Create a non-root user for running the app
RUN useradd --create-home --shell /bin/bash appuser \
    && chown -R appuser:appuser /app \
    && chmod 777 /app/files \
    && chmod 666 /app/files/reviews.json

USER appuser

CMD ["python", "main.py"]