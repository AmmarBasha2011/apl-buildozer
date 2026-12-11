"""مولّد تلقائياً — مكتبة buildozer لـ APL.

مكتبة buildozer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية buildozer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUILDOZER_FUNCS = {
    "بويلدوزير_بويلدوبس_تشيكبين": "buildozer.buildops.checkbin",
    "بويلدوزير_بويلدوبس_دونلود": "buildozer.buildops.download",
    "بويلدوزير_بويلدوبس_رمدير": "buildozer.buildops.rmdir",
    "بويلدوزير_بويلدوبس_رينام": "buildozer.buildops.rename",
    "بويلدوزير_بويلدوبس_كمد": "buildozer.buildops.cmd",
    "بويلدوزير_بويلدوبس_كمد_يكسبيكت": "buildozer.buildops.cmd_expect",
    "بويلدوزير_بويلدوبس_كوماند_نتيجة": "buildozer.buildops.CommandResult",
    "بويلدوزير_بويلدوبس_مكدير": "buildozer.buildops.mkdir",
    "بويلدوزير_بويلدوبس_ملف_احذف": "buildozer.buildops.file_remove",
    "بويلدوزير_بويلدوبس_ملف_انسخ": "buildozer.buildops.file_copy",
    "بويلدوزير_بويلدوبس_ملف_كوبيتري": "buildozer.buildops.file_copytree",
    "بويلدوزير_بويلدوبس_ملف_مطابقات": "buildozer.buildops.file_matches",
    "بويلدوزير_بويلدوبس_ملف_يكستراكت": "buildozer.buildops.file_extract",
    "بويلدوزير_بويلدوبس_ملف_يكسيستس": "buildozer.buildops.file_exists",
    "بويلدوزير_بويلدوزير": "buildozer.Buildozer",
    "بويلدوزير_بويلدوزير_بريبار_فور_بويلد": "buildozer.Buildozer.prepare_for_build",
    "بويلدوزير_بويلدوزير_بويلد": "buildozer.Buildozer.build",
    "بويلدوزير_بويلدوزير_بويلد_ابليكاتيون": "buildozer.Buildozer.build_application",
    "بويلدوزير_بويلدوزير_تارجيتس": "buildozer.Buildozer.targets",
    "بويلدوزير_بويلدوزير_تشيك_ابليكاتيون_ريكويريمينتس": "buildozer.Buildozer.check_application_requirements",
    "بويلدوزير_بويلدوزير_تشيك_بويلد_لياوت": "buildozer.Buildozer.check_build_layout",
    "بويلدوزير_بويلدوزير_تشيك_جاردين_ريكويريمينتس": "buildozer.Buildozer.check_garden_requirements",
    "بويلدوزير_بويلدوزير_تشيك_روت": "buildozer.Buildozer.check_root",
    "بويلدوزير_بويلدوزير_تشيك_كونفيجوراتيون_توكينس": "buildozer.Buildozer.check_configuration_tokens",
    "بويلدوزير_بويلدوزير_جلب_فيرسيون": "buildozer.Buildozer.get_version",
    "بويلدوزير_بويلدوزير_شغّل_افتراضي": "buildozer.Buildozer.run_default",
    "بويلدوزير_بويلدوزير_شغّل_كوماند": "buildozer.Buildozer.run_command",
    "بويلدوزير_بويلدوزير_ضبط_تارجيت": "buildozer.Buildozer.set_target",
    "بويلدوزير_بويلدوزير_كلين_بلاتفورم": "buildozer.Buildozer.clean_platform",
    "بويلدوزير_بويلدوزير_كمد_ابكلين": "buildozer.Buildozer.cmd_appclean",
    "بويلدوزير_بويلدوزير_كمد_ديستكلين": "buildozer.Buildozer.cmd_distclean",
    "بويلدوزير_بويلدوزير_كمد_سيرف": "buildozer.Buildozer.cmd_serve",
    "بويلدوزير_بويلدوزير_كمد_ضبط_افتراضي": "buildozer.Buildozer.cmd_setdefault",
    "بويلدوزير_بويلدوزير_كمد_فيرسيون": "buildozer.Buildozer.cmd_version",
    "بويلدوزير_بويلدوزير_كمد_هيلب": "buildozer.Buildozer.cmd_help",
    "بويلدوزير_بويلدوزير_كمد_ينيت": "buildozer.Buildozer.cmd_init",
    "بويلدوزير_بويلدوزير_ميجرات_كونفيجوراتيون_توكينس": "buildozer.Buildozer.migrate_configuration_tokens",
    "بويلدوزير_بويلدوزير_ناميفي": "buildozer.Buildozer.namify",
    "بويلدوزير_بويلدوزير_وساج": "buildozer.Buildozer.usage",
    "بويلدوزير_تارجيت_تارجيت": "buildozer.target.Target",
    "بويلدوزير_تارجيت_تارجيت_تشيك_ريكويريمينتس": "buildozer.target.Target.check_requirements",
    "بويلدوزير_تارجيت_تارجيت_تشيك_كونفيجوراتيون_توكينس": "buildozer.target.Target.check_configuration_tokens",
    "بويلدوزير_تارجيت_تارجيت_جلب_افيلابل_باكاجيس": "buildozer.target.Target.get_available_packages",
    "بويلدوزير_تارجيت_تارجيت_جلب_كوستوم_كوماندس": "buildozer.target.Target.get_custom_commands",
    "بويلدوزير_تارجيت_تارجيت_شغّل_كوماندس": "buildozer.target.Target.run_commands",
    "بويلدوزير_تارجيت_تارجيت_كمد_حدّث": "buildozer.target.Target.cmd_update",
    "بويلدوزير_تارجيت_تارجيت_كمد_ديبلوي": "buildozer.target.Target.cmd_deploy",
    "بويلدوزير_تارجيت_تارجيت_كمد_ديبوج": "buildozer.target.Target.cmd_debug",
    "بويلدوزير_تارجيت_تارجيت_كمد_ريليس": "buildozer.target.Target.cmd_release",
    "بويلدوزير_تارجيت_تارجيت_كمد_سيرف": "buildozer.target.Target.cmd_serve",
    "بويلدوزير_تارجيت_تارجيت_كمد_شغّل": "buildozer.target.Target.cmd_run",
    "بويلدوزير_تارجيت_تارجيت_كمد_كلين": "buildozer.target.Target.cmd_clean",
    "بويلدوزير_تارجيت_تارجيت_كومبيل_بلاتفورم": "buildozer.target.Target.compile_platform",
    "بويلدوزير_تارجيت_تارجيت_مسار_ور_جيت_ورل": "buildozer.target.Target.path_or_git_url",
    "بويلدوزير_تارجيت_تارجيت_ينستال_بلاتفورم": "buildozer.target.Target.install_platform",
    "بويلدوزير_تارجيت_تارجيت_ينستال_ور_حدّث_ريبو": "buildozer.target.Target.install_or_update_repo",
    "بويلدوزير_تارجيت_نو_إعداد": "buildozer.target.no_config",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد": "buildozer.targets.android.TargetAndroid",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_بويلد_باكاج": "buildozer.targets.android.TargetAndroid.build_package",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_تشيك_ب_4_ا_سيجن_ينف": "buildozer.targets.android.TargetAndroid.check_p4a_sign_env",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_تشيك_ريكويريمينتس": "buildozer.targets.android.TargetAndroid.check_requirements",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_جلب_افيلابل_باكاجيس": "buildozer.targets.android.TargetAndroid.get_available_packages",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_جلب_ديست_دير": "buildozer.targets.android.TargetAndroid.get_dist_dir",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_جلب_ريليس_نمط": "buildozer.targets.android.TargetAndroid.get_release_mode",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_جلب_لوكال_ريسيبيس_دير": "buildozer.targets.android.TargetAndroid.get_local_recipes_dir",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_ادب": "buildozer.targets.android.TargetAndroid.cmd_adb",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_ب_4_ا": "buildozer.targets.android.TargetAndroid.cmd_p4a",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_ديبلوي": "buildozer.targets.android.TargetAndroid.cmd_deploy",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_ديبوج": "buildozer.targets.android.TargetAndroid.cmd_debug",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_ريليس": "buildozer.targets.android.TargetAndroid.cmd_release",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_شغّل": "buildozer.targets.android.TargetAndroid.cmd_run",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_كلين": "buildozer.targets.android.TargetAndroid.cmd_clean",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كمد_لوجكات": "buildozer.targets.android.TargetAndroid.cmd_logcat",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_كومبيل_بلاتفورم": "buildozer.targets.android.TargetAndroid.compile_platform",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_وارن_عند_ديبريكاتيد_توكينس": "buildozer.targets.android.TargetAndroid.warn_on_deprecated_tokens",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_يكسيكوت_بويلد_باكاج": "buildozer.targets.android.TargetAndroid.execute_build_package",
    "بويلدوزير_تارجيتس_اندرويد_تارجيت_اندرويد_ينستال_بلاتفورم": "buildozer.targets.android.TargetAndroid.install_platform",
    "بويلدوزير_تارجيتس_اندرويد_جلب_تارجيت": "buildozer.targets.android.get_target",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس": "buildozer.targets.ios.TargetIos",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_بويلد_باكاج": "buildozer.targets.ios.TargetIos.build_package",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_تشيك_ريكويريمينتس": "buildozer.targets.ios.TargetIos.check_requirements",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_تشيك_كونفيجوراتيون_توكينس": "buildozer.targets.ios.TargetIos.check_configuration_tokens",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_تولتشين": "buildozer.targets.ios.TargetIos.toolchain",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_جلب_افيلابل_باكاجيس": "buildozer.targets.ios.TargetIos.get_available_packages",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_حمّل_بليست_فروم_ملف": "buildozer.targets.ios.TargetIos.load_plist_from_file",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_فرّغ_بليست_إلى_ملف": "buildozer.targets.ios.TargetIos.dump_plist_to_file",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_كسكوديبويلد": "buildozer.targets.ios.TargetIos.xcodebuild",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_كمد_ديبلوي": "buildozer.targets.ios.TargetIos.cmd_deploy",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_كمد_شغّل": "buildozer.targets.ios.TargetIos.cmd_run",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_كمد_قائمة_يدينتيتيس": "buildozer.targets.ios.TargetIos.cmd_list_identities",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_كمد_كسكود": "buildozer.targets.ios.TargetIos.cmd_xcode",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_كومبيل_بلاتفورم": "buildozer.targets.ios.TargetIos.compile_platform",
    "بويلدوزير_تارجيتس_يوس_تارجيت_يوس_ينستال_بلاتفورم": "buildozer.targets.ios.TargetIos.install_platform",
    "بويلدوزير_تارجيتس_يوس_جلب_تارجيت": "buildozer.targets.ios.get_target",
    "بويلدوزير_جسونستور_جسون_ستور": "buildozer.jsonstore.JsonStore",
    "بويلدوزير_جسونستور_جسون_ستور_تزامن": "buildozer.jsonstore.JsonStore.sync",
    "بويلدوزير_جسونستور_جسون_ستور_جلب": "buildozer.jsonstore.JsonStore.get",
    "بويلدوزير_جسونستور_جسون_ستور_مفاتيح": "buildozer.jsonstore.JsonStore.keys",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير": "buildozer.specparser.SpecParser",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_ابلي_بروفيل": "buildozer.specparser.SpecParser.apply_profile",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_اقرأ": "buildozer.specparser.SpecParser.read",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_اقرأ_قاموس": "buildozer.specparser.SpecParser.read_dict",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_اقرأ_ملف": "buildozer.specparser.SpecParser.read_file",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_اقرأ_نص": "buildozer.specparser.SpecParser.read_string",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_جيتبولديفاولت": "buildozer.specparser.SpecParser.getbooldefault",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_جيتديفاولت": "buildozer.specparser.SpecParser.getdefault",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_جيتليست": "buildozer.specparser.SpecParser.getlist",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_جيتليستفالويس": "buildozer.specparser.SpecParser.getlistvalues",
    "بويلدوزير_سبيكبارسير_سبيك_بارسير_وبتيونكسفورم": "buildozer.specparser.SpecParser.optionxform",
    "بويلدوزير_سكريبتس_ريموت_بويلدوزير_ريموت": "buildozer.scripts.remote.BuildozerRemote",
    "بويلدوزير_سكريبتس_ريموت_بويلدوزير_ريموت_شغّل_كوماند": "buildozer.scripts.remote.BuildozerRemote.run_command",
    "بويلدوزير_سكريبتس_ريموت_مين": "buildozer.scripts.remote.main",
    "بويلدوزير_سكريبتس_كلينت_مين": "buildozer.scripts.client.main",
    "بويلدوزير_لوجير_لوجير": "buildozer.logger.Logger",
    "بويلدوزير_لوجير_لوجير_خطأ": "buildozer.logger.Logger.error",
    "بويلدوزير_لوجير_لوجير_ديبوج": "buildozer.logger.Logger.debug",
    "بويلدوزير_لوجير_لوجير_سجل": "buildozer.logger.Logger.log",
    "بويلدوزير_لوجير_لوجير_سجل_ينف": "buildozer.logger.Logger.log_env",
    "بويلدوزير_لوجير_لوجير_ضبط_ليفيل": "buildozer.logger.Logger.set_level",
    "بويلدوزير_لوجير_لوجير_معلومات": "buildozer.logger.Logger.info",
    "بويلدوزير_يكسيبتيونس_بويلدوزير_استثناء": "buildozer.exceptions.BuildozerException",
    "بويلدوزير_يكسيبتيونس_بويلدوزير_كوماند_استثناء": "buildozer.exceptions.BuildozerCommandException",
}

BUILDOZER_CONSTS = {
    "بويلدوزير_بويلدوبس_PIPE": "buildozer.buildops.PIPE",
    "بويلدوزير_تارجيتس_اندرويد_MSG_P4A_ريكومينديد_NDK_ERROR": "buildozer.targets.android.MSG_P4A_RECOMMENDED_NDK_ERROR",
    "بويلدوزير_تارجيتس_اندرويد_USE_COLOR": "buildozer.targets.android.USE_COLOR",
    "بويلدوزير_تارجيتس_اندرويد_WSL": "buildozer.targets.android.WSL",
    "بويلدوزير_تارجيتس_اندرويد_اباتش_ANT_فيرسيون": "buildozer.targets.android.APACHE_ANT_VERSION",
    "بويلدوزير_تارجيتس_اندرويد_افتراضي_SDK_TAG": "buildozer.targets.android.DEFAULT_SDK_TAG",
    "بويلدوزير_تارجيتس_اندرويد_افتراضي_اندرويد_NDK_فيرسيون": "buildozer.targets.android.DEFAULT_ANDROID_NDK_VERSION",
    "بويلدوزير_تارجيتس_اندرويد_اندرويد_API": "buildozer.targets.android.ANDROID_API",
    "بويلدوزير_تارجيتس_اندرويد_اندرويد_مينابي": "buildozer.targets.android.ANDROID_MINAPI",
    "بويلدوزير_تارجيتس_يوس_PHP_تيمبلات": "buildozer.targets.ios.PHP_TEMPLATE",
    "بويلدوزير_سيمبل_HTTP_سيرفير_PORT": "buildozer.SIMPLE_HTTP_SERVER_PORT",
    "بويلدوزير_لوجير_BLACK": "buildozer.logger.BLACK",
    "بويلدوزير_لوجير_BLUE": "buildozer.logger.BLUE",
    "بويلدوزير_لوجير_BOLD_SEQ": "buildozer.logger.BOLD_SEQ",
    "بويلدوزير_لوجير_RED": "buildozer.logger.RED",
    "بويلدوزير_لوجير_RESET_SEQ": "buildozer.logger.RESET_SEQ",
    "بويلدوزير_لوجير_USE_COLOR": "buildozer.logger.USE_COLOR",
    "بويلدوزير_لوجير_لوجير_DEBUG": "buildozer.logger.Logger.DEBUG",
    "بويلدوزير_لوجير_لوجير_ERROR": "buildozer.logger.Logger.ERROR",
    "بويلدوزير_لوجير_لوجير_INFO": "buildozer.logger.Logger.INFO",
    "بويلدوزير_لوجير_لوجير_LOG_ليفيلس_T": "buildozer.logger.Logger.LOG_LEVELS_T",
}

IMPORT_MODULES = ['buildozer', 'buildozer.buildops', 'buildozer.exceptions', 'buildozer.jsonstore', 'buildozer.logger', 'buildozer.scripts.client', 'buildozer.scripts.remote', 'buildozer.specparser', 'buildozer.target', 'buildozer.targets.android', 'buildozer.targets.ios']
IMPORT_CHECK = r"(?<![\w.])(?:buildozer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUILDOZER_HELP = [
    "# buildozer - مكتبة buildozer للغة APL",
]

_BUILDOZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _buildozer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUILDOZER_CONSTS:
        return BUILDOZER_CONSTS[word]
    if word in BUILDOZER_FUNCS:
        return BUILDOZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUILDOZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUILDOZER_TOKEN.sub(_buildozer_replace, text)
