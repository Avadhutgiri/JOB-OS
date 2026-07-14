from pathlib import Path

from backend.core.exceptions import ProfileNotFoundError
from backend.schemas.profile import CareerProfile


class ProfileRepository:
    def __init__(self, profile_path: Path) -> None:
        self.profile_path = profile_path

    def load(self) -> CareerProfile:
        if not self.profile_path.exists():
            raise ProfileNotFoundError(f"Career profile file not found: {self.profile_path}")
        return CareerProfile.model_validate_json(self.profile_path.read_text(encoding="utf-8"))
