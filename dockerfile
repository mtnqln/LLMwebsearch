FROM python:3.14-slim-bookworm
WORKDIR /usr/local/app

# dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# source code
COPY src ./src
COPY main.py ./
EXPOSE 5000

# Copying obscura; Install it if it is not present, see README
COPY obscura obscura-worker ./

RUN useradd app
RUN chown app ./
RUN chmod u+rwx ./
USER app

CMD ["python","main.py"]
