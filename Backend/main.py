from fastapi import FastAPI, HTTPException
from .schemas import UserCreate
from .crud import (
    create_user,
    get_users,
    get_user_by_id,
    delete_user
)

app = FastAPI(
    title="AI Career Copilot API",
    description="Career guidance and recruitment intelligence platform",
    version="1.0"
)


@app.get("/")
def home():

    return {
        "message": "AI Career Copilot API Running"
    }


@app.post("/users", status_code=201)
def add_user(user: UserCreate):

    try:

        create_user(
            user.name,
            user.email,
            user.career_goal
        )

        return {
            "success": True,
            "message": "User saved successfully"
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.get("/users")
def read_users():

    users = get_users()

    return {
        "count": len(users),
        "users": users
    }


@app.get("/users/{user_id}")
def read_user(user_id: int):

    user = get_user_by_id(user_id)

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


@app.delete("/users/{user_id}")
def remove_user(user_id: int):

    user = get_user_by_id(user_id)

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    delete_user(user_id)

    return {
        "success": True,
        "message": "User deleted successfully"
    }