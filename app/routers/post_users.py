from fastapi import APIRouter, status

router = APIRouter()

@router.post("/post_users/", status_code=status.HTTP_100_CONTINUE)
async def post_users():



    return status.HTTP_201_CREATED