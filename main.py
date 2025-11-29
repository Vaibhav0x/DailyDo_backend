from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from routers import auth_routes, todo_routes, user_routes

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Todo API")

# CORS (allow mobile app)
origins = [
    "http://localhost",
    "http://localhost:19006",
    "*",  # you can restrict later
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(todo_routes.router)
app.include_router(user_routes.router)
