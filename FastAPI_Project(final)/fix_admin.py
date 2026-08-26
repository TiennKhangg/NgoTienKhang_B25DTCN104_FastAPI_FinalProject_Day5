from db.database import SessionLocal
from models.user import User
from core.security import hash_password

db = SessionLocal()
# Tìm user admin bạn vừa tạo trong MySQL
admin = db.query(User).filter(User.email == "admin@gmail.com").first()

if admin:
    # Băm lại mật khẩu chuẩn xác và lưu vào DB
    admin.hashed_password = hash_password("admin123456")
    db.commit()
    print("✅ Đã cập nhật mật khẩu thật cho Admin thành công!")
else:
    print("❌ Không tìm thấy admin@club.com trong DB")

db.close()