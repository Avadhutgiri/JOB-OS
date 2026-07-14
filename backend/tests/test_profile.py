from backend.core.config import get_settings
from backend.services.profile_service import ProfileService


def test_profile_loads() -> None:
    settings = get_settings()
    profile = ProfileService(settings.career_profile_path).get_profile()

    assert profile.personal_info.full_name == "Jordan Lee"
    assert profile.skills[0].name == "Backend"
    assert profile.preferences.salary_min == 180000
