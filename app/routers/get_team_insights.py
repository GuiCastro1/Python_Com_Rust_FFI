from fastapi import APIRouter, status

router = APIRouter

@router.get("/get_team_insights/")
async def get_team_insights():

    return status.HTTP_200_OK