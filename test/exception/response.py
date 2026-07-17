from fastapi.responses import JSONResponse

def create_response(status_code: int, message: str, data: any = None, error: str = None, path: str = ""):
    return JSONResponse(
        status_code=status_code,
        content={
            "statusCode": status_code,
            "message": message,
            "data": data,
            "error": error,
            "path": path
        }
    )