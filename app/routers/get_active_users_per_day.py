from fastapi import APIRouter, status

router = APIRouter

@router.get("/active_users_per_day/")
async def active_users_per_day():

    return status.HTTP_200_OK