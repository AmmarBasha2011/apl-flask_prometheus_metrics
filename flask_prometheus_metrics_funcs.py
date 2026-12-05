"""مولّد تلقائياً — مكتبة flask_prometheus_metrics لـ APL.

مكتبة flask_prometheus_metrics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_prometheus_metrics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_PROMETHEUS_METRICS_FUNCS = {
    "فلاسك_بروميثيوس_ميتريكس_ميتريكس_بعد_ريكويست": "flask_prometheus_metrics.metrics.after_request",
    "فلاسك_بروميثيوس_ميتريكس_ميتريكس_ريجيستير_ميتريكس": "flask_prometheus_metrics.metrics.register_metrics",
    "فلاسك_بروميثيوس_ميتريكس_ميتريكس_قبل_ريكويست": "flask_prometheus_metrics.metrics.before_request",
    "فلاسك_بروميثيوس_ميتريكس_يكسامبل_إنشاء_اب": "flask_prometheus_metrics.example.create_app",
    "فلاسك_بروميثيوس_ميتريكس_يكسامبل_إنشاء_ديسباتشير": "flask_prometheus_metrics.example.create_dispatcher",
    "فلاسك_بروميثيوس_ميتريكس_يكسامبل_ريجيستير_بلويبرينتس": "flask_prometheus_metrics.example.register_blueprints",
    "فلاسك_بروميثيوس_ميتريكس_يكسامبل_فهرس": "flask_prometheus_metrics.example.index",
}

FLASK_PROMETHEUS_METRICS_CONSTS = {
}

IMPORT_MODULES = ['flask_prometheus_metrics', 'flask_prometheus_metrics.example', 'flask_prometheus_metrics.metrics']
IMPORT_CHECK = r"(?<![\w.])(?:flask_prometheus_metrics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_PROMETHEUS_METRICS_HELP = [
    "# flask_prometheus_metrics - مكتبة flask_prometheus_metrics للغة APL",
]

_FLASK_PROMETHEUS_METRICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_prometheus_metrics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_PROMETHEUS_METRICS_CONSTS:
        return FLASK_PROMETHEUS_METRICS_CONSTS[word]
    if word in FLASK_PROMETHEUS_METRICS_FUNCS:
        return FLASK_PROMETHEUS_METRICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_PROMETHEUS_METRICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_PROMETHEUS_METRICS_TOKEN.sub(_flask_prometheus_metrics_replace, text)
