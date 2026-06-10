from fastapi import APIRouter, status

router = APIRouter

@router.get("/get_countries/")
async def get_countries():

    return status.HTTP_200_OK