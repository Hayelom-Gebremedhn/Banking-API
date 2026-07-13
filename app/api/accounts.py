from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)


from sqlalchemy.ext.asyncio import AsyncSession


from app.core.database import get_db


from app.schemas.account import (
    AccountCreate,
    AccountUpdate,
    AccountResponse
)


from app.services.account_service import AccountService



router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"]
)



@router.post(
    "",
    response_model=AccountResponse,
    status_code=201
)
async def create_account(
    account: AccountCreate,
    db: AsyncSession = Depends(get_db)
):

    return await AccountService.create_account(
        db,
        account
    )



@router.get(
    "",
    response_model=list[AccountResponse]
)
async def get_accounts(
    db: AsyncSession = Depends(get_db)
):

    return await AccountService.get_accounts(
        db
    )



@router.get(
    "/{account_id}",
    response_model=AccountResponse
)
async def get_account(
    account_id:int,
    db:AsyncSession = Depends(get_db)
):

    account = await AccountService.get_account(
        db,
        account_id
    )


    if not account:

        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )


    return account

@router.put(
    "/{account_id}",
    response_model=AccountResponse
)

async def update_account(
    account_id: int,
    account: AccountUpdate,
    db: AsyncSession = Depends(get_db)
):

    updated = await AccountService.update_account(
        db,
        account_id,
        account
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return updated