from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["User Management"]
)

# Temporary in-memory storage
users = []


@router.post("/invite")
def invite_user(payload: dict):

    user = {
        "email": payload["email"],
        "role": payload["role"],
        "clinic": payload["clinic"]
    }

    users.append(user)

    return {
        "message": "User invited",
        "user": user
    }


@router.get("/")
def list_users():

    return users


@router.post("/assign-role")
def assign_role(payload: dict):

    for user in users:

        if user["email"] == payload["email"]:

            user["role"] = payload["role"]

            return {
                "message": "Role updated",
                "user": user
            }

    return {
        "message": "User not found"
    }


@router.post("/assign-clinic")
def assign_clinic(payload: dict):

    for user in users:

        if user["email"] == payload["email"]:

            user["clinic"] = payload["clinic"]

            return {
                "message": "Clinic assigned",
                "user": user
            }

    return {
        "message": "User not found"
    }