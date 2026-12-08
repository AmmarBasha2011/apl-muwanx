"""مولّد تلقائياً — مكتبة muwanx لـ APL.

مكتبة muwanx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية muwanx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MUWANX_FUNCS = {
    "موانكس_اب_موانكس_اب": "muwanx.app.MuwanxApp",
    "موانكس_اب_موانكس_اب_لاونتش": "muwanx.app.MuwanxApp.launch",
    "موانكس_بروجيكت_بروجيكت_إعداد": "muwanx.project.ProjectConfig",
    "موانكس_بروجيكت_بروجيكت_هاندل": "muwanx.project.ProjectHandle",
    "موانكس_بروجيكت_بروجيكت_هاندل_أضف_سين": "muwanx.project.ProjectHandle.add_scene",
    "موانكس_بوليسي_بوليسي_إعداد": "muwanx.policy.PolicyConfig",
    "موانكس_بوليسي_بوليسي_هاندل": "muwanx.policy.PolicyHandle",
    "موانكس_بوليسي_بوليسي_هاندل_أضف_فيلوسيتي_كوماند": "muwanx.policy.PolicyHandle.add_velocity_command",
    "موانكس_بوليسي_بوليسي_هاندل_أضف_كوماند": "muwanx.policy.PolicyHandle.add_command",
    "موانكس_بوليسي_بوليسي_هاندل_ضبط_ميتاداتا": "muwanx.policy.PolicyHandle.set_metadata",
    "موانكس_بويلدير_بويلدير": "muwanx.builder.Builder",
    "موانكس_بويلدير_بويلدير_أضف_بروجيكت": "muwanx.builder.Builder.add_project",
    "موانكس_بويلدير_بويلدير_بويلد": "muwanx.builder.Builder.build",
    "موانكس_بويلدير_بويلدير_جلب_بروجيكتس": "muwanx.builder.Builder.get_projects",
    "موانكس_سين_سين_إعداد": "muwanx.scene.SceneConfig",
    "موانكس_سين_سين_هاندل": "muwanx.scene.SceneHandle",
    "موانكس_سين_سين_هاندل_أضف_بوليسي": "muwanx.scene.SceneHandle.add_policy",
    "موانكس_سين_سين_هاندل_ضبط_ميتاداتا": "muwanx.scene.SceneHandle.set_metadata",
    "موانكس_كوماند_بوتون_إعداد": "muwanx.command.ButtonConfig",
    "موانكس_كوماند_بوتون_إعداد_إلى_قاموس": "muwanx.command.ButtonConfig.to_dict",
    "موانكس_كوماند_سليدير_إعداد": "muwanx.command.SliderConfig",
    "موانكس_كوماند_سليدير_إعداد_إلى_قاموس": "muwanx.command.SliderConfig.to_dict",
    "موانكس_كوماند_فيلوسيتي_كوماند": "muwanx.command.velocity_command",
    "موانكس_كوماند_كوماند_جمّع_إعداد": "muwanx.command.CommandGroupConfig",
    "موانكس_كوماند_كوماند_جمّع_إعداد_إلى_قاموس": "muwanx.command.CommandGroupConfig.to_dict",
    "موانكس_وتيلس_اسم_2_يد": "muwanx.utils.name2id",
}

MUWANX_CONSTS = {
    "موانكس_بروجيكت_TYPE_تشيكينج": "muwanx.project.TYPE_CHECKING",
    "موانكس_بوليسي_TYPE_تشيكينج": "muwanx.policy.TYPE_CHECKING",
    "موانكس_سين_TYPE_تشيكينج": "muwanx.scene.TYPE_CHECKING",
}

IMPORT_MODULES = ['muwanx', 'muwanx.app', 'muwanx.builder', 'muwanx.command', 'muwanx.policy', 'muwanx.project', 'muwanx.scene', 'muwanx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:muwanx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MUWANX_HELP = [
    "# muwanx - مكتبة muwanx للغة APL",
]

_MUWANX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _muwanx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MUWANX_CONSTS:
        return MUWANX_CONSTS[word]
    if word in MUWANX_FUNCS:
        return MUWANX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MUWANX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MUWANX_TOKEN.sub(_muwanx_replace, text)
