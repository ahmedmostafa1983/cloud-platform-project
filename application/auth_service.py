# ------------------------------------
# Cloud Platform - Auth Service (Simulation)
# Identity & Access Layer
# ------------------------------------

import json
import jwt
import datetime
import os

# Secret key for signing tokens (in real world -> from Secrets Manager)
SECRET_KEY = os.getenv("JWT_SECRET", "dev-secret-key")

# Token expiration time (minutes)
TOKEN_EXP_MINUTES = 30


def generate_token(user_id, role):
    """
    Generate a JWT token for authenticated user
    """

    payload = {
        "user_id": user_id,
        "role": role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=TOKEN_EXP_MINUTES)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    return token


def verify_token(token):
    """
    Validate JWT token
    """

    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return {
            "valid": True,
            "data": decoded
        }

    except jwt.ExpiredSignatureError:
        return {
            "valid": False,
            "error": "Token expired"
        }

    except jwt.InvalidTokenError:
        return {
            "valid": False,
            "error": "Invalid token"
        }


def authorize(user_role, required_role):
    """
    Simple role-based access control (RBAC)
    """

    role_hierarchy = {
        "admin": 3,
        "engineer": 2,
        "viewer": 1
    }

    user_level = role_hierarchy.get(user_role, 0)
    required_level = role_hierarchy.get(required_role, 0)

    return user_level >= required_level


# -----------------------------
# Example usage (local test)
# -----------------------------
if __name__ == "__main__":

    token = generate_token("123", "engineer")
    print("Generated Token:", token)

    result = verify_token(token)
    print("Verification:", result)

    print("Authorization check:", authorize("engineer", "viewer"))

