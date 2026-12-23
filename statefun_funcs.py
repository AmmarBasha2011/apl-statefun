"""مولّد تلقائياً — مكتبة statefun لـ APL.

مكتبة statefun للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية statefun، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STATEFUN_FUNCS = {
    "مكتبة_ريكويست_ريبلي_ف_3_ديليد_ميساج": "statefun.request_reply_v3.DelayedMessage",
    "مكتبة_ريكويست_ريبلي_ف_3_ريكويست_ريبلي_هاندلير": "statefun.request_reply_v3.RequestReplyHandler",
    "مكتبة_ريكويست_ريبلي_ف_3_ريكويست_ريبلي_هاندلير_هاندل_اسينك": "statefun.request_reply_v3.RequestReplyHandler.handle_async",
    "مكتبة_ريكويست_ريبلي_ف_3_ريكويست_ريبلي_هاندلير_هاندل_تزامن": "statefun.request_reply_v3.RequestReplyHandler.handle_sync",
    "مكتبة_ريكويست_ريبلي_ف_3_سدك_ادريس_فروم_ب": "statefun.request_reply_v3.sdk_address_from_pb",
    "مكتبة_ريكويست_ريبلي_ف_3_كوليكت_ديليد": "statefun.request_reply_v3.collect_delayed",
    "مكتبة_ريكويست_ريبلي_ف_3_كوليكت_سوكسيس": "statefun.request_reply_v3.collect_success",
    "مكتبة_ريكويست_ريبلي_ف_3_كوليكت_فيلور": "statefun.request_reply_v3.collect_failure",
    "مكتبة_ريكويست_ريبلي_ف_3_كوليكت_كانسيلاتيونس": "statefun.request_reply_v3.collect_cancellations",
    "مكتبة_ريكويست_ريبلي_ف_3_كوليكت_موتاتيونس": "statefun.request_reply_v3.collect_mutations",
    "مكتبة_ريكويست_ريبلي_ف_3_كوليكت_ميساجيس": "statefun.request_reply_v3.collect_messages",
    "مكتبة_ريكويست_ريبلي_ف_3_كوليكت_يجريس": "statefun.request_reply_v3.collect_egress",
    "مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست": "statefun.request_reply_v3.UserFacingContext",
    "مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_سيند": "statefun.request_reply_v3.UserFacingContext.send",
    "مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_سيند_بعد": "statefun.request_reply_v3.UserFacingContext.send_after",
    "مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_سيند_يجريس": "statefun.request_reply_v3.UserFacingContext.send_egress",
    "مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_كانسيل_ديليد_ميساج": "statefun.request_reply_v3.UserFacingContext.cancel_delayed_message",
    "مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيون": "statefun.statefun_builder.StatefulFunction",
    "مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس": "statefun.statefun_builder.StatefulFunctions",
    "مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس_بيند": "statefun.statefun_builder.StatefulFunctions.bind",
    "مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس_ريجيستير": "statefun.statefun_builder.StatefulFunctions.register",
    "مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس_فور_تيبينام": "statefun.statefun_builder.StatefulFunctions.for_typename",
    "مكتبة_ستوراج_بروبيرتي_ناميد": "statefun.storage.property_named",
    "مكتبة_ستوراج_ريسولف": "statefun.storage.resolve",
    "مكتبة_ستوراج_ريسولوتيون": "statefun.storage.Resolution",
    "مكتبة_ستوراج_ستوراج_سبيك": "statefun.storage.StorageSpec",
    "مكتبة_ستوراج_ستوراج_كونستروكتور": "statefun.storage.storage_constructor",
    "مكتبة_ستوراج_ستوراج_ميسينج_اتريبوت": "statefun.storage.storage_missing_attribute",
    "مكتبة_ستوراج_سيل": "statefun.storage.Cell",
    "مكتبة_ستوراج_سيل_احذف": "statefun.storage.Cell.delete",
    "مكتبة_ستوراج_سيل_جلب": "statefun.storage.Cell.get",
    "مكتبة_ستوراج_سيل_ضبط": "statefun.storage.Cell.set",
    "مكتبة_ستوراج_ماك_ادريس_ستوراج_سبيك": "statefun.storage.make_address_storage_spec",
    "مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع": "statefun.wrapper_types.ProtobufWrappingType",
    "مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير": "statefun.wrapper_types.ProtobufWrappingType.serializer",
    "مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير_2": "statefun.wrapper_types.ProtobufWrappingTypeSerializer",
    "مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير_ديسيرياليز": "statefun.wrapper_types.ProtobufWrappingTypeSerializer.deserialize",
    "مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير_سيرياليز": "statefun.wrapper_types.ProtobufWrappingTypeSerializer.serialize",
    "مكتبة_كور_بارس_تيبينام": "statefun.core.parse_typename",
    "مكتبة_كور_سدك_ادريس": "statefun.core.SdkAddress",
    "مكتبة_كور_سيمبل_نوع": "statefun.core.SimpleType",
    "مكتبة_كور_سيمبل_نوع_2": "statefun.core.simple_type",
    "مكتبة_كور_سيمبل_نوع_سيرياليزير": "statefun.core.SimpleType.serializer",
    "مكتبة_كور_قيمة_سبيك": "statefun.core.ValueSpec",
    "مكتبة_كور_نوع": "statefun.core.Type",
    "مكتبة_كور_نوع_سيرياليزير": "statefun.core.Type.serializer",
    "مكتبة_كور_نوع_سيرياليزير_2": "statefun.core.TypeSerializer",
    "مكتبة_كور_نوع_سيرياليزير_ديسيرياليز": "statefun.core.TypeSerializer.deserialize",
    "مكتبة_كور_نوع_سيرياليزير_سيرياليز": "statefun.core.TypeSerializer.serialize",
    "مكتبة_كور_وسير_نوع_سيرياليزير": "statefun.core.UserTypeSerializer",
    "مكتبة_كور_وسير_نوع_سيرياليزير_ديسيرياليز": "statefun.core.UserTypeSerializer.deserialize",
    "مكتبة_كور_وسير_نوع_سيرياليزير_سيرياليز": "statefun.core.UserTypeSerializer.serialize",
    "مكتبة_كونتيكست_كونتيكست": "statefun.context.Context",
    "مكتبة_كونتيكست_كونتيكست_سيند": "statefun.context.Context.send",
    "مكتبة_كونتيكست_كونتيكست_سيند_بعد": "statefun.context.Context.send_after",
    "مكتبة_كونتيكست_كونتيكست_سيند_يجريس": "statefun.context.Context.send_egress",
    "مكتبة_كونتيكست_كونتيكست_كانسيل_ديليد_ميساج": "statefun.context.Context.cancel_delayed_message",
    "مكتبة_ميساجيس_ميساج": "statefun.messages.Message",
    "مكتبة_ميساجيس_ميساج_اس_داوبل": "statefun.messages.Message.as_double",
    "مكتبة_ميساجيس_ميساج_اس_صحيح": "statefun.messages.Message.as_int",
    "مكتبة_ميساجيس_ميساج_اس_عشري": "statefun.messages.Message.as_float",
    "مكتبة_ميساجيس_ميساج_اس_لونج": "statefun.messages.Message.as_long",
    "مكتبة_ميساجيس_ميساج_اس_منطقي": "statefun.messages.Message.as_bool",
    "مكتبة_ميساجيس_ميساج_اس_نص": "statefun.messages.Message.as_string",
    "مكتبة_ميساجيس_ميساج_اس_نوع": "statefun.messages.Message.as_type",
    "مكتبة_ميساجيس_ميساج_بويلدير": "statefun.messages.message_builder",
    "مكتبة_ميساجيس_ميساج_راو_قيمة": "statefun.messages.Message.raw_value",
    "مكتبة_ميساجيس_ميساج_قيمة_تيبينام": "statefun.messages.Message.value_typename",
    "مكتبة_ميساجيس_ميساج_هل_داوبل": "statefun.messages.Message.is_double",
    "مكتبة_ميساجيس_ميساج_هل_صحيح": "statefun.messages.Message.is_int",
    "مكتبة_ميساجيس_ميساج_هل_عشري": "statefun.messages.Message.is_float",
    "مكتبة_ميساجيس_ميساج_هل_لونج": "statefun.messages.Message.is_long",
    "مكتبة_ميساجيس_ميساج_هل_منطقي": "statefun.messages.Message.is_bool",
    "مكتبة_ميساجيس_ميساج_هل_نص": "statefun.messages.Message.is_string",
    "مكتبة_ميساجيس_ميساج_هل_نوع": "statefun.messages.Message.is_type",
    "مكتبة_ميساجيس_يجريس_ميساج": "statefun.messages.EgressMessage",
    "مكتبة_ميساجيس_يجريس_ميساج_بويلدير": "statefun.messages.egress_message_builder",
    "مكتبة_ميساجيس_يجريس_ميساج_راو_قيمة": "statefun.messages.EgressMessage.raw_value",
    "مكتبة_ميساجيس_يجريس_ميساج_قيمة_تيبينام": "statefun.messages.EgressMessage.value_typename",
    "مكتبة_وتيلس_إلى_تيبيد_قيمة": "statefun.utils.to_typed_value",
    "مكتبة_وتيلس_إلى_تيبيد_قيمة_ديدوك": "statefun.utils.to_typed_value_deduce",
    "مكتبة_وتيلس_فروم_تيبيد_قيمة": "statefun.utils.from_typed_value",
    "مكتبة_وتيلس_ماك_بروتوبوف_نوع": "statefun.utils.make_protobuf_type",
    "مكتبة_وتيلس_ماك_جسون_نوع": "statefun.utils.make_json_type",
    "مكتبة_يجريس_يو_كافكا_يجريس_ميساج": "statefun.egress_io.kafka_egress_message",
    "مكتبة_يجريس_يو_كينيسيس_يجريس_ميساج": "statefun.egress_io.kinesis_egress_message",
}

STATEFUN_CONSTS = {
}

IMPORT_MODULES = ['statefun', 'statefun.context', 'statefun.core', 'statefun.egress_io', 'statefun.messages', 'statefun.request_reply_v3', 'statefun.statefun_builder', 'statefun.storage', 'statefun.utils', 'statefun.wrapper_types']
IMPORT_CHECK = r"(?<![\w.])(?:statefun)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STATEFUN_HELP = [
    "# statefun - مكتبة statefun للغة APL",
]

_STATEFUN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _statefun_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STATEFUN_CONSTS:
        return STATEFUN_CONSTS[word]
    if word in STATEFUN_FUNCS:
        return STATEFUN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STATEFUN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STATEFUN_TOKEN.sub(_statefun_replace, text)
