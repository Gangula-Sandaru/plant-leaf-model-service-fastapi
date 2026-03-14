FROM python:3.10

# Set working directory
WORKDIR /code

# Copy project files
COPY . /code

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# HuggingFace Spaces uses port 7860
EXPOSE 7860

# Run FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7860"]
