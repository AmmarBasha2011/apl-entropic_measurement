"""مولّد تلقائياً — مكتبة entropic_measurement لـ APL.

مكتبة entropic_measurement للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية entropic_measurement، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENTROPIC_MEASUREMENT_FUNCS = {
    "ينتروبيك_ميسوريمينت_كوريكتيون_ينتروبيك_انحياز_كوريكتور": "entropic_measurement.correction.EntropicBiasCorrector",
    "ينتروبيك_ميسوريمينت_كوريكتيون_ينتروبيك_انحياز_كوريكتور_كوريكت": "entropic_measurement.correction.EntropicBiasCorrector.correct",
    "ينتروبيك_ميسوريمينت_لوجير_ينتروبيك_لوجير": "entropic_measurement.logger.EntropicLogger",
    "ينتروبيك_ميسوريمينت_لوجير_ينتروبيك_لوجير_امسح": "entropic_measurement.logger.EntropicLogger.clear",
    "ينتروبيك_ميسوريمينت_لوجير_ينتروبيك_لوجير_ريكورد": "entropic_measurement.logger.EntropicLogger.record",
    "ينتروبيك_ميسوريمينت_لوجير_ينتروبيك_لوجير_يكسبورت": "entropic_measurement.logger.EntropicLogger.export",
    "ينتروبيك_ميسوريمينت_ميسوريمينت_ميسوريمينت": "entropic_measurement.measurement.Measurement",
    "ينتروبيك_ميسوريمينت_وتيلس_ميسور_اند_كوريكت": "entropic_measurement.utils.measure_and_correct",
    "ينتروبيك_ميسوريمينت_ينتروبي_ينتروبي_يستيماتور": "entropic_measurement.entropy.EntropyEstimator",
    "ينتروبيك_ميسوريمينت_ينتروبي_ينتروبي_يستيماتور_شانون_ينتروبي": "entropic_measurement.entropy.EntropyEstimator.shannon_entropy",
    "ينتروبيك_ميسوريمينت_ينتروبي_ينتروبي_يستيماتور_كولباك_ليبلير": "entropic_measurement.entropy.EntropyEstimator.kullback_leibler",
}

ENTROPIC_MEASUREMENT_CONSTS = {
}

IMPORT_MODULES = ['entropic_measurement', 'entropic_measurement.correction', 'entropic_measurement.entropy', 'entropic_measurement.logger', 'entropic_measurement.measurement', 'entropic_measurement.utils']
IMPORT_CHECK = r"(?<![\w.])(?:entropic_measurement)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENTROPIC_MEASUREMENT_HELP = [
    "# entropic_measurement - مكتبة entropic_measurement للغة APL",
]

_ENTROPIC_MEASUREMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _entropic_measurement_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENTROPIC_MEASUREMENT_CONSTS:
        return ENTROPIC_MEASUREMENT_CONSTS[word]
    if word in ENTROPIC_MEASUREMENT_FUNCS:
        return ENTROPIC_MEASUREMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENTROPIC_MEASUREMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENTROPIC_MEASUREMENT_TOKEN.sub(_entropic_measurement_replace, text)
