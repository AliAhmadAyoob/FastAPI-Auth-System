from fastapi import FastAPI
from routes.auth_routes import router as auth_routes
from routes.user_routes import router as user_routes

app = FastAPI()
app.include_router(auth_routes)
app.include_router(user_routes)