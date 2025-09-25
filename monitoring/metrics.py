from fastapi import APIRouter, Response

router = APIRouter()

@router.get("/metrics")
def metrics():
    return Response("ok", media_type="text/plain")
