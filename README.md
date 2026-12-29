Last updated: 2026-12-23

# مكتبة statefun للغة APL

مكتبة statefun للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `statefun`.

## التثبيت

```
عمار مكتبة تحميل statefun
```

أو من داخل مشروعك:

```apl
استورد statefun
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `statefun`، فلازم تكون متسطبة:

```
pip install apache-flink-statefun
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 86، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_ريكويست_ريبلي_ف_3_ديليد_ميساج` | `statefun.request_reply_v3.DelayedMessage` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_ريكويست_ريبلي_هاندلير` | `statefun.request_reply_v3.RequestReplyHandler` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_ريكويست_ريبلي_هاندلير_هاندل_اسينك` | `statefun.request_reply_v3.RequestReplyHandler.handle_async` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_ريكويست_ريبلي_هاندلير_هاندل_تزامن` | `statefun.request_reply_v3.RequestReplyHandler.handle_sync` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_سدك_ادريس_فروم_ب` | `statefun.request_reply_v3.sdk_address_from_pb` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_كوليكت_ديليد` | `statefun.request_reply_v3.collect_delayed` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_كوليكت_سوكسيس` | `statefun.request_reply_v3.collect_success` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_كوليكت_فيلور` | `statefun.request_reply_v3.collect_failure` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_كوليكت_كانسيلاتيونس` | `statefun.request_reply_v3.collect_cancellations` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_كوليكت_موتاتيونس` | `statefun.request_reply_v3.collect_mutations` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_كوليكت_ميساجيس` | `statefun.request_reply_v3.collect_messages` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_كوليكت_يجريس` | `statefun.request_reply_v3.collect_egress` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست` | `statefun.request_reply_v3.UserFacingContext` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_سيند` | `statefun.request_reply_v3.UserFacingContext.send` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_سيند_بعد` | `statefun.request_reply_v3.UserFacingContext.send_after` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_سيند_يجريس` | `statefun.request_reply_v3.UserFacingContext.send_egress` | دالة |
| `مكتبة_ريكويست_ريبلي_ف_3_وسير_فاسينج_كونتيكست_كانسيل_ديليد_ميساج` | `statefun.request_reply_v3.UserFacingContext.cancel_delayed_message` | دالة |
| `مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيون` | `statefun.statefun_builder.StatefulFunction` | دالة |
| `مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس` | `statefun.statefun_builder.StatefulFunctions` | دالة |
| `مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس_بيند` | `statefun.statefun_builder.StatefulFunctions.bind` | دالة |
| `مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس_ريجيستير` | `statefun.statefun_builder.StatefulFunctions.register` | دالة |
| `مكتبة_ستاتيفون_بويلدير_ستاتيفول_فونكتيونس_فور_تيبينام` | `statefun.statefun_builder.StatefulFunctions.for_typename` | دالة |
| `مكتبة_ستوراج_بروبيرتي_ناميد` | `statefun.storage.property_named` | دالة |
| `مكتبة_ستوراج_ريسولف` | `statefun.storage.resolve` | دالة |
| `مكتبة_ستوراج_ريسولوتيون` | `statefun.storage.Resolution` | دالة |
| `مكتبة_ستوراج_ستوراج_سبيك` | `statefun.storage.StorageSpec` | دالة |
| `مكتبة_ستوراج_ستوراج_كونستروكتور` | `statefun.storage.storage_constructor` | دالة |
| `مكتبة_ستوراج_ستوراج_ميسينج_اتريبوت` | `statefun.storage.storage_missing_attribute` | دالة |
| `مكتبة_ستوراج_سيل` | `statefun.storage.Cell` | دالة |
| `مكتبة_ستوراج_سيل_احذف` | `statefun.storage.Cell.delete` | دالة |
| `مكتبة_ستوراج_سيل_جلب` | `statefun.storage.Cell.get` | دالة |
| `مكتبة_ستوراج_سيل_ضبط` | `statefun.storage.Cell.set` | دالة |
| `مكتبة_ستوراج_ماك_ادريس_ستوراج_سبيك` | `statefun.storage.make_address_storage_spec` | دالة |
| `مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع` | `statefun.wrapper_types.ProtobufWrappingType` | دالة |
| `مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير` | `statefun.wrapper_types.ProtobufWrappingType.serializer` | دالة |
| `مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير_2` | `statefun.wrapper_types.ProtobufWrappingTypeSerializer` | دالة |
| `مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير_ديسيرياليز` | `statefun.wrapper_types.ProtobufWrappingTypeSerializer.deserialize` | دالة |
| `مكتبة_غلاف_أنواع_بروتوبوف_ورابينج_نوع_سيرياليزير_سيرياليز` | `statefun.wrapper_types.ProtobufWrappingTypeSerializer.serialize` | دالة |
| `مكتبة_كور_بارس_تيبينام` | `statefun.core.parse_typename` | دالة |
| `مكتبة_كور_سدك_ادريس` | `statefun.core.SdkAddress` | دالة |
| `مكتبة_كور_سيمبل_نوع` | `statefun.core.SimpleType` | دالة |
| `مكتبة_كور_سيمبل_نوع_2` | `statefun.core.simple_type` | دالة |
| `مكتبة_كور_سيمبل_نوع_سيرياليزير` | `statefun.core.SimpleType.serializer` | دالة |
| `مكتبة_كور_قيمة_سبيك` | `statefun.core.ValueSpec` | دالة |
| `مكتبة_كور_نوع` | `statefun.core.Type` | دالة |
| `مكتبة_كور_نوع_سيرياليزير` | `statefun.core.Type.serializer` | دالة |
| `مكتبة_كور_نوع_سيرياليزير_2` | `statefun.core.TypeSerializer` | دالة |
| `مكتبة_كور_نوع_سيرياليزير_ديسيرياليز` | `statefun.core.TypeSerializer.deserialize` | دالة |
| `مكتبة_كور_نوع_سيرياليزير_سيرياليز` | `statefun.core.TypeSerializer.serialize` | دالة |
| `مكتبة_كور_وسير_نوع_سيرياليزير` | `statefun.core.UserTypeSerializer` | دالة |
| `مكتبة_كور_وسير_نوع_سيرياليزير_ديسيرياليز` | `statefun.core.UserTypeSerializer.deserialize` | دالة |
| `مكتبة_كور_وسير_نوع_سيرياليزير_سيرياليز` | `statefun.core.UserTypeSerializer.serialize` | دالة |
| `مكتبة_كونتيكست_كونتيكست` | `statefun.context.Context` | دالة |
| `مكتبة_كونتيكست_كونتيكست_سيند` | `statefun.context.Context.send` | دالة |
| `مكتبة_كونتيكست_كونتيكست_سيند_بعد` | `statefun.context.Context.send_after` | دالة |
| `مكتبة_كونتيكست_كونتيكست_سيند_يجريس` | `statefun.context.Context.send_egress` | دالة |
| `مكتبة_كونتيكست_كونتيكست_كانسيل_ديليد_ميساج` | `statefun.context.Context.cancel_delayed_message` | دالة |
| `مكتبة_ميساجيس_ميساج` | `statefun.messages.Message` | دالة |
| `مكتبة_ميساجيس_ميساج_اس_داوبل` | `statefun.messages.Message.as_double` | دالة |
| `مكتبة_ميساجيس_ميساج_اس_صحيح` | `statefun.messages.Message.as_int` | دالة |
| `مكتبة_ميساجيس_ميساج_اس_عشري` | `statefun.messages.Message.as_float` | دالة |
| `مكتبة_ميساجيس_ميساج_اس_لونج` | `statefun.messages.Message.as_long` | دالة |
| `مكتبة_ميساجيس_ميساج_اس_منطقي` | `statefun.messages.Message.as_bool` | دالة |
| `مكتبة_ميساجيس_ميساج_اس_نص` | `statefun.messages.Message.as_string` | دالة |
| `مكتبة_ميساجيس_ميساج_اس_نوع` | `statefun.messages.Message.as_type` | دالة |
| `مكتبة_ميساجيس_ميساج_بويلدير` | `statefun.messages.message_builder` | دالة |
| `مكتبة_ميساجيس_ميساج_راو_قيمة` | `statefun.messages.Message.raw_value` | دالة |
| `مكتبة_ميساجيس_ميساج_قيمة_تيبينام` | `statefun.messages.Message.value_typename` | دالة |
| `مكتبة_ميساجيس_ميساج_هل_داوبل` | `statefun.messages.Message.is_double` | دالة |
| `مكتبة_ميساجيس_ميساج_هل_صحيح` | `statefun.messages.Message.is_int` | دالة |
| `مكتبة_ميساجيس_ميساج_هل_عشري` | `statefun.messages.Message.is_float` | دالة |
| `مكتبة_ميساجيس_ميساج_هل_لونج` | `statefun.messages.Message.is_long` | دالة |
| `مكتبة_ميساجيس_ميساج_هل_منطقي` | `statefun.messages.Message.is_bool` | دالة |
| `مكتبة_ميساجيس_ميساج_هل_نص` | `statefun.messages.Message.is_string` | دالة |
| `مكتبة_ميساجيس_ميساج_هل_نوع` | `statefun.messages.Message.is_type` | دالة |
| `مكتبة_ميساجيس_يجريس_ميساج` | `statefun.messages.EgressMessage` | دالة |
| `مكتبة_ميساجيس_يجريس_ميساج_بويلدير` | `statefun.messages.egress_message_builder` | دالة |
| `مكتبة_ميساجيس_يجريس_ميساج_راو_قيمة` | `statefun.messages.EgressMessage.raw_value` | دالة |
| `مكتبة_ميساجيس_يجريس_ميساج_قيمة_تيبينام` | `statefun.messages.EgressMessage.value_typename` | دالة |
| `مكتبة_وتيلس_إلى_تيبيد_قيمة` | `statefun.utils.to_typed_value` | دالة |
| `مكتبة_وتيلس_إلى_تيبيد_قيمة_ديدوك` | `statefun.utils.to_typed_value_deduce` | دالة |
| `مكتبة_وتيلس_فروم_تيبيد_قيمة` | `statefun.utils.from_typed_value` | دالة |
| `مكتبة_وتيلس_ماك_بروتوبوف_نوع` | `statefun.utils.make_protobuf_type` | دالة |
| `مكتبة_وتيلس_ماك_جسون_نوع` | `statefun.utils.make_json_type` | دالة |
| `مكتبة_يجريس_يو_كافكا_يجريس_ميساج` | `statefun.egress_io.kafka_egress_message` | دالة |
| `مكتبة_يجريس_يو_كينيسيس_يجريس_ميساج` | `statefun.egress_io.kinesis_egress_message` | دالة |
