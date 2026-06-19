(market_data.py)
the structure of OHLCV data from yfinance after cleaning is : 
![OHLCV DataFrame](image.png)
so I want my local market data wherehouse table to have similar structure


Database Table Creation Flow (SQLAlchemy + NeonDB)
![DB Creation](image-1.png)

When we are inserting stock price data into the database this is the flow: 
![price data flow](image-2.png)

Flow of Upsert data in stock_prices table 
![upsert flow](image-3.png)

----
what auth endpoint should do: 

![alt text](image-4.png)

----

flow for login: 

![login-flow](image-5.png)

-----

API Design for watchlist: 

![alt text](image-6.png)

---

When Calling Watchlist from frontend, you must pass the token: 

![alt text](image-7.png)