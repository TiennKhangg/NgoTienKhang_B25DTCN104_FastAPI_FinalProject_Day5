from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from schemas.user import UserCreate, UserResponse, UserLogin
from services.auth import register_user, login_user  

router = APIRouter(prefix="/auth", tags=["Authentication"])  

@router.post("/register", response_model=UserResponse,
    summary="Đăng ký tài khoản mới",
    description="API dùng để tạo tài khoản người dùng mới. Sẽ tự động kiểm tra email trùng lặp và validate dữ liệu đầu vào. Mật khẩu sẽ được hash trước khi lưu vào database.")

def register(user_in: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, user_in)  

@router.post("/login",
    summary="Đăng nhập hệ thống",
    description="Xác thực người dùng bằng email và password. Nếu hợp lệ, API sẽ trả về một Access Token (JWT) để người dùng sử dụng cho các request yêu cầu xác thực (Gắn vào header Authorization: Bearer <token>).")
def login(user_in: UserLogin, db: Session = Depends(get_db)):
    return login_user(db, user_in)