"""مولّد تلقائياً — مكتبة jinjanator_plugins لـ APL.

مكتبة jinjanator_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jinjanator_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JINJANATOR_PLUGINS_FUNCS = {
    "جينجاناتور_بلوجينس_بلوجين_هوك_كاليرس": "jinjanator_plugins.PluginHookCallers",
    "جينجاناتور_بلوجينس_بلوجين_هوك_كاليرس_بلوجين_تيستس": "jinjanator_plugins.PluginHookCallers.plugin_tests",
    "جينجاناتور_بلوجينس_بلوجين_هوك_كاليرس_بلوجين_جلوبالس": "jinjanator_plugins.PluginHookCallers.plugin_globals",
    "جينجاناتور_بلوجينس_بلوجين_هوك_كاليرس_بلوجين_فورماتس": "jinjanator_plugins.PluginHookCallers.plugin_formats",
    "جينجاناتور_بلوجينس_بلوجين_هوك_كاليرس_بلوجين_فيلتيرس": "jinjanator_plugins.PluginHookCallers.plugin_filters",
    "جينجاناتور_بلوجينس_بلوجين_هوك_كاليرس_بلوجين_يدينتيتيس": "jinjanator_plugins.PluginHookCallers.plugin_identities",
    "جينجاناتور_بلوجينس_بلوجين_هوك_كاليرس_بلوجين_يكستينسيونس": "jinjanator_plugins.PluginHookCallers.plugin_extensions",
    "جينجاناتور_بلوجينس_بلوجين_هوكس": "jinjanator_plugins.PluginHooks",
    "جينجاناتور_بلوجينس_بلوجين_هوكس_بلوجين_تيستس": "jinjanator_plugins.PluginHooks.plugin_tests",
    "جينجاناتور_بلوجينس_بلوجين_هوكس_بلوجين_جلوبالس": "jinjanator_plugins.PluginHooks.plugin_globals",
    "جينجاناتور_بلوجينس_بلوجين_هوكس_بلوجين_فورماتس": "jinjanator_plugins.PluginHooks.plugin_formats",
    "جينجاناتور_بلوجينس_بلوجين_هوكس_بلوجين_فيلتيرس": "jinjanator_plugins.PluginHooks.plugin_filters",
    "جينجاناتور_بلوجينس_بلوجين_هوكس_بلوجين_يدينتيتيس": "jinjanator_plugins.PluginHooks.plugin_identities",
    "جينجاناتور_بلوجينس_بلوجين_هوكس_بلوجين_يكستينسيونس": "jinjanator_plugins.PluginHooks.plugin_extensions",
    "جينجاناتور_بلوجينس_فورمات": "jinjanator_plugins.Format",
    "جينجاناتور_بلوجينس_فورمات_بارس": "jinjanator_plugins.Format.parse",
    "جينجاناتور_بلوجينس_فورمات_خيار_قيمة_خطأ": "jinjanator_plugins.FormatOptionValueError",
    "جينجاناتور_بلوجينس_فورمات_خيار_ونسوبورتيد_خطأ": "jinjanator_plugins.FormatOptionUnsupportedError",
    "جينجاناتور_بلوجينس_فورمات_خيار_ونكنون_خطأ": "jinjanator_plugins.FormatOptionUnknownError",
}

JINJANATOR_PLUGINS_CONSTS = {
}

IMPORT_MODULES = ['jinjanator_plugins']
IMPORT_CHECK = r"(?<![\w.])(?:jinjanator_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JINJANATOR_PLUGINS_HELP = [
    "# jinjanator_plugins - مكتبة jinjanator_plugins للغة APL",
]

_JINJANATOR_PLUGINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jinjanator_plugins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JINJANATOR_PLUGINS_CONSTS:
        return JINJANATOR_PLUGINS_CONSTS[word]
    if word in JINJANATOR_PLUGINS_FUNCS:
        return JINJANATOR_PLUGINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JINJANATOR_PLUGINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JINJANATOR_PLUGINS_TOKEN.sub(_jinjanator_plugins_replace, text)
