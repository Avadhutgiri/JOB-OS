from fastapi import APIRouter, Depends

from backend.api.deps import get_profile_service
from backend.schemas.profile import CareerProfile
from backend.services.profile_service import ProfileService

router = APIRouter(tags=["profile"])


@router.get("/profile", response_model=CareerProfile)
async def get_profile(service: ProfileService = Depends(get_profile_service)) -> CareerProfile:
    return service.get_profile()
