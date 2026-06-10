from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return{f"msg":"Hello World"}


if __name__ == "__main__":
    print("Passei aqui")