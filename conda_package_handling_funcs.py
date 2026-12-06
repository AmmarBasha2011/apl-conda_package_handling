"""مولّد تلقائياً — مكتبة conda_package_handling لـ APL.

مكتبة conda_package_handling للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية conda_package_handling، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONDA_PACKAGE_HANDLING_FUNCS = {
    "كوندا_باكاج_هاندلينج_ابي_إنشاء": "conda_package_handling.api.create",
    "كوندا_باكاج_هاندلينج_ابي_ترانسموت": "conda_package_handling.api.transmute",
    "كوندا_باكاج_هاندلينج_ابي_جلب_افتراضي_يكستراكتيد_فولدير": "conda_package_handling.api.get_default_extracted_folder",
    "كوندا_باكاج_هاندلينج_ابي_جلب_بكج_ديتيلس": "conda_package_handling.api.get_pkg_details",
    "كوندا_باكاج_هاندلينج_ابي_قائمة_كونتينتس": "conda_package_handling.api.list_contents",
    "كوندا_باكاج_هاندلينج_ابي_يكستراكت": "conda_package_handling.api.extract",
    "كوندا_باكاج_هاندلينج_تاربال_إنشاء_كومبريسيد_تاربال": "conda_package_handling.tarball.create_compressed_tarball",
    "كوندا_باكاج_هاندلينج_تاربال_كوندا_تار_BZ_2": "conda_package_handling.tarball.CondaTarBZ2",
    "كوندا_باكاج_هاندلينج_تاربال_كوندا_تار_BZ_2_إنشاء": "conda_package_handling.tarball.CondaTarBZ2.create",
    "كوندا_باكاج_هاندلينج_تاربال_كوندا_تار_BZ_2_جلب_بكج_ديتيلس": "conda_package_handling.tarball.CondaTarBZ2.get_pkg_details",
    "كوندا_باكاج_هاندلينج_تاربال_كوندا_تار_BZ_2_سوبورتيد": "conda_package_handling.tarball.CondaTarBZ2.supported",
    "كوندا_باكاج_هاندلينج_تاربال_كوندا_تار_BZ_2_قائمة_كونتينتس": "conda_package_handling.tarball.CondaTarBZ2.list_contents",
    "كوندا_باكاج_هاندلينج_تاربال_كوندا_تار_BZ_2_يكستراكت": "conda_package_handling.tarball.CondaTarBZ2.extract",
    "كوندا_باكاج_هاندلينج_فاليدات_فاليدات_كونفيرتيد_فيليس_طابق": "conda_package_handling.validate.validate_converted_files_match",
    "كوندا_باكاج_هاندلينج_فاليدات_فاليدات_كونفيرتيد_فيليس_طابق_ستريمينج": "conda_package_handling.validate.validate_converted_files_match_streaming",
    "كوندا_باكاج_هاندلينج_فاليدات_هاش_فن": "conda_package_handling.validate.hash_fn",
    "كوندا_باكاج_هاندلينج_كلي_بارس_ارجس": "conda_package_handling.cli.parse_args",
    "كوندا_باكاج_هاندلينج_كلي_بويلد_بارسير": "conda_package_handling.cli.build_parser",
    "كوندا_باكاج_هاندلينج_كلي_مين": "conda_package_handling.cli.main",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_كوندا_فورمات_ف_2": "conda_package_handling.conda_fmt.CondaFormat_v2",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_كوندا_فورمات_ف_2_إنشاء": "conda_package_handling.conda_fmt.CondaFormat_v2.create",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_كوندا_فورمات_ف_2_جلب_بكج_ديتيلس": "conda_package_handling.conda_fmt.CondaFormat_v2.get_pkg_details",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_كوندا_فورمات_ف_2_سوبورتيد": "conda_package_handling.conda_fmt.CondaFormat_v2.supported",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_كوندا_فورمات_ف_2_قائمة_كونتينتس": "conda_package_handling.conda_fmt.CondaFormat_v2.list_contents",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_كوندا_فورمات_ف_2_يكستراكت": "conda_package_handling.conda_fmt.CondaFormat_v2.extract",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_كوندا_فورمات_ف_2_يكستراكت_معلومات": "conda_package_handling.conda_fmt.CondaFormat_v2.extract_info",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_ليجاسي_كومبريسور": "conda_package_handling.conda_fmt.LegacyCompressor",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_ليجاسي_كومبريسور_تدفق_وريتير": "conda_package_handling.conda_fmt.LegacyCompressor.stream_writer",
    "كوندا_باكاج_هاندلينج_وتيلس_انونيميز_تارينفو": "conda_package_handling.utils.anonymize_tarinfo",
    "كوندا_باكاج_هاندلينج_وتيلس_تشيكسوم": "conda_package_handling.utils.checksum",
    "كوندا_باكاج_هاندلينج_وتيلس_تشيكسومس": "conda_package_handling.utils.checksums",
    "كوندا_باكاج_هاندلينج_وتيلس_تمب_تشدير": "conda_package_handling.utils.tmp_chdir",
    "كوندا_باكاج_هاندلينج_وتيلس_جلب_يكسيكوتور": "conda_package_handling.utils.get_executor",
    "كوندا_باكاج_هاندلينج_وتيلس_دومي_يكسيكوتور": "conda_package_handling.utils.DummyExecutor",
    "كوندا_باكاج_هاندلينج_وتيلس_دومي_يكسيكوتور_طبّق": "conda_package_handling.utils.DummyExecutor.map",
    "كوندا_باكاج_هاندلينج_وتيلس_شا_256_تشيكسوم": "conda_package_handling.utils.sha256_checksum",
    "كوندا_باكاج_هاندلينج_وتيلس_صفّي_فيليس": "conda_package_handling.utils.filter_files",
    "كوندا_باكاج_هاندلينج_وتيلس_صفّي_معلومات_فيليس": "conda_package_handling.utils.filter_info_files",
    "كوندا_باكاج_هاندلينج_وتيلس_مد_5_تشيكسوم": "conda_package_handling.utils.md5_checksum",
    "كوندا_باكاج_هاندلينج_وتيلس_هل_معلومات_ميمبير_مسار": "conda_package_handling.utils.is_info_member_path",
    "كوندا_باكاج_هاندلينج_وتيلس_ينسور_قائمة": "conda_package_handling.utils.ensure_list",
    "كوندا_باكاج_هاندلينج_يكسيبتيونس_ارتشيف_كريتيون_خطأ": "conda_package_handling.exceptions.ArchiveCreationError",
    "كوندا_باكاج_هاندلينج_يكسيبتيونس_كاس_ينسينسيتيف_ملف_سيستيم_خطأ": "conda_package_handling.exceptions.CaseInsensitiveFileSystemError",
    "كوندا_باكاج_هاندلينج_يكسيبتيونس_كونفيرسيون_خطأ": "conda_package_handling.exceptions.ConversionError",
    "كوندا_باكاج_هاندلينج_يكسيبتيونس_ينفاليد_ارتشيف_خطأ": "conda_package_handling.exceptions.InvalidArchiveError",
    "كوندا_باكاج_هاندلينج_ينتيرفاك_مجرد_أساس_فورمات": "conda_package_handling.interface.AbstractBaseFormat",
    "كوندا_باكاج_هاندلينج_ينتيرفاك_مجرد_أساس_فورمات_إنشاء": "conda_package_handling.interface.AbstractBaseFormat.create",
    "كوندا_باكاج_هاندلينج_ينتيرفاك_مجرد_أساس_فورمات_جلب_بكج_ديتيلس": "conda_package_handling.interface.AbstractBaseFormat.get_pkg_details",
    "كوندا_باكاج_هاندلينج_ينتيرفاك_مجرد_أساس_فورمات_سوبورتيد": "conda_package_handling.interface.AbstractBaseFormat.supported",
    "كوندا_باكاج_هاندلينج_ينتيرفاك_مجرد_أساس_فورمات_قائمة_كونتينتس": "conda_package_handling.interface.AbstractBaseFormat.list_contents",
    "كوندا_باكاج_هاندلينج_ينتيرفاك_مجرد_أساس_فورمات_يكستراكت": "conda_package_handling.interface.AbstractBaseFormat.extract",
}

CONDA_PACKAGE_HANDLING_CONSTS = {
    "كوندا_باكاج_هاندلينج_ابي_ZSTD_كومبريس_LEVEL": "conda_package_handling.api.ZSTD_COMPRESS_LEVEL",
    "كوندا_باكاج_هاندلينج_ابي_ZSTD_كومبريس_ثريدس": "conda_package_handling.api.ZSTD_COMPRESS_THREADS",
    "كوندا_باكاج_هاندلينج_ابي_ثريدساف_يكستراكت": "conda_package_handling.api.THREADSAFE_EXTRACT",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_CONDA_باكاج_فورمات_فيرسيون": "conda_package_handling.conda_fmt.CONDA_PACKAGE_FORMAT_VERSION",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_ZIP_ستوريد": "conda_package_handling.conda_fmt.ZIP_STORED",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_ZSTD_كومبريس_LEVEL": "conda_package_handling.conda_fmt.ZSTD_COMPRESS_LEVEL",
    "كوندا_باكاج_هاندلينج_كوندا_فمت_ZSTD_كومبريس_ثريدس": "conda_package_handling.conda_fmt.ZSTD_COMPRESS_THREADS",
    "كوندا_باكاج_هاندلينج_يكسيبتيونس_ينوينت": "conda_package_handling.exceptions.ENOENT",
}

IMPORT_MODULES = ['conda_package_handling', 'conda_package_handling.api', 'conda_package_handling.cli', 'conda_package_handling.conda_fmt', 'conda_package_handling.exceptions', 'conda_package_handling.interface', 'conda_package_handling.tarball', 'conda_package_handling.utils', 'conda_package_handling.validate']
IMPORT_CHECK = r"(?<![\w.])(?:conda_package_handling)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONDA_PACKAGE_HANDLING_HELP = [
    "# conda_package_handling - مكتبة conda_package_handling للغة APL",
]

_CONDA_PACKAGE_HANDLING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _conda_package_handling_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONDA_PACKAGE_HANDLING_CONSTS:
        return CONDA_PACKAGE_HANDLING_CONSTS[word]
    if word in CONDA_PACKAGE_HANDLING_FUNCS:
        return CONDA_PACKAGE_HANDLING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONDA_PACKAGE_HANDLING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONDA_PACKAGE_HANDLING_TOKEN.sub(_conda_package_handling_replace, text)
