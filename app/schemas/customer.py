from pydantic import BaseModel, EmailStr, ConfigDict


class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    address: str


class CustomerCreate(CustomerBase):
    customer_number: str


class CustomerUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    address: str | None = None


class CustomerResponse(CustomerBase):
    id: int
    customer_number: str

    model_config = ConfigDict(from_attributes=True)