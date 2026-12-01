"""Configuration module for HH.uz Telegram Bot."""
import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")

# Polling Configuration
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "300"))  # 5 minutes default

# After a subscriber's first 5 listings, only vacancies published within this
# many hours are sent; older ones that newly surface in a feed are skipped.
MAX_VACANCY_AGE_HOURS = int(os.getenv("MAX_VACANCY_AGE_HOURS", "24"))

# Database Configuration
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/hh_bot"
)

# HH.uz RSS feed base URL for Uzbekistan vacancies — no OAuth required
HH_UZ_RSS_BASE_URL = "https://hh.uz/search/vacancy/rss"

# HH.ru global RSS feed base URL for remote vacancies anywhere in the world
HH_GLOBAL_RSS_BASE_URL = "https://hh.ru/search/vacancy/rss"

# Uzbekistan area ID for filtering local vacancies
UZBEKISTAN_AREA_ID = "2759"

# Regions of Uzbekistan to exclude from the Remote Gate (since they belong to the Uzbekistan gate)
UZBEKISTAN_REGIONS = [
    "ташкент", "узбекистан", "самарканд", "бухара", "наманган",
    "андижан", "фергана", "нукус", "карши", "навои", "термез",
    "джизак", "ургенч", "хива", "коканд", "чирчик", "алмалык",
]

# ---------------------------------------------------------------------------
# Search queries strictly limited to:
# FLUTTER, DART, MOBILE, AI, REACT, NEXT.JS, FRONTEND, FULLSTACK, LLM
# ---------------------------------------------------------------------------
SEARCH_QUERIES = [
    # ── Flutter & Dart ────────────────────────────────────────────────
    "Flutter",
    "Flutter разработчик",
    "Dart Developer",

    # ── Mobile ────────────────────────────────────────────────────────
    "Mobile Developer",
    "Мобильный разработчик",

    # ── Fullstack ─────────────────────────────────────────────────────
    "Full-stack разработчик",
    "Fullstack Developer",
    "Fullstack",

    # ── Frontend, React, Next.js ──────────────────────────────────────
    "React разработчик",
    "Frontend разработчик",
    "Frontend Developer",
    "React Developer",
    "Next.js",

    # ── AI & LLM ──────────────────────────────────────────────────────
    "AI разработчик",
    "AI Engineer",
    "LLM",
]

# Experience filters
EXPERIENCE_FILTERS = [
    "noExperience",
    "between1And3",
    "between3And6",
    "moreThan6",
]

# ---------------------------------------------------------------------------
# Relevance filter – ONLY Flutter, Dart, Mobile, AI, React, Next.js,
# Frontend, Fullstack, LLM related keywords.
# ---------------------------------------------------------------------------
RELEVANT_KEYWORDS = [
    # Flutter & Dart
    "flutter", "dart",
    # Mobile
    "mobile", "мобильн", "ios", "android", "кроссплатформ", "cross-platform",
    # Frontend, React, Next.js
    "react", "next.js", "nextjs", "frontend", "фронтенд", "front-end",
    # Fullstack
    "fullstack", "full-stack", "фулстек", "full stack",
    # AI & LLM
    "ai", "llm", "нейросет", "искусственн", "langchain", "rag", "openai", "gemini",
]

# ---------------------------------------------------------------------------
# Spam title blocklist – if a vacancy title contains any of these substrings
# (case-insensitive) it is immediately rejected.
# ---------------------------------------------------------------------------
SPAM_TITLE_BLOCKLIST = [
    "водитель", "курьер", "оператор колл", "оператор call",
    "менеджер по продажам", "продавец", "кассир", "грузчик",
    "охранник", "повар", "уборщ", "сварщик", "слесарь",
    "маляр", "штукатур", "каменщик", "бетонщик", "монтажник",
    "электрик", "сантехник", "плотник", "токар", "фрезеровщик",
    "швея", "закройщик", "портн", "прачеч", "гладильщ",
    "официант", "бармен", "бариста", "посудомой", "хостес",
    "няня", "воспитатель", "гувернант", "домработни",
    "медсестра", "санитар", "фельдшер", "фармацевт",
    "стоматолог", "врач", "ветеринар",
    "агент недвижимости", "риэлтор", "риелтор",
    "страховой агент", "кредитный специалист",
    "учитель", "преподаватель", "репетитор",
    "парикмахер", "маникюр", "косметолог", "визажист",
    "таксист", "экспедитор", "кладовщик",
    "бухгалтер", "аудитор", "маркетолог", "таргетолог",
    "smm", "контент", "копирайтер", "дизайнер",
    "системный администратор", "1с", "1c",
    "devops", "qa", "тестировщик", "manual tester",
]

# Per-user search profiles. Users not listed here use the original default
# configuration above. Keep the original profile explicitly assigned to the
# existing subscriber so later default changes cannot alter their search.
UI_UX_DESIGNER_QUERIES = [
    "UI/UX Designer",
    "UI UX Designer",
    "UX/UI Designer",
    "UI Designer",
    "UX Designer",
    "User Experience Designer",
    "User Interface Designer",
    "Product Designer",
    "Digital Product Designer",
    "UX Product Designer",
    "Product UX/UI Designer",
    "Junior Product Designer",
    "Middle Product Designer",
    "Senior Product Designer",
    "Interaction Designer",
    "Experience Designer",
    "UI/UX дизайнер",
    "UI UX дизайнер",
    "UX/UI дизайнер",
    "UI дизайнер",
    "UX дизайнер",
    "Дизайнер интерфейсов",
    "Дизайнер пользовательских интерфейсов",
    "Дизайнер UX",
    "Дизайнер UI",
    "Продуктовый дизайнер",
    "Продуктовый UX/UI дизайнер",
    "Дизайнер цифровых продуктов",
    "UX дизайнер продукта",
    "Дизайнер цифрового продукта",
    "Дизайнер взаимодействия",
]

JUNIOR_LAWYER_QUERIES = [
    "Младший юрист",
    "Junior юрист",
    "Юрист",
    "Помощник юриста",
    "Юрист-стажер",
    "Стажер юрист",
    "Юрисконсульт",
    "Помощник адвоката",
    "Junior Lawyer",
    "Lawyer",
    "Legal Assistant",
    "Paralegal",
    "Legal Intern",
    "Специалист по договорной работе",
    "Специалист по комплаенсу",
    "Compliance",
]

# Matched against title + description + employer. Avoid broad stems such as
# "юридическ" (matches "юридическое лицо") or "договорн" ("договорная зарплата").
JUNIOR_LAWYER_KEYWORDS = [
    "юрист", "юрисконсульт", "адвокат", "правовед", "нотариус",
    "lawyer", "legal", "paralegal", "attorney", "yurist",
    "договорной работ", "комплаенс", "compliance",
]

# Senior-level titles are not wanted for a junior search.
JUNIOR_TITLE_BLOCKLIST = SPAM_TITLE_BLOCKLIST + [
    "senior", "lead", "head", "старший", "ведущий", "главный",
    "руководитель", "начальник", "директор",
]

PARTNERSHIP_MANAGER_QUERIES = [
    # English
    "Partnership Manager",
    "Strategic Partnerships",
    "Business Development Manager",
    "Key Account Manager",
    "Partner Acquisition",
    "Merchant Acquisition",
    "Acquiring",
    "Channel Partner Manager",
    "Alliance Manager",
    "B2B Sales Manager",
    "Account Executive",
    "Payments",
    "Fintech",
    "POS",
    "BNPL",
    # Русский
    "Менеджер по партнёрствам",
    "Менеджер по работе с партнёрами",
    "Менеджер по развитию бизнеса",
    "Менеджер по работе с ключевыми клиентами",
    "Менеджер по привлечению партнёров",
    "Менеджер по привлечению мерчантов",
    "Менеджер по эквайрингу",
    "Развитие партнёрской сети",
    "Развитие каналов продаж",
    "B2B-продажи",
    "Работа с банками-партнёрами",
    "POS-кредитование",
    "Рассрочка",
    "Корпоративные клиенты",
    "МСБ",
    # O'zbekcha
    "Hamkorlik bo'yicha menejer",
    "Biznesni rivojlantirish menejeri",
    "Sotuv menejeri",
]

# Matched against title + description + employer.
PARTNERSHIP_MANAGER_KEYWORDS = [
    "partner", "alliance", "business development", "key account",
    "account executive", "account manager", "acquisition", "acquiring",
    "merchant", "channel", "b2b", "sales", "payment", "fintech",
    "pos-", "pos ", " pos", "bnpl",
    "партнер", "партнёр", "развитию бизнеса", "развития бизнеса",
    "ключевыми клиентами", "ключевых клиентов", "привлечени", "мерчант",
    "эквайринг", "каналов продаж", "продаж", "банк", "кредитован",
    "рассрочк", "корпоративн", "мсб", "финтех", "платеж", "платёж",
    "hamkorlik", "biznes", "sotuv",
]

# B2B sales roles are wanted, so the generic sales-manager block is lifted.
PARTNERSHIP_MANAGER_TITLE_BLOCKLIST = [
    term for term in SPAM_TITLE_BLOCKLIST if term != "менеджер по продажам"
]

USER_SEARCH_PROFILES = {
    308896015: {
        "queries": SEARCH_QUERIES,
        "relevant_keywords": RELEVANT_KEYWORDS,
        "title_blocklist": SPAM_TITLE_BLOCKLIST,
        "include_remote": True,
    },
    1823478131: {
        "queries": UI_UX_DESIGNER_QUERIES,
        # The supplied terms are the only matching vocabulary for this user.
        "relevant_keywords": UI_UX_DESIGNER_QUERIES,
        # "дизайнер" is part of the requested titles, so it cannot be blocked.
        "title_blocklist": [term for term in SPAM_TITLE_BLOCKLIST if term != "дизайнер"],
        # Tashkent-based (hh.uz area 2759) only; no remote vacancies.
        "include_remote": False,
    },
    947657470: {
        "queries": JUNIOR_LAWYER_QUERIES,
        "relevant_keywords": JUNIOR_LAWYER_KEYWORDS,
        "title_blocklist": JUNIOR_TITLE_BLOCKLIST,
        # Legal work is jurisdiction-bound, so only Uzbekistan vacancies.
        "include_remote": False,
        # Junior level: no experience or 1-3 years only.
        "experience_filters": ["noExperience", "between1And3"],
    },
}

# Profiles for subscribers known by Telegram username (without "@", lowercase).
# Used when their numeric ID is not listed in USER_SEARCH_PROFILES.
USERNAME_SEARCH_PROFILES = {
    "m_asadullaev": {
        "queries": PARTNERSHIP_MANAGER_QUERIES,
        "relevant_keywords": PARTNERSHIP_MANAGER_KEYWORDS,
        "title_blocklist": PARTNERSHIP_MANAGER_TITLE_BLOCKLIST,
        # Tashkent-based (hh.uz area 2759) only; no remote vacancies.
        "include_remote": False,
    },
}

# When a watched account sends /start, the bot messages the mapped Telegram ID.
START_ALERTS = {
    947657470: 308896015,
}


def get_search_profile(telegram_id: int, username: str = None) -> dict:
    """Return a user's dedicated profile, or the original default profile."""
    if telegram_id in USER_SEARCH_PROFILES:
        return USER_SEARCH_PROFILES[telegram_id]
    if username and username.lstrip("@").lower() in USERNAME_SEARCH_PROFILES:
        return USERNAME_SEARCH_PROFILES[username.lstrip("@").lower()]
    return USER_SEARCH_PROFILES.get(telegram_id, {
        "queries": SEARCH_QUERIES,
        "relevant_keywords": RELEVANT_KEYWORDS,
        "title_blocklist": SPAM_TITLE_BLOCKLIST,
        "include_remote": True,
    })
