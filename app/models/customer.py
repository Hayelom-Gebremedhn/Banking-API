from sqlalchemy import Column, Integer, String
from app.core.database import Base
from sqlalchemy.orm import relationship


""" class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    customer_number = Column(String(20), unique=True, nullable=False)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(20), unique=True)
    address = Column(String(255))

    """

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Customer(Base):

    __tablename__ = "customers"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    customer_number = Column(
        String(20),
        unique=True,
        nullable=False
    )


    first_name = Column(
        String(50),
        nullable=False
    )


    last_name = Column(
        String(50),
        nullable=False
    )


    email = Column(
        String(100),
        unique=True,
        nullable=False
    )


    phone = Column(
        String(20),
        unique=True,
        nullable=False
    )


    address = Column(
        String(255)
    )


    accounts = relationship(
        "Account",
        back_populates="customer"
    )