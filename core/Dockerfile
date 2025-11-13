FROM python:3.9-slim

# Install system dependencies
RUN apt-get update && \
    apt-get install -y \
        ffmpeg \
        && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy Python scripts
COPY manual_processor.py .
COPY generate_video.py .

# Create input and output directories
RUN mkdir -p /app/input/songs /app/input/photos /app/output /app/temp

# Make scripts executable
RUN chmod +x *.py

# Set entrypoint to manual processor
ENTRYPOINT ["python", "manual_processor.py"]
