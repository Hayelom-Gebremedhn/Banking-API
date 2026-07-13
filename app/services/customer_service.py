from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate


class CustomerService:

    @staticmethod
    async def create_customer(
        db: AsyncSession,
        customer: CustomerCreate
    ):

        new_customer = Customer(
            **customer.model_dump()
        )

        db.add(new_customer)

        await db.commit()
        await db.refresh(new_customer)

        return new_customer


    @staticmethod
    async def get_all_customers(
        db: AsyncSession
    ):

        result = await db.execute(
            select(Customer)
        )

        customers = result.scalars().all()

        return customers


    @staticmethod
    async def get_customer(
        db: AsyncSession,
        customer_id: int
    ):

        result = await db.execute(
            select(Customer)
            .where(Customer.id == customer_id)
        )

        return result.scalar_one_or_none()


    @staticmethod
    async def update_customer(
        db: AsyncSession,
        customer_id: int,
        customer: CustomerUpdate
    ):

        db_customer = await CustomerService.get_customer(
            db,
            customer_id
        )

        if not db_customer:
            return None


        update_data = customer.model_dump(
            exclude_unset=True
        )


        for key, value in update_data.items():
            setattr(
                db_customer,
                key,
                value
            )


        await db.commit()
        await db.refresh(db_customer)

        return db_customer



    @staticmethod
    async def delete_customer(
        db: AsyncSession,
        customer_id: int
    ):

        customer = await CustomerService.get_customer(
            db,
            customer_id
        )

        if not customer:
            return False


        await db.delete(customer)

        await db.commit()

        return True