import time
from fastapi import Request

async def logging_middleware(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    elapsed = round(time.time() - start, 4)
    print(f"[LOG] {request.method} {request.url.path} - {elapsed}s")
    response.headers["X-Process-Time"] = str(elapsed)
    return response
