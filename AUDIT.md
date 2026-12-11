# Audit of my lab 20 API

Service: live auction

## Weak spots

1. SECRET_KEY has a default value written in app/auth.py.
2. GET /lots has no search.
3. GET /lots/{id}/bids has no limit and offset.
4. There is no route that shows statistics.
5. A bid can be lower than the start price.
