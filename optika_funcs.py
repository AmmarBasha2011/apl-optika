"""مولّد تلقائياً — مكتبة optika لـ APL.

مكتبة optika للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية optika، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPTIKA_FUNCS = {
    "وبتيكا_بروباجاتورس_بروباجات_ريس": "optika.propagators.propagate_rays",
    "وبتيكا_بروباجاتورس_راكم_ريس": "optika.propagators.accumulate_rays",
    "وبتيكا_بروباجاتورس_مجرد_بروباجاتور": "optika.propagators.AbstractPropagator",
    "وبتيكا_بروباجاتورس_مجرد_ري_بروباجاتور": "optika.propagators.AbstractRayPropagator",
    "وبتيكا_بروباجاتورس_مجرد_ري_بروباجاتور_بروباجات_ريس": "optika.propagators.AbstractRayPropagator.propagate_rays",
    "وبتيكا_بروباجاتورس_مجرد_ليغت_بروباجاتور": "optika.propagators.AbstractLightPropagator",
    "وبتيكا_بلوت_تيست_تيست_كوارجس_فيليد": "optika.plot_test.test_kwargs_filled",
    "وبتيكا_بلوت_تيست_تيست_كوارجس_فيليد_فاسيكولور": "optika.plot_test.test_kwargs_filled_facecolor",
    "وبتيكا_بلوت_تيست_تيست_هل_3_د_2_د": "optika.plot_test.test_is_3d_2d",
    "وبتيكا_بلوت_تيست_تيست_هل_3_د_3_د": "optika.plot_test.test_is_3d_3d",
    "وبتيكا_بلوت_تيست_تيست_هل_3_د_افتراضي_اكسيس": "optika.plot_test.test_is_3d_default_axes",
    "وبتيكا_بلوت_تيست_تيست_هل_3_د_ميكسيد": "optika.plot_test.test_is_3d_mixed",
    "وبتيكا_بلوت_كوارجس_فيليد": "optika.plot.kwargs_filled",
    "وبتيكا_بلوت_هل_3_د": "optika.plot.is_3d",
    "وبتيكا_زيرنيكيس_زيرنيك": "optika.zernikes.zernike",
    "وبتيكا_زيرنيكيس_زيرنيك_جرادينت": "optika.zernikes.zernike_gradient",
    "وبتيكا_زيرنيكيس_زيرنيك_مجموع": "optika.zernikes.zernike_sum",
    "وبتيكا_زيرنيكيس_زيرنيك_مجموع_جرادينت": "optika.zernikes.zernike_sum_gradient",
    "وبتيكا_زيرنيكيس_نول": "optika.zernikes.noll",
    "وبتيكا_سورفاسيس_سورفاك": "optika.surfaces.Surface",
    "وبتيكا_سورفاسيس_مجرد_سورفاك": "optika.surfaces.AbstractSurface",
    "وبتيكا_سورفاسيس_مجرد_سورفاك_بروباجات_ريس": "optika.surfaces.AbstractSurface.propagate_rays",
    "وبتيكا_سورفاسيس_مجرد_سورفاك_بلوت": "optika.surfaces.AbstractSurface.plot",
    "وبتيكا_ماتيريالس_بروفيليس_أسّي_ينتيرفاك_بروفيل": "optika.materials.profiles.ExponentialInterfaceProfile",
    "وبتيكا_ماتيريالس_بروفيليس_سينوسويدال_ينتيرفاك_بروفيل": "optika.materials.profiles.SinusoidalInterfaceProfile",
    "وبتيكا_ماتيريالس_بروفيليس_لينير_ينتيرفاك_بروفيل": "optika.materials.profiles.LinearInterfaceProfile",
    "وبتيكا_ماتيريالس_بروفيليس_مجرد_ينتيرفاك_بروفيل": "optika.materials.profiles.AbstractInterfaceProfile",
    "وبتيكا_ماتيريالس_بروفيليس_مجرد_ينتيرفاك_بروفيل_ترانسميسيفيتي": "optika.materials.profiles.AbstractInterfaceProfile.transmissivity",
    "وبتيكا_ماتيريالس_بروفيليس_مجرد_ينتيرفاك_بروفيل_ريفليكتيفيتي": "optika.materials.profiles.AbstractInterfaceProfile.reflectivity",
    "وبتيكا_ماتيريالس_بروفيليس_يرف_ينتيرفاك_بروفيل": "optika.materials.profiles.ErfInterfaceProfile",
    "وبتيكا_ماتيريالس_ماتريسيس_بروباجاتيون": "optika.materials.matrices.propagation",
    "وبتيكا_ماتيريالس_ماتريسيس_ترانسفير": "optika.materials.matrices.transfer",
    "وبتيكا_ماتيريالس_ماتريسيس_ريفراكتيون": "optika.materials.matrices.refraction",
    "وبتيكا_ماتيريالس_ميشيس_مجرد_ميش": "optika.materials.meshes.AbstractMesh",
    "وبتيكا_ماتيريالس_ميشيس_ميش": "optika.materials.meshes.Mesh",
    "وبتيكا_ميكسينس_برينتابل": "optika.mixins.Printable",
    "وبتيكا_ميكسينس_برينتابل_إلى_نص": "optika.mixins.Printable.to_string",
    "وبتيكا_ميكسينس_بلوتابل": "optika.mixins.Plottable",
    "وبتيكا_ميكسينس_بلوتابل_بلوت": "optika.mixins.Plottable.plot",
    "وبتيكا_ميكسينس_بيتشابل": "optika.mixins.Pitchable",
    "وبتيكا_ميكسينس_ترانسفورمابل": "optika.mixins.Transformable",
    "وبتيكا_ميكسينس_ترانسلاتابل": "optika.mixins.Translatable",
    "وبتيكا_ميكسينس_دكسف_وريتابل": "optika.mixins.DxfWritable",
    "وبتيكا_ميكسينس_دكسف_وريتابل_إلى_دكسف": "optika.mixins.DxfWritable.to_dxf",
    "وبتيكا_ميكسينس_رولابل": "optika.mixins.Rollable",
    "وبتيكا_ميكسينس_ريبلاسيبل": "optika.mixins.Replaceable",
    "وبتيكا_ميكسينس_ريبلاسيبل_ريبلاك": "optika.mixins.Replaceable.replace",
    "وبتيكا_ميكسينس_شابيد": "optika.mixins.Shaped",
    "وبتيكا_ميكسينس_ياوابل": "optika.mixins.Yawable",
}

OPTIKA_CONSTS = {
}

IMPORT_MODULES = ['optika', 'optika.materials.matrices', 'optika.materials.meshes', 'optika.materials.profiles', 'optika.mixins', 'optika.plot', 'optika.plot_test', 'optika.propagators', 'optika.surfaces', 'optika.zernikes']
IMPORT_CHECK = r"(?<![\w.])(?:optika)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPTIKA_HELP = [
    "# optika - مكتبة optika للغة APL",
]

_OPTIKA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _optika_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPTIKA_CONSTS:
        return OPTIKA_CONSTS[word]
    if word in OPTIKA_FUNCS:
        return OPTIKA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPTIKA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPTIKA_TOKEN.sub(_optika_replace, text)
