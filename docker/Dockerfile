FROM python:3.11

WORKDIR /code/src

COPY requirements.txt /code/requirements.txt

RUN pip install --upgrade pip
RUN pip3 install --no-cache-dir --upgrade -r /code/requirements.txt

COPY src /code/src
COPY entrypoint.sh /code/src

RUN chmod a+x entrypoint.sh
CMD ["./entrypoint.sh"]
