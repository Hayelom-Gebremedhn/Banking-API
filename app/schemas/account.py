from pydantic import BaseModel, ConfigDict
from typing import Optional



class AccountCreate(BaseModel):

    account_number: str

    account_type: str

    currency: str = "ETB"

    customer_id: int

class AccountUpdate(BaseModel):

    account_type: Optional[str] = None

    currency: Optional[str] = None

    status: Optional[str] = None



class AccountResponse(BaseModel):

    id: int

    account_number: str

    account_type: str

    currency: str

    balance: float

    status: str

    customer_id: int


    model_config = ConfigDict(
        from_attributes=True
    )