"""مولّد تلقائياً — مكتبة scanlt3d لـ APL.

مكتبة scanlt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scanlt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCANLT3D_FUNCS = {
    "سكانلت_ابي_ديبث_يستيماتور": "scanlt.api.DepthEstimator",
    "سكانلت_ابي_ديبث_يستيماتور_بريديكت": "scanlt.api.DepthEstimator.predict",
    "سكانلت_ابي_ديتيكتور": "scanlt.api.Detector",
    "سكانلت_ابي_ديتيكتور_بريديكت": "scanlt.api.Detector.predict",
    "سكانلت_ابي_ديتيكتيون": "scanlt.api.Detection",
    "سكانلت_ابي_ديمو_ويبكام": "scanlt.api.demo_webcam",
    "سكانلت_ابي_شغّل": "scanlt.api.run",
    "سكانلت_ابي_فرام_ساورك": "scanlt.api.FrameSource",
    "سكانلت_ابي_نتيجة": "scanlt.api.Result",
    "سكانلت_ابي_ويبكام_ساورك": "scanlt.api.WebcamSource",
    "سكانلت_باكيندس_باكيند_تشويك": "scanlt.backends.BackendChoice",
    "سكانلت_باكيندس_تشوس_باكيند": "scanlt.backends.choose_backend",
    "سكانلت_موديل_زو_جلب_افتراضي_يولو_سيج_سبيكس": "scanlt.model_zoo.get_default_yolo_seg_specs",
    "سكانلت_موديل_زو_موديل_سبيك": "scanlt.model_zoo.ModelSpec",
    "سكانلت_موديل_زو_ينسور_موديل": "scanlt.model_zoo.ensure_model",
    "سكانلت_هو_جلب_هاردوار_معلومات": "scanlt.hw.get_hardware_info",
    "سكانلت_هو_هاردوار_معلومات": "scanlt.hw.HardwareInfo",
    "سكانلت_ونكس_يولو_سيج_ونكس_يولو_سيج_ديتيكتور": "scanlt.onnx_yolo_seg.OnnxYoloSegDetector",
    "سكانلت_ونكس_يولو_سيج_ونكس_يولو_سيج_ديتيكتور_بريديكت": "scanlt.onnx_yolo_seg.OnnxYoloSegDetector.predict",
    "سكانلت_ونكس_يولو_سيج_يولو_سيج_إعداد": "scanlt.onnx_yolo_seg.YoloSegConfig",
}

SCANLT3D_CONSTS = {
    "سكانلت_RUST_افيلابل": "scanlt.RUST_AVAILABLE",
}

IMPORT_MODULES = ['scanlt', 'scanlt.api', 'scanlt.backends', 'scanlt.hw', 'scanlt.model_zoo', 'scanlt.onnx_yolo_seg']
IMPORT_CHECK = r"(?<![\w.])(?:scanlt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCANLT3D_HELP = [
    "# scanlt3d - مكتبة scanlt للغة APL",
]

_SCANLT3D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scanlt3d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCANLT3D_CONSTS:
        return SCANLT3D_CONSTS[word]
    if word in SCANLT3D_FUNCS:
        return SCANLT3D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCANLT3D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCANLT3D_TOKEN.sub(_scanlt3d_replace, text)
