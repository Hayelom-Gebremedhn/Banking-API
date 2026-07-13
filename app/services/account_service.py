from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from app.models.account import Account
from app.models.customer import Customer
from app.schemas.account import AccountCreate, AccountUpdate


class AccountService:

    @staticmethod
    async def create_account(
        db: AsyncSession,
        account: AccountCreate
    ):
        # Verify customer exists
        result = await db.execute(
            select(Customer).where(Customer.id == account.customer_id)
        )

        customer = result.scalar_one_or_none()

        if customer is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        new_account = Account(**account.model_dump())

        db.add(new_account)

        await db.commit()
        await db.refresh(new_account)

        return new_account

    @staticmethod
    async def get_accounts(
        db: AsyncSession
    ):
        result = await db.execute(select(Account))
        return result.scalars().all()

    @staticmethod
    async def get_account(
        db: AsyncSession,
        account_id: int
    ):
        result = await db.execute(
            select(Account).where(Account.id == account_id)
        )

        return result.scalar_one_or_none()

    @staticmethod
    async def update_account(
        db: AsyncSession,
        account_id: int,
        account_update: AccountUpdate
    ):
        account = await AccountService.get_account(
            db,
            account_id
        )

        if account is None:
            return None

        update_data = account_update.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(account, key, value)

        await db.commit()
        await db.refresh(account)

        return account