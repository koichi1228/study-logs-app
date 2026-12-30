# 1. Start from an official, lightweight Python Linux image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy ONLY the shopping list first and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy your application code (main.py, etc.)
COPY main.py .

# 5. Document that the container listens on port 8000
EXPOSE 8000

# 6. Start Uvicorn when the container launches
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]