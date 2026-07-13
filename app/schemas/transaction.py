from decimal import Decimal
from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class TransactionType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"
    TRANSFER = "TRANSFER"


class TransactionStatus(str, Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


# ----------------------------
# Deposit Request
# ----------------------------
class DepositRequest(BaseModel):

    account_id: int

    amount: Decimal = Field(
        gt=0,
        decimal_places=2
    )

    description: Optional[str] = None


# ----------------------------
# Withdraw Request
# ----------------------------
class WithdrawRequest(BaseModel):

    account_id: int

    amount: Decimal = Field(
        gt=0,
        decimal_places=2
    )

    description: Optional[str] = None


# ----------------------------
# Transfer Request
# ----------------------------
class TransferRequest(BaseModel):

    from_account_id: int

    to_account_id: int

    amount: Decimal = Field(
        gt=0,
        decimal_places=2
    )

    description: Optional[str] = None


# ----------------------------
# Transaction Response
# ----------------------------
class TransactionResponse(BaseModel):

    id: int

    transaction_reference: str

    transaction_type: TransactionType

    amount: Decimal

    balance_before: Decimal

    balance_after: Decimal

    description: Optional[str]

    status: TransactionStatus

    account_id: int

    destination_account_id: Optional[int]

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# ----------------------------
# Transaction History
# ----------------------------
class TransactionHistory(BaseModel):

    id: int

    transaction_reference: str

    transaction_type: TransactionType

    amount: Decimal

    status: TransactionStatus

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )