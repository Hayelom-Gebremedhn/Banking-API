from fastapi import FastAPI

from app.api.customers import router as customer_router
from app.api.accounts import router as account_router
from app.api.transactions import router as transaction_router
from app.core.database import engine, Base


app = FastAPI(
    title="Banking API",
    version="1.0"
)


@app.on_event("startup")
async def startup():

    async with engine.begin() as conn:

        await conn.run_sync(
            Base.metadata.create_all
        )


app.include_router(
    customer_router
)

app.include_router(
    account_router
)

app.include_router(
    transaction_router
)
@app.get("/")
async def root():

    return {
        "message": "Banking API Running"
    }