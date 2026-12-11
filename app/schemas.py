from pydantic import BaseModel, ConfigDict, Field


class UserIn(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=8, max_length=128)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class LotIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    start_price: int = Field(ge=0)


class LotPatch(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    start_price: int | None = Field(default=None, ge=0)


class LotOut(BaseModel):
    id: int
    title: str
    start_price: int
    owner: str


class BidIn(BaseModel):
    amount: int = Field(gt=0)


class BidOut(BaseModel):
    type: str
    id: int
    author: str
    amount: int


def lot_out(lot) -> dict:
    return {"id": lot.id, "title": lot.title, "start_price": lot.start_price, "owner": lot.owner.name}


def bid_out(bid) -> dict:
    return {"type": "bid", "id": bid.id, "author": bid.user.name, "amount": bid.amount}
