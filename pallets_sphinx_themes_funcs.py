"""مولّد تلقائياً — مكتبة pallets_sphinx_themes لـ APL.

مكتبة pallets_sphinx_themes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pallets_sphinx_themes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PALLETS_SPHINX_THEMES_FUNCS = {
    "باليتس_سفينكس_ثيميس_أضف_ثيم_فيليس": "pallets_sphinx_themes.add_theme_files",
    "باليتس_سفينكس_ثيميس_بروجيكت_لينك": "pallets_sphinx_themes.ProjectLink",
    "باليتس_سفينكس_ثيميس_ثيميس_بوكو_بوكو_ستيل": "pallets_sphinx_themes.themes.pocoo.PocooStyle",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_جينجا_ستيل": "pallets_sphinx_themes.themes.jinja.JinjaStyle",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_بويلد_فونكتيون_ديريكتيف": "pallets_sphinx_themes.themes.jinja.domain.build_function_directive",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_جينجا_دومين": "pallets_sphinx_themes.themes.jinja.domain.JinjaDomain",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_جينجا_دومين_ميرج_دومينداتا": "pallets_sphinx_themes.themes.jinja.domain.JinjaDomain.merge_domaindata",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_سيتوب": "pallets_sphinx_themes.themes.jinja.domain.setup",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_مابيد_فونكتيونس_ديريكتيف": "pallets_sphinx_themes.themes.jinja.domain.MappedFunctionsDirective",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_مابيد_فونكتيونس_ديريكتيف_شغّل": "pallets_sphinx_themes.themes.jinja.domain.MappedFunctionsDirective.run",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_نوديس_ديريكتيف": "pallets_sphinx_themes.themes.jinja.domain.NodesDirective",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_دومين_نوديس_ديريكتيف_شغّل": "pallets_sphinx_themes.themes.jinja.domain.NodesDirective.run",
    "باليتس_سفينكس_ثيميس_ثيميس_جينجا_سيتوب": "pallets_sphinx_themes.themes.jinja.setup",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_احذف_يكسامبل_رونير_حالة": "pallets_sphinx_themes.themes.click.domain.delete_example_runner_state",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_باتش_مودوليس": "pallets_sphinx_themes.themes.click.domain.patch_modules",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_جلب_يكسامبل_رونير": "pallets_sphinx_themes.themes.click.domain.get_example_runner",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_ديكلار_يكسامبل_ديريكتيف": "pallets_sphinx_themes.themes.click.domain.DeclareExampleDirective",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_ديكلار_يكسامبل_ديريكتيف_شغّل": "pallets_sphinx_themes.themes.click.domain.DeclareExampleDirective.run",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_سيتوب": "pallets_sphinx_themes.themes.click.domain.setup",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_شغّل_يكسامبل_ديريكتيف": "pallets_sphinx_themes.themes.click.domain.RunExampleDirective",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_شغّل_يكسامبل_ديريكتيف_شغّل": "pallets_sphinx_themes.themes.click.domain.RunExampleDirective.run",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_كليك_دومين": "pallets_sphinx_themes.themes.click.domain.ClickDomain",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_كليك_دومين_ميرج_دومينداتا": "pallets_sphinx_themes.themes.click.domain.ClickDomain.merge_domaindata",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_يكسامبل_رونير": "pallets_sphinx_themes.themes.click.domain.ExampleRunner",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_يكسامبل_رونير_أغلق": "pallets_sphinx_themes.themes.click.domain.ExampleRunner.close",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_يكسامبل_رونير_ديكلار_يكسامبل": "pallets_sphinx_themes.themes.click.domain.ExampleRunner.declare_example",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_يكسامبل_رونير_شغّل_يكسامبل": "pallets_sphinx_themes.themes.click.domain.ExampleRunner.run_example",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_يكسامبل_رونير_يسولاتيون": "pallets_sphinx_themes.themes.click.domain.ExampleRunner.isolation",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_يكسامبل_رونير_ينفوك": "pallets_sphinx_themes.themes.click.domain.ExampleRunner.invoke",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_دومين_يوف_يتشوينج_ستدين": "pallets_sphinx_themes.themes.click.domain.EofEchoingStdin",
    "باليتس_سفينكس_ثيميس_ثيميس_كليك_سيتوب": "pallets_sphinx_themes.themes.click.setup",
    "باليتس_سفينكس_ثيميس_جد_أساس_كانونيكال_ورل": "pallets_sphinx_themes.find_base_canonical_url",
    "باليتس_سفينكس_ثيميس_جلب_فيرسيون": "pallets_sphinx_themes.get_version",
    "باليتس_سفينكس_ثيميس_سكيب_ينتيرنال": "pallets_sphinx_themes.skip_internal",
    "باليتس_سفينكس_ثيميس_سيتوب": "pallets_sphinx_themes.setup",
    "باليتس_سفينكس_ثيميس_كانونيكال_ورل": "pallets_sphinx_themes.canonical_url",
    "باليتس_سفينكس_ثيميس_كوت_مودول_ميتا": "pallets_sphinx_themes.cut_module_meta",
}

PALLETS_SPHINX_THEMES_CONSTS = {
}

IMPORT_MODULES = ['pallets_sphinx_themes', 'pallets_sphinx_themes.themes.click', 'pallets_sphinx_themes.themes.click.domain', 'pallets_sphinx_themes.themes.jinja', 'pallets_sphinx_themes.themes.jinja.domain', 'pallets_sphinx_themes.themes.pocoo']
IMPORT_CHECK = r"(?<![\w.])(?:pallets_sphinx_themes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PALLETS_SPHINX_THEMES_HELP = [
    "# pallets_sphinx_themes - مكتبة pallets_sphinx_themes للغة APL",
]

_PALLETS_SPHINX_THEMES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pallets_sphinx_themes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PALLETS_SPHINX_THEMES_CONSTS:
        return PALLETS_SPHINX_THEMES_CONSTS[word]
    if word in PALLETS_SPHINX_THEMES_FUNCS:
        return PALLETS_SPHINX_THEMES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PALLETS_SPHINX_THEMES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PALLETS_SPHINX_THEMES_TOKEN.sub(_pallets_sphinx_themes_replace, text)
