from ..links.course import RegistryAPICourseManager

LINK_ID = "community_3_25_business_ideas_under_3_lakhs"


class BadaBusinessAPICourseManager(RegistryAPICourseManager):
    link_id = LINK_ID


def get_manager() -> BadaBusinessAPICourseManager:
    return BadaBusinessAPICourseManager()


_record = get_manager().get_course()
COURSE_ID = _record["course_id"] if _record else None
COURSE_URL = _record["url"] if _record else None
