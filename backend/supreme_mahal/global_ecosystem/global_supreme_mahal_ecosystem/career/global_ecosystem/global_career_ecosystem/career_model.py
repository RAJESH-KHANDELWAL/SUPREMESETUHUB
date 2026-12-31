"""Independent career and aspiration profiles for fictional characters."""
from dataclasses import dataclass
from enum import Enum

class CareerSector(str, Enum):
    PUBLIC_SERVICE = "public_service"
    PRIVATE_EMPLOYMENT = "private_employment"
    ONLINE_BUSINESS = "online_business"
    OFFLINE_BUSINESS = "offline_business"
    EDUCATION = "education"
    ARTS = "arts"
    SPORTS = "sports"
    OTHER = "other"

@dataclass(frozen=True)
class CareerProfile:
    sector: CareerSector
    occupation: str
    goals: tuple[str, ...] = ()
    dreams: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.sector, CareerSector) or not self.occupation.strip():
            raise ValueError("Career sector and occupation required")
        if any(not item.strip() for item in (*self.goals, *self.dreams)):
            raise ValueError("Goals and dreams must not be blank")
