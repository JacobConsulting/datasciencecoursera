from fastapi import APIRouter

router = APIRouter()


@router.get("/", tags=["root"])
async def read_root() -> dict[str, str]:
    return {"message": "FastAPI is running"}


@router.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}