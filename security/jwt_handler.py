from jose import jwt
from jose import JWTError

from datetime import (
    datetime,
    timedelta
)

from config import (
    SECRET_KEY,
    ALGORITHM
)


def create_access_token(
    username,
    role
):

    expire = (
        datetime.utcnow()
        + timedelta(hours=1)
    )

    payload = {
        "sub": username,
        "role": role,
        "exp": expire
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def decode_token(token):

    try:

        return jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

    except JWTError:

        return None