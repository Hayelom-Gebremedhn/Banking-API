from enum import Enum
from decimal import Decimal

from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    Numeric,
    Enum as SqlEnum,
    func
)

from sqlalchemy.orm import relationship

from app.core.database import Base


class TransactionType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"
    TRANSFER = "TRANSFER"


class TransactionStatus(str, Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class Transaction(Base):

    __tablename__ = "transactions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    transaction_reference = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    transaction_type = Column(
        SqlEnum(TransactionType),
        nullable=False
    )

    amount = Column(
        Numeric(18, 2),
        nullable=False
    )

    balance_before = Column(
        Numeric(18, 2),
        nullable=False
    )

    balance_after = Column(
        Numeric(18, 2),
        nullable=False
    )

    description = Column(
        String(255),
        nullable=True
    )

    status = Column(
        SqlEnum(TransactionStatus),
        default=TransactionStatus.SUCCESS,
        nullable=False
    )

    account_id = Column(
        Integer,
        ForeignKey("accounts.id"),
        nullable=False
    )

    destination_account_id = Column(
        Integer,
        ForeignKey("accounts.id"),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Source account
    account = relationship(
        "Account",
        foreign_keys=[account_id],
        back_populates="transactions"
    )

    # Destination account (used only for transfers)
    destination_account = relationship(
        "Account",
        foreign_keys=[destination_account_id]
    )