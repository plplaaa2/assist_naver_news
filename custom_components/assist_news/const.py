"""Constants for Assist News."""

DOMAIN = "assist_news"

NEWS_URL = "https://media.naver.com/press/{press_id}"
# Yonhap flash list. isYeonhapFlash=Y fixes the section to Yonhap (001)
# regardless of oid, so this is only used for the flash-only entry.
FLASH_URL = (
    "https://news.naver.com/main/list.naver?mode=LPOD&mid=sec"
    "&sid1=001&sid2=140&oid=001&isYeonhapFlash=Y"
)
DEFAULT_NEWS_COUNT = 12
CONF_NEWS_COUNT = "news_count"
DEFAULT_ARTICLE_BODY_CHARS = 1000
DEFAULT_BRIEFING_CHARS = 100
CONF_PRESS_ID = "press_id"
CONF_PRESS_KIND = "press_kind"
PRESS_KIND_MAJOR = "major"
PRESS_KIND_FLASH = "flash"
CONF_ARTICLE_BODY_CHARS = "article_body_chars"
CONF_BRIEFING_CHARS = "briefing_chars"
