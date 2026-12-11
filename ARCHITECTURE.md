# Architecture

## Service

- Name: Live auction
- In one sentence: people put lots up for sale, place bids, and everyone watching a lot sees new bids at once.
- Who uses it: sellers who create lots, and buyers who watch a lot and bid on it.

## Diagram

Client, routers, tables with their links, and the WebSocket room. Arrows show who calls whom.

- Link: https://excalidraw.com/
- Picture: `docs/diagram.png`

![diagram](docs/diagram.png)

## Tables

### users

| Column | Type | Note |
|---|---|---|
| id | int | primary key |
| name | str | unique |
| password_hash | str | never the password |

### lots (items)

| Column | Type | Note |
|---|---|---|
| id | int | primary key |
| title | str | what is for sale |
| start_price | int | starting price, 0 or more |
| owner_id | int | users.id |

### bids (actions)

| Column | Type | Note |
|---|---|---|
| id | int | primary key, newer bid has a bigger id |
| amount | int | more than 0 |
| lot_id | int | lots.id |
| user_id | int | users.id |

## Routes

| Method | Path | Token | Answers | Lesson |
|---|---|---|---|---|
| GET | /health | no | 200 | 1 |
| POST | /lots | yes | 201, 401, 422 | 1 |
| GET | /lots | no | 200 (`limit`, `offset`) | 1 |
| GET | /lots/{id} | no | 200, 404 | 1 |
| PATCH | /lots/{id} | yes, owner only | 200, 401, 403, 404 | 1 |
| DELETE | /lots/{id} | yes, owner only | 204, 401, 403, 404 | 1 |
| POST | /lots/{id}/bids | yes | 201, 401, 404, 422 | 2 |
| GET | /lots/{id}/bids | no | 200 oldest first, 404 | 2 |
| POST | /users | no | 201, 409, 422 | 3 |
| POST | /auth/token | no | 200, 401 | 3 |
| GET | /users/me | yes | 200, 401 | 3 |
| WS | /ws/lots/{id}?token=... | yes, in the query | accepted, or closed with 1008 | 4 |

## WebSocket events

| type | Sent to | Fields |
|---|---|---|
| history | the newcomer only | `bids`: the last 20 bids, oldest first |
| join | everyone in the room | `user`, `online` |
| leave | everyone in the room | `user`, `online` |
| bid | everyone in the room | `id`, `author`, `amount` |
| error | the sender only | `detail` |

## Files

| File | What is in it |
|---|---|
| app/main.py | creates the app, the tables, includes the routers, `/health` |
| app/database.py | `engine`, `SessionLocal`, `Base`, `get_db` |
| app/models.py | tables `users`, `lots`, `bids` |
| app/schemas.py | request and response models, `lot_out`, `bid_out` |
| app/auth.py | password hash, JWT token, `get_current_user` |
| app/realtime.py | `ConnectionManager`: one room for each lot |
| app/routers/users.py | `/users`, `/auth/token`, `/users/me` |
| app/routers/lots.py | routes of `/lots` |
| app/routers/bids.py | routes of `/lots/{id}/bids` |
| app/routers/live.py | the WebSocket route |
