from ..links.course import RegistryCourseManager

LINK_ID = "community_105_stock_market_mastery"


class BadaBusinessCoreCourseManager(RegistryCourseManager):
    link_id = LINK_ID


def get_manager() -> BadaBusinessCoreCourseManager:
    return BadaBusinessCoreCourseManager()


_record = get_manager().get_course()
COURSE_ID = _record["course_id"] if _record else None
COURSE_URL = _record["url"] if _record else None
