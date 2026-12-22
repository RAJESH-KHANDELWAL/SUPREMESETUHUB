"""Department domain model."""
from dataclasses import dataclass

@dataclass
class Department:
    department_id: str
    organization_id: str
    department_name: str
    display_name: str = ""
    parent_department_id: str = ""
    department_head_id: str = ""
    description: str = ""
    status: str = "ACTIVE"

    def to_dict(self) -> dict:
        return {key:getattr(self,key) for key in self.__dataclass_fields__}
