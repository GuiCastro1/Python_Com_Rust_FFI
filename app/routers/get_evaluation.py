from fastapi import APIRouter, status

router = APIRouter

@router.get("/get_evaluation/")
async def get_evaluation():

    return status.HTTP_200_OK