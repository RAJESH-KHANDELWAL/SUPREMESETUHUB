from ..links.course import RegistryAPICourseManager

LINK_ID = "community_47_raising_capital_the_complete_guide_for_entrepreneurs"


class BadaBusinessAPICourseManager(RegistryAPICourseManager):
    link_id = LINK_ID


def get_manager() -> BadaBusinessAPICourseManager:
    return BadaBusinessAPICourseManager()


_record = get_manager().get_course()
COURSE_ID = _record["course_id"] if _record else None
COURSE_URL = _record["url"] if _record else None
