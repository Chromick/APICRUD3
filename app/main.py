# app/main.py
from fastapi import FastAPI, HTTPException
from models import User
from schemas import UserCreate, UserUpdate, UserFilters, Pagination

app = FastAPI()

@app.post("/users/")
def create_user(user: UserCreate):
    new_user = User(username=user.username, email=user.email)
    user_id = new_user.create_user()
    return {"id": user_id}

@app.get("/users/{user_id}")
def read_user(user_id: str):
    user = User.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.get("/users/")
def read_users(filters: UserFilters = None, pagination: Pagination = None):
    filters_dict = filters.dict(exclude_unset=True) if filters else None
    pagination_dict = pagination.dict() if pagination else None
    users = User.get_all_users(skip=pagination_dict['skip'], limit=pagination_dict['limit'], filters=filters_dict)
    return users

@app.put("/users/{user_id}")
def update_user(user_id: str, user: UserUpdate):
    update_data = user.dict(exclude_unset=True)
    updated_user = User.update_user(user_id, update_data)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

@app.delete("/users/{user_id}")
def delete_user(user_id: str):
    User.delete_user(user_id)
    return {"detail": "User deleted"}