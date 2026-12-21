"""مولّد تلقائياً — مكتبة pythinkingcleaner لـ APL.

مكتبة pythinkingcleaner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pythinkingcleaner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHINKINGCLEANER_FUNCS = {
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner",
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير_إيقاف_كلينينج": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner.stop_cleaning",
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير_بدء_كلينينج": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner.start_cleaning",
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير_جد_مي": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner.find_me",
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير_حدّث": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner.update",
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير_دوك": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner.dock",
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير_ريستارت": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner.restart",
    "باي_موجة_ثالثة_ثينكينجكلينير_ثينكينج_كلينير_سيند_كوماند": "pythinkingcleaner.thinkingcleaner.ThinkingCleaner.send_command",
    "باي_موجة_ثالثة_ديسكوفيري_ديسكوفيري": "pythinkingcleaner.discovery.Discovery",
    "باي_موجة_ثالثة_ديسكوفيري_ديسكوفيري_ديسكوفير": "pythinkingcleaner.discovery.Discovery.discover",
}

PYTHINKINGCLEANER_CONSTS = {
    "باي_موجة_ثالثة_ثينكينجكلينير_EP_ديتيل_ستاتوس": "pythinkingcleaner.thinkingcleaner.EP_DETAIL_STATUS",
    "باي_موجة_ثالثة_ثينكينجكلينير_EP_ستاتوس": "pythinkingcleaner.thinkingcleaner.EP_STATUS",
    "باي_موجة_ثالثة_ثينكينجكلينير_EP_كوماند": "pythinkingcleaner.thinkingcleaner.EP_COMMAND",
    "باي_موجة_ثالثة_ثينكينجكلينير_ديسكوفيري_URL": "pythinkingcleaner.thinkingcleaner.DISCOVERY_URL",
    "باي_موجة_ثالثة_ديسكوفيري_ديسكوفيري_URL": "pythinkingcleaner.discovery.DISCOVERY_URL",
}

IMPORT_MODULES = ['pythinkingcleaner', 'pythinkingcleaner.discovery', 'pythinkingcleaner.thinkingcleaner']
IMPORT_CHECK = r"(?<![\w.])(?:pythinkingcleaner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHINKINGCLEANER_HELP = [
    "# pythinkingcleaner - مكتبة pythinkingcleaner للغة APL",
]

_PYTHINKINGCLEANER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pythinkingcleaner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHINKINGCLEANER_CONSTS:
        return PYTHINKINGCLEANER_CONSTS[word]
    if word in PYTHINKINGCLEANER_FUNCS:
        return PYTHINKINGCLEANER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHINKINGCLEANER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHINKINGCLEANER_TOKEN.sub(_pythinkingcleaner_replace, text)
