import logging
import bcrypt

from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from pydantic import BaseModel, Field, field_validator

#Logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
app = FastAPI()

#connecting to MongoDB

client = MongoClient("mongodb://localhost:27017/")

db = client["my_database"]

users_collection = db["users"]

#Using Pydantic Model

class SignupModel(BaseModel):
    username: str = Field(
        min_length=9,
        pattern=r"^[A-Za-z][A-Za-z0-9]*$"
    )

    password: str = Field(min_length=9)
    @field_validator("password")
    @classmethod
    def validate_password(cls, password):
        if not any(char.isdigit() for char in password):
            raise ValueError("Password must contain a number")

        if not any(char in "!@#$%^&*" for char in password):
            raise ValueError("Password must contain a special character")

        return password


class SigninModel(BaseModel):
    username: str
    password: str


#check DB Connection

@app.get("/test-db")
def test_db():
    try:
        client.admin.command("ping")

        return {
            "message": "MongoDB connected successfully!"
        }

    except Exception:
        logging.exception("MongoDB connection failed")

        raise HTTPException(
            status_code=500,
            detail="MongoDB connection failed"
        )


#Creating End Points - Sign UP

@app.post("/signup")
def signup(user: SignupModel):
    try:
        existing_user = users_collection.find_one(
            {"username": user.username}
        )

        if existing_user:
            logging.warning("Username already exists")

            raise HTTPException(
                status_code=400,
                detail="Username already exists"
            )

#Generate salt and hash password

        hashed_password = bcrypt.hashpw(
            user.password.encode("utf-8"),
            bcrypt.gensalt()
        )

        user_data = {
            "username": user.username,
            "password": hashed_password.decode("utf-8")
        }

        users_collection.insert_one(user_data)

        logging.info("Signup successful")

        return {
            "message": "Signup successful!"
        }

    except HTTPException:
        raise

    except Exception:
        logging.exception("Unexpected error during signup")

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )


#Sign IN

@app.post("/signin")
def signin(user: SigninModel):
    try:
        existing_user = users_collection.find_one(
            {"username": user.username}
        )

        if not existing_user:
            logging.warning("Username not found")

            raise HTTPException(
                status_code=404,
                detail="Username not found"
            )

        stored_password = existing_user["password"].encode("utf-8")

        # Verify entered password against stored hash

        if not bcrypt.checkpw(
            user.password.encode("utf-8"),
            stored_password
        ):
            logging.warning("Invalid password")

            raise HTTPException(
                status_code=401,
                detail="Invalid password"
            )

        logging.info("Signin successful")

        return {
            "message": "Successfully logged in!"
        }

    except HTTPException:
        raise

    except Exception:
        logging.exception("Unexpected error during signin")

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )


#Update

@app.put("/update/{username}")
def update_user(username: str, updated_user: SignupModel):
    try:
        existing_user = users_collection.find_one(
            {"username": username}
        )

        if not existing_user:
            raise HTTPException(
                status_code=404,
                detail="Username not found"
            )

        new_username = updated_user.username

        if new_username != username:
            duplicate_user = users_collection.find_one(
                {"username": new_username}
            )

            if duplicate_user:
                raise HTTPException(
                    status_code=400,
                    detail="New username already exists"
                )

# Hash the updated password

        hashed_password = bcrypt.hashpw(
            updated_user.password.encode("utf-8"),
            bcrypt.gensalt()
        )

        users_collection.update_one(
            {"username": username},
            {
                "$set": {
                    "username": new_username,
                    "password": hashed_password.decode("utf-8")
                }
            }
        )

        logging.info("User details updated successfully")

        return {
            "message": "User details updated successfully!"
        }

    except HTTPException:
        raise

    except Exception:
        logging.exception("Unexpected error during update")

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )


# Delete

@app.delete("/delete/{username}")
def delete_user(username: str):
    try:

        existing_user = users_collection.find_one(
            {"username": username}
        )

        if not existing_user:
            raise HTTPException(
                status_code=404,
                detail="Username not found"
            )

        users_collection.delete_one(
            {"username": username}
        )

        logging.info("User deleted successfully")

        return {
            "message": "User deleted successfully!"
        }

    except HTTPException:
        raise

    except Exception:
        logging.exception("Unexpected error during deletion")

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )


#Fetch data/users

@app.get("/users")
def get_users():
    try:
        users = list(
            users_collection.find(
                {},
                {"_id": 0, "username": 1}
            )
        )

        if not users:
            raise HTTPException(
                status_code=404,
                detail="No users found"
            )

        logging.info("Retrieving users")

        return users

    except HTTPException:
        raise

    except Exception:
        logging.exception("Unexpected error while retrieving users")

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )
