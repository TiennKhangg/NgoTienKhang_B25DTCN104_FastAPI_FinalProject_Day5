from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import models 
from db.database import engine, Base
from routers import auth, users,clubs,activities
from core.exceptions import (
    http_exception_handler, 
    validation_exception_handler,
    global_exception_handler
)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Club API - Basic")

app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(clubs.router)
app.include_router(activities.router)
@app.get("/health")
def health_check():
    return {
        "success": True, 
        "status_code": 200, 
        "message": "Hệ thống đang hoạt động bình thường",
        "data": None
    }

