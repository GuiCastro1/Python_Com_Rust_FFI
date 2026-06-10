from fastapi import APIRouter, status

router = APIRouter

@router.get("/get_superusers/")
async def get_superusers():

    return status.HTTP_200_OK