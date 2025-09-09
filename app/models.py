# app/models.py
from bson import ObjectId
from pymongo import ReturnDocument
from database import db

class User:
    def __init__(self, username: str, email: str):
        self.username = username
        self.email = email

    def create_user(self):
        user_id = db.users.insert_one(self.__dict__).inserted_id
        return str(user_id)

    @staticmethod
    def get_user(user_id: str):
        return db.users.find_one({"_id": ObjectId(user_id)})

    @staticmethod
    def get_all_users(skip: int = 0, limit: int = 10, filters: dict = None):
        query = {}
        if filters:
            query.update(filters)
        return list(db.users.find(query).skip(skip).limit(limit))

    @staticmethod
    def update_user(user_id: str, data: dict):
        return db.users.find_one_and_update(
            {"_id": ObjectId(user_id)},
            {"$set": data},
            return_document=ReturnDocument.AFTER
        )

    @staticmethod
    def delete_user(user_id: str):
        db.users.delete_one({"_id": ObjectId(user_id)})