from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.core.database import Base


class Account(Base):

    __tablename__ = "accounts"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    account_number = Column(
        String(20),
        unique=True,
        nullable=False
    )


    account_type = Column(
        String(20),
        nullable=False
    )


    currency = Column(
        String(3),
        default="ETB"
    )


    balance = Column(
        Numeric(12,2),
        default=0
    )


    status = Column(
        String(20),
        default="ACTIVE"
    )


    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )


    customer = relationship(
        "Customer",
        back_populates="accounts"
    )

    transactions = relationship(
      "Transaction",
       back_populates="account",
       foreign_keys="Transaction.account_id",
       cascade="all, delete-orphan"
)