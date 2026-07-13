from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.schemas.transaction import (
    DepositRequest,
    WithdrawRequest,
    TransferRequest,
    TransactionResponse,
    TransactionHistory
)

from app.services.transaction_service import TransactionService


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


# -------------------------------------
# Deposit
# -------------------------------------
@router.post(
    "/deposit",
    response_model=TransactionResponse,
    status_code=201
)
async def deposit(
    request: DepositRequest,
    db: AsyncSession = Depends(get_db)
):

    return await TransactionService.deposit(
        db,
        request
    )


# -------------------------------------
# Withdraw
# -------------------------------------
@router.post(
    "/withdraw",
    response_model=TransactionResponse,
    status_code=201
)
async def withdraw(
    request: WithdrawRequest,
    db: AsyncSession = Depends(get_db)
):

    return await TransactionService.withdraw(
        db,
        request
    )


# -------------------------------------
# Transfer
# -------------------------------------
@router.post(
    "/transfer",
    response_model=TransactionResponse,
    status_code=201
)
async def transfer(
    request: TransferRequest,
    db: AsyncSession = Depends(get_db)
):

    return await TransactionService.transfer(
        db,
        request
    )


# -------------------------------------
# Get All Transactions
# -------------------------------------
@router.get(
    "",
    response_model=list[TransactionHistory]
)
async def get_transactions(
    db: AsyncSession = Depends(get_db)
):

    return await TransactionService.get_transactions(
        db
    )


# -------------------------------------
# Get Transaction By ID
# -------------------------------------
@router.get(
    "/{transaction_id}",
    response_model=TransactionResponse
)
async def get_transaction(
    transaction_id: int,
    db: AsyncSession = Depends(get_db)
):

    transaction = await TransactionService.get_transaction(
        db,
        transaction_id
    )

    if transaction is None:

        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return transaction