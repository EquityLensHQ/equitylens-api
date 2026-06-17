how to start local backend: 

docker run -p 8000:8000 --env-file .env equitylens-api
![alt text](image.png)

how to rebuilt docker image: 

docker build -t equitylens-api .