from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import PROJECT_NAME
from app.routers import admin_routes, user_routes

app = FastAPI(title=PROJECT_NAME)

# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Admin and User route modules
app.include_router(admin_routes.router)
app.include_router(user_routes.router)


@app.get("/")
def health_check():
    return {"status": "Running", "project": PROJECT_NAME}
