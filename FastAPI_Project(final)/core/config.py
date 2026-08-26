from dotenv import dotenv_values

config = dotenv_values(".env")
DATABASE_URL = "mysql+pymysql://root:tn0345995972@localhost/FASTAPI_PROJECT"
SECRET_KEY = "ABC123"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

