# 1. Start from a lightweight Python base image
FROM python:3.10-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the requirements file first (this helps Docker caching)
COPY requirements.txt .

# 4. Install the Python dependencies
RUN pip install --no-cache-dir --timeout=120 -r requirements.txt

# 5. Copy the rest of your application code
COPY app.py .

# 6. Expose the port Streamlit runs on
EXPOSE 8501

# 7. Define the command to run when the container starts
# We use --server.address=0.0.0.0 to make it accessible outside the container
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]