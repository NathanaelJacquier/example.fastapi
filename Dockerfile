FROM python:3.14.0

WORKDIR /usr/src/app

COPY requirements.txt ./

RUN apt-get update && apt-get install -y postgresql-client

RUN pip install -r requirements.txt 

COPY . .   

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

