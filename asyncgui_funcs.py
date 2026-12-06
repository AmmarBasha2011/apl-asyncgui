"""مولّد تلقائياً — مكتبة asyncgui لـ APL.

مكتبة asyncgui للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncgui، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCGUI_FUNCS = {
    "اسينكجوي_افتح_نورسيري": "asyncgui.open_nursery",
    "اسينكجوي_بدء": "asyncgui.start",
    "اسينكجوي_تاسك": "asyncgui.Task",
    "اسينكجوي_تاسك_أغلق": "asyncgui.Task.close",
    "اسينكجوي_تاسك_حالة": "asyncgui.TaskState",
    "اسينكجوي_تاسك_كانسيل": "asyncgui.Task.cancel",
    "اسينكجوي_ستاتيفول_يفينت": "asyncgui.StatefulEvent",
    "اسينكجوي_ستاتيفول_يفينت_امسح": "asyncgui.StatefulEvent.clear",
    "اسينكجوي_ستاتيفول_يفينت_انتظار": "asyncgui.StatefulEvent.wait",
    "اسينكجوي_ستاتيفول_يفينت_فير": "asyncgui.StatefulEvent.fire",
    "اسينكجوي_كاونتير": "asyncgui.Counter",
    "اسينكجوي_كاونتير_انتظار_فور_زيرو": "asyncgui.Counter.wait_for_zero",
    "اسينكجوي_كاونتير_ديكريس": "asyncgui.Counter.decrease",
    "اسينكجوي_كاونتير_ينكريس": "asyncgui.Counter.increase",
    "اسينكجوي_كورينت_تاسك": "asyncgui.current_task",
    "اسينكجوي_نورسيري": "asyncgui.Nursery",
    "اسينكجوي_نورسيري_أغلق": "asyncgui.Nursery.close",
    "اسينكجوي_نورسيري_بدء": "asyncgui.Nursery.start",
    "اسينكجوي_نوم_فوريفير": "asyncgui.sleep_forever",
    "اسينكجوي_يفينت": "asyncgui.Event",
    "اسينكجوي_يفينت_انتظار": "asyncgui.Event.wait",
    "اسينكجوي_يفينت_فير": "asyncgui.Event.fire",
    "اسينكجوي_يكسكلوسيف_يفينت": "asyncgui.ExclusiveEvent",
    "اسينكجوي_يكسكلوسيف_يفينت_انتظار": "asyncgui.ExclusiveEvent.wait",
    "اسينكجوي_يكسكلوسيف_يفينت_انتظار_ارجس": "asyncgui.ExclusiveEvent.wait_args",
    "اسينكجوي_يكسكلوسيف_يفينت_انتظار_ارجس_0": "asyncgui.ExclusiveEvent.wait_args_0",
    "اسينكجوي_يكسكلوسيف_يفينت_فير": "asyncgui.ExclusiveEvent.fire",
    "اسينكجوي_ينفاليد_حالة_خطأ": "asyncgui.InvalidStateError",
}

ASYNCGUI_CONSTS = {
    "اسينكجوي_CORO_سوسبينديد": "asyncgui.CORO_SUSPENDED",
    "اسينكجوي_CORO_كريتيد": "asyncgui.CORO_CREATED",
}

IMPORT_MODULES = ['asyncgui']
IMPORT_CHECK = r"(?<![\w.])(?:asyncgui)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCGUI_HELP = [
    "# asyncgui - مكتبة asyncgui للغة APL",
]

_ASYNCGUI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asyncgui_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCGUI_CONSTS:
        return ASYNCGUI_CONSTS[word]
    if word in ASYNCGUI_FUNCS:
        return ASYNCGUI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCGUI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCGUI_TOKEN.sub(_asyncgui_replace, text)
