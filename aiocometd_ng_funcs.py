"""مولّد تلقائياً — مكتبة aiocometd_ng لـ APL.

مكتبة aiocometd_ng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiocometd_ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOCOMETD_NG_FUNCS = {
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس": "aiocometd_ng.transports.base.TransportBase",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_أغلق": "aiocometd_ng.transports.base.TransportBase.close",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_انتظار_فور_حالة": "aiocometd_ng.transports.base.TransportBase.wait_for_state",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_بوبليش": "aiocometd_ng.transports.base.TransportBase.publish",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_ديسكونيكت": "aiocometd_ng.transports.base.TransportBase.disconnect",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_سوبسكريب": "aiocometd_ng.transports.base.TransportBase.subscribe",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_كونيكت": "aiocometd_ng.transports.base.TransportBase.connect",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_هاندشاك": "aiocometd_ng.transports.base.TransportBase.handshake",
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_ونسوبسكريب": "aiocometd_ng.transports.base.TransportBase.unsubscribe",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت": "aiocometd_ng.transports.abc.Transport",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_أغلق": "aiocometd_ng.transports.abc.Transport.close",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_انتظار_فور_حالة": "aiocometd_ng.transports.abc.Transport.wait_for_state",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_بوبليش": "aiocometd_ng.transports.abc.Transport.publish",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_ديسكونيكت": "aiocometd_ng.transports.abc.Transport.disconnect",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_سوبسكريب": "aiocometd_ng.transports.abc.Transport.subscribe",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_كونيكت": "aiocometd_ng.transports.abc.Transport.connect",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_هاندشاك": "aiocometd_ng.transports.abc.Transport.handshake",
    "يوكوميتد_نج_ترانسبورتس_ابك_ترانسبورت_ونسوبسكريب": "aiocometd_ng.transports.abc.Transport.unsubscribe",
    "يوكوميتد_نج_ترانسبورتس_ريجيستري_إنشاء_ترانسبورت": "aiocometd_ng.transports.registry.create_transport",
    "يوكوميتد_نج_ترانسبورتس_ريجيستري_ريجيستير_ترانسبورت": "aiocometd_ng.transports.registry.register_transport",
    "يوكوميتد_نج_ترانسبورتس_لونج_بولينج_لونج_بولينج_ترانسبورت": "aiocometd_ng.transports.long_polling.LongPollingTransport",
    "يوكوميتد_نج_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت": "aiocometd_ng.transports.websocket.WebSocketTransport",
    "يوكوميتد_نج_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_أغلق": "aiocometd_ng.transports.websocket.WebSocketTransport.close",
    "يوكوميتد_نج_ترانسبورتس_ويبسوكيت_ويب_سوكيت_فاكتوري": "aiocometd_ng.transports.websocket.WebSocketFactory",
    "يوكوميتد_نج_ترانسبورتس_ويبسوكيت_ويب_سوكيت_فاكتوري_أغلق": "aiocometd_ng.transports.websocket.WebSocketFactory.close",
    "يوكوميتد_نج_كلينت_كلينت": "aiocometd_ng.client.Client",
    "يوكوميتد_نج_كلينت_كلينت_أغلق": "aiocometd_ng.client.Client.close",
    "يوكوميتد_نج_كلينت_كلينت_افتح": "aiocometd_ng.client.Client.open",
    "يوكوميتد_نج_كلينت_كلينت_بوبليش": "aiocometd_ng.client.Client.publish",
    "يوكوميتد_نج_كلينت_كلينت_ريسيف": "aiocometd_ng.client.Client.receive",
    "يوكوميتد_نج_كلينت_كلينت_سوبسكريب": "aiocometd_ng.client.Client.subscribe",
    "يوكوميتد_نج_كلينت_كلينت_ونسوبسكريب": "aiocometd_ng.client.Client.unsubscribe",
    "يوكوميتد_نج_كونستانتس_ترانسبورت_حالة": "aiocometd_ng.constants.TransportState",
    "يوكوميتد_نج_كونستانتس_كونيكتيون_نوع": "aiocometd_ng.constants.ConnectionType",
    "يوكوميتد_نج_كونستانتس_ميتا_تشانيل": "aiocometd_ng.constants.MetaChannel",
    "يوكوميتد_نج_وتيلس_جلب_خطأ_ارجس": "aiocometd_ng.utils.get_error_args",
    "يوكوميتد_نج_وتيلس_جلب_خطأ_كود": "aiocometd_ng.utils.get_error_code",
    "يوكوميتد_نج_وتيلس_جلب_خطأ_ميساج": "aiocometd_ng.utils.get_error_message",
    "يوكوميتد_نج_وتيلس_ديفير": "aiocometd_ng.utils.defer",
    "يوكوميتد_نج_وتيلس_هل_اوث_خطأ_ميساج": "aiocometd_ng.utils.is_auth_error_message",
    "يوكوميتد_نج_وتيلس_هل_سيرفير_خطأ_ميساج": "aiocometd_ng.utils.is_server_error_message",
    "يوكوميتد_نج_وتيلس_هل_ماتشينج_ريسبونس": "aiocometd_ng.utils.is_matching_response",
    "يوكوميتد_نج_وتيلس_هل_يفينت_ميساج": "aiocometd_ng.utils.is_event_message",
    "يوكوميتد_نج_يكستينسيونس_اوث_يكستينسيون": "aiocometd_ng.extensions.AuthExtension",
    "يوكوميتد_نج_يكستينسيونس_اوث_يكستينسيون_اوثينتيكات": "aiocometd_ng.extensions.AuthExtension.authenticate",
    "يوكوميتد_نج_يكستينسيونس_يكستينسيون": "aiocometd_ng.extensions.Extension",
    "يوكوميتد_نج_يكستينسيونس_يكستينسيون_اوتجوينج": "aiocometd_ng.extensions.Extension.outgoing",
    "يوكوميتد_نج_يكستينسيونس_يكستينسيون_ينكومينج": "aiocometd_ng.extensions.Extension.incoming",
    "يوكوميتد_نج_يكسيبتيونس_ترانسبورت_خطأ": "aiocometd_ng.exceptions.TransportError",
    "يوكوميتد_نج_يكسيبتيونس_ترانسبورت_كونيكتيون_كلوسيد": "aiocometd_ng.exceptions.TransportConnectionClosed",
    "يوكوميتد_نج_يكسيبتيونس_ترانسبورت_مهلة_خطأ": "aiocometd_ng.exceptions.TransportTimeoutError",
    "يوكوميتد_نج_يكسيبتيونس_ترانسبورت_ينفاليد_وبيراتيون": "aiocometd_ng.exceptions.TransportInvalidOperation",
    "يوكوميتد_نج_يكسيبتيونس_سيرفير_خطأ": "aiocometd_ng.exceptions.ServerError",
    "يوكوميتد_نج_يكسيبتيونس_كلينت_خطأ": "aiocometd_ng.exceptions.ClientError",
    "يوكوميتد_نج_يكسيبتيونس_كلينت_ينفاليد_وبيراتيون": "aiocometd_ng.exceptions.ClientInvalidOperation",
    "يوكوميتد_نج_يكسيبتيونس_يوكوميتد_استثناء": "aiocometd_ng.exceptions.AiocometdException",
}

AIOCOMETD_NG_CONSTS = {
    "يوكوميتد_نج_ترانسبورتس_أساس_ترانسبورت_أساس_ريكويست_مهلة_ينكريس_عامل": "aiocometd_ng.transports.base.TransportBase.REQUEST_TIMEOUT_INCREASE_FACTOR",
    "يوكوميتد_نج_كلينت_سيرفيك_تشانيل_بريفيكس": "aiocometd_ng.client.SERVICE_CHANNEL_PREFIX",
    "يوكوميتد_نج_كونستانتس_META_تشانيل_بريفيكس": "aiocometd_ng.constants.META_CHANNEL_PREFIX",
    "يوكوميتد_نج_كونستانتس_سيرفيك_تشانيل_بريفيكس": "aiocometd_ng.constants.SERVICE_CHANNEL_PREFIX",
    "يوكوميتد_نج_كونستانتس_ميتا_تشانيل_ديسكونيكت": "aiocometd_ng.constants.MetaChannel.DISCONNECT",
    "يوكوميتد_نج_كونستانتس_ميتا_تشانيل_سوبسكريب": "aiocometd_ng.constants.MetaChannel.SUBSCRIBE",
    "يوكوميتد_نج_كونستانتس_ميتا_تشانيل_كونيكت": "aiocometd_ng.constants.MetaChannel.CONNECT",
    "يوكوميتد_نج_كونستانتس_ميتا_تشانيل_هاندشاك": "aiocometd_ng.constants.MetaChannel.HANDSHAKE",
    "يوكوميتد_نج_كونستانتس_ميتا_تشانيل_ونسوبسكريب": "aiocometd_ng.constants.MetaChannel.UNSUBSCRIBE",
    "يوكوميتد_نج_وتيلس_META_تشانيل_بريفيكس": "aiocometd_ng.utils.META_CHANNEL_PREFIX",
    "يوكوميتد_نج_وتيلس_سيرفيك_تشانيل_بريفيكس": "aiocometd_ng.utils.SERVICE_CHANNEL_PREFIX",
}

IMPORT_MODULES = ['aiocometd_ng', 'aiocometd_ng.client', 'aiocometd_ng.constants', 'aiocometd_ng.exceptions', 'aiocometd_ng.extensions', 'aiocometd_ng.transports.abc', 'aiocometd_ng.transports.base', 'aiocometd_ng.transports.long_polling', 'aiocometd_ng.transports.registry', 'aiocometd_ng.transports.websocket', 'aiocometd_ng.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiocometd_ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOCOMETD_NG_HELP = [
    "# aiocometd_ng - مكتبة aiocometd_ng للغة APL",
]

_AIOCOMETD_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiocometd_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOCOMETD_NG_CONSTS:
        return AIOCOMETD_NG_CONSTS[word]
    if word in AIOCOMETD_NG_FUNCS:
        return AIOCOMETD_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOCOMETD_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOCOMETD_NG_TOKEN.sub(_aiocometd_ng_replace, text)
