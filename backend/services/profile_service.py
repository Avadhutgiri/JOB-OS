from pathlib import Path

from backend.repositories.profile_repository import ProfileRepository
from backend.schemas.profile import CareerProfile


class ProfileService:
    def __init__(self, profile_path: Path) -> None:
        self.repository = ProfileRepository(profile_path)

    def get_profile(self) -> CareerProfile:
        return self.repository.load()
