FROM python:3.11-slim

# Nmap සහ අවශ්‍ය පද්ධති මෙවලම් ස්ථාපනය කිරීම
RUN apt-get update && apt-get install -y \
    nmap \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Python dependencies ස්ථාපනය කිරීම
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ස්කෑනර් එන්ජිම කොපි කිරීම
COPY scanner.py .

# Container එක ආරම්භ කරන විට දුවන Command එක
ENTRYPOINT ["python", "scanner.py"]