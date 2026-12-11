title-b
# Audit B

# Audit A
 main

Service: live auction (`/lots`, `/lots/{id}/bids`)

| Test file | Passed | Failed |
|---|---|---|
| test_1_basics.py | | |
| test_2_database.py | | |
| test_3_users.py | | |
| test_4_live.py | | |

## Weak spots

1. `SECRET_KEY` has a default value written in `app/auth.py` (`dev-secret-change-me`). Anyone who reads the code can forge a token if the real key is not set.
2. `GET /lots` has no search: to find a lot you have to download the whole list.
3. `GET /lots/{id}/bids` returns every bid, with no `limit` and `offset`.
4. There is no route that shows how many lots and bids exist.
5. A bid only has to be more than 0: it can be lower than the start price or than the current highest bid.
