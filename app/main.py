from fastapi import FastAPI
from app.routers import post_users
from app.routers import get_active_users_per_day
from app.routers import get_countries
from app.routers import get_evaluation
from app.routers import get_superusers
from app.routers import get_team_insights

app = FastAPI()

app.include_router(post_users.router)
app.include_router(get_active_users_per_day.router)
app.include_router(get_countries.router)
app.include_router(get_evaluation.router)
app.include_router(get_superusers.router)
app.include_router(get_team_insights.router)
app.include_router(post_users.router)

@app.get("/")
async def root():
    return{f"msg":"Hello World"}


if __name__ == "__main__":
    print("Passei aqui")