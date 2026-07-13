from decimal import Decimal
from uuid import uuid4

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.account import Account
from app.models.transaction import (
    Transaction,
    TransactionType,
    TransactionStatus
)

from app.schemas.transaction import (
    DepositRequest,
    WithdrawRequest,
    TransferRequest
)


class TransactionService:

    @staticmethod
    def generate_reference() -> str:
        return f"TXN-{uuid4().hex[:12].upper()}"

    @staticmethod
    async def get_account(
        db: AsyncSession,
        account_id: int
    ):

        result = await db.execute(
            select(Account).where(Account.id == account_id)
        )

        account = result.scalar_one_or_none()

        if account is None:
            raise HTTPException(
                status_code=404,
                detail="Account not found"
            )

        if account.status != "ACTIVE":
            raise HTTPException(
                status_code=400,
                detail="Account is not active."
            )

        return account

    @staticmethod
    async def deposit(
        db: AsyncSession,
        request: DepositRequest
    ):

        account = await TransactionService.get_account(
            db,
            request.account_id
        )

        before = Decimal(account.balance)

        after = before + request.amount

        account.balance = after

        txn = Transaction(
            transaction_reference=TransactionService.generate_reference(),
            transaction_type=TransactionType.DEPOSIT,
            amount=request.amount,
            balance_before=before,
            balance_after=after,
            description=request.description,
            status=TransactionStatus.SUCCESS,
            account_id=account.id
        )

        db.add(txn)

        await db.commit()

        await db.refresh(txn)

        return txn

    @staticmethod
    async def withdraw(
        db: AsyncSession,
        request: WithdrawRequest
    ):

        account = await TransactionService.get_account(
            db,
            request.account_id
        )

        before = Decimal(account.balance)

        if before < request.amount:
            raise HTTPException(
                status_code=400,
                detail="Insufficient funds."
            )

        after = before - request.amount

        account.balance = after

        txn = Transaction(
            transaction_reference=TransactionService.generate_reference(),
            transaction_type=TransactionType.WITHDRAW,
            amount=request.amount,
            balance_before=before,
            balance_after=after,
            description=request.description,
            status=TransactionStatus.SUCCESS,
            account_id=account.id
        )

        db.add(txn)

        await db.commit()

        await db.refresh(txn)

        return txn

    @staticmethod
    async def transfer(
        db: AsyncSession,
        request: TransferRequest
    ):

        if request.from_account_id == request.to_account_id:
            raise HTTPException(
                status_code=400,
                detail="Cannot transfer to the same account."
            )

        sender = await TransactionService.get_account(
            db,
            request.from_account_id
        )

        receiver = await TransactionService.get_account(
            db,
            request.to_account_id
        )

        sender_balance = Decimal(sender.balance)

        if sender_balance < request.amount:
            raise HTTPException(
                status_code=400,
                detail="Insufficient funds."
            )

        receiver_balance = Decimal(receiver.balance)

        sender.balance = sender_balance - request.amount

        receiver.balance = receiver_balance + request.amount

        txn = Transaction(
            transaction_reference=TransactionService.generate_reference(),
            transaction_type=TransactionType.TRANSFER,
            amount=request.amount,
            balance_before=sender_balance,
            balance_after=sender.balance,
            description=request.description,
            status=TransactionStatus.SUCCESS,
            account_id=sender.id,
            destination_account_id=receiver.id
        )

        db.add(txn)

        await db.commit()

        await db.refresh(txn)

        return txn

    @staticmethod
    async def get_transactions(
        db: AsyncSession
    ):

        result = await db.execute(
            select(Transaction).order_by(
                Transaction.created_at.desc()
            )
        )

        return result.scalars().all()

    @staticmethod
    async def get_transaction(
        db: AsyncSession,
        transaction_id: int
    ):

        result = await db.execute(
            select(Transaction).where(
                Transaction.id == transaction_id
            )
        )

        return result.scalar_one_or_none()