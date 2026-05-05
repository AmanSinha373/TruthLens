from fastapi import HTTPException, status


class APIError(HTTPException):
    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)


class NotFoundError(APIError):
    def __init__(self, resource: str):
        super().__init__(status.HTTP_404_NOT_FOUND, f"{resource} not found")


class ValidationError(APIError):
    def __init__(self, detail: str):
        super().__init__(status.HTTP_422_UNPROCESSABLE_ENTITY, detail)


class UnauthorizedError(APIError):
    def __init__(self):
        super().__init__(status.HTTP_401_UNAUTHORIZED, "Unauthorized")


class ForbiddenError(APIError):
    def __init__(self):
        super().__init__(status.HTTP_403_FORBIDDEN, "Forbidden")
