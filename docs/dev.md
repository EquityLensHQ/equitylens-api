how to start local backend: 

docker run -p 8000:8000 --env-file .env equitylens-api
![alt text](image.png)

how to rebuilt docker image: 

docker build -t equitylens-api .

----------

- A SQLAlchemy model represents a database table in Python.
- A Pydantic schema represents the shape of data going into or out of the API.

![alt text](image-1.png)

---

A dependency in FastAPI is a reusable piece of logic that your API routes require before execuring their main task. (Part of FastAPIs Dependency Injection system)

---

why my api design is professional: 

![alt text](image-2.png)

---

When to create schemas: 

    - Create schemas for things crossing service/API boundaries
    - Create schemas for final outputs


--- 

Import design decision for Market Overview ETFs: 

![N API calls](image-3.png)
![solution for api calls](image-4.png)