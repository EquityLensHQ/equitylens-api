how to start local backend: 

docker run -p 8000:8000 --env-file .env equitylens-api
![alt text](image.png)

how to rebuilt docker image: 

docker build -t equitylens-api .

----------

- A SQLAlchemy model represents a database table in Python.
- A Pydantic schema represents the shape of data going into or out of the API.

![alt text](image-1.png)