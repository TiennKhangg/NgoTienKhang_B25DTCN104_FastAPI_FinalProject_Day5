# Student Club Management API

## Chay du an

1. Tao database bang file `create_database.sql`.
2. Dien `DATABASE_URL` va `SECRET_KEY` cua may ban vao file `.env`.
3. Cai thu vien: `pip install -r requirements.txt`
4. Chay server: `uvicorn main:app --reload`
5. Mo Swagger: `http://127.0.0.1:8000/docs`

## Seed du lieu demo

Dien `SEED_ADMIN_EMAIL` va `SEED_ADMIN_PASSWORD` trong `.env`, sau do chay `python seed.py`.

## Test

Sau khi da cau hinh database, chay `pytest -q`.
