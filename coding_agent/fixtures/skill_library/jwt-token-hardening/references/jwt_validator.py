import jwt


def verify_token(token: str, public_key: str):
    return jwt.decode(
        token,
        public_key,
        algorithms=["RS256"],
        audience="api://orders",
        issuer="https://auth.internal",
    )
