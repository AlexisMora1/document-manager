import functools
from fastapi import HTTPException
from starlette.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_403_FORBIDDEN,
    HTTP_422_UNPROCESSABLE_ENTITY,
    HTTP_500_INTERNAL_SERVER_ERROR,
)
from app.utils.logger_utils import get_logger

logger = get_logger(__name__)


def exception_handler(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except HTTPException as http_err:
            logger.error(f"HTTP error in {func.__name__}: {http_err.detail}")
            raise http_err

        except PermissionError as perm_err:
            logger.error(f"Permission error in {func.__name__}: {str(perm_err)}")
            raise HTTPException(
                status_code=HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action.",
            )

        except ValueError as val_err:
            logger.error(f"Validation error in {func.__name__}: {str(val_err)}")
            raise HTTPException(
                status_code=HTTP_422_UNPROCESSABLE_ENTITY, detail="Invalid data format"
            )

        except KeyError as key_err:
            logger.error(f"Missing key in {func.__name__}: {str(key_err)}")
            raise HTTPException(
                status_code=HTTP_400_BAD_REQUEST, detail="Required data is missing"
            )

        except Exception as e:
            logger.error(f"Unexpected error in {func.__name__}: {str(e)}")
            raise HTTPException(
                status_code=HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An internal server error occurred",
            )

    return wrapper
