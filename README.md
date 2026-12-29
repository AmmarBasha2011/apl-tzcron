Last updated: 2026-12-06

# مكتبة tzcron للغة APL

مكتبة tzcron للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tzcron`.

## التثبيت

```
عمار مكتبة تحميل tzcron
```

أو من داخل مشروعك:

```apl
استورد tzcron
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tzcron`، فلازم تكون متسطبة:

```
pip install tzcron
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 12، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تزكرون_أسبوع_يوم_بارسير` | `tzcron.WeekDayParser` | دالة |
| `تزكرون_بارس_كرون` | `tzcron.parse_cron` | دالة |
| `تزكرون_بارسير` | `tzcron.Parser` | دالة |
| `تزكرون_بارسير_بارس` | `tzcron.Parser.parse` | دالة |
| `تزكرون_بروسيس` | `tzcron.process` | دالة |
| `تزكرون_جلب_سنة_صفّي` | `tzcron.get_year_filter` | دالة |
| `تزكرون_دقيقة_بارسير` | `tzcron.MinuteParser` | دالة |
| `تزكرون_ساعة_بارسير` | `tzcron.HourParser` | دالة |
| `تزكرون_ستشيدول` | `tzcron.Schedule` | دالة |
| `تزكرون_شهر_بارسير` | `tzcron.MonthParser` | دالة |
| `تزكرون_شهر_يوم_بارسير` | `tzcron.MonthDayParser` | دالة |
| `تزكرون_ينفاليد_يكسبريسيون` | `tzcron.InvalidExpression` | دالة |
| `تزكرون_أسبوع_يوم_بارسير_MAX_VALUE` | `tzcron.WeekDayParser.MAX_VALUE` | ثابت |
| `تزكرون_أسبوع_يوم_بارسير_MIN_VALUE` | `tzcron.WeekDayParser.MIN_VALUE` | ثابت |
| `تزكرون_دقيقة_بارسير_MAX_VALUE` | `tzcron.MinuteParser.MAX_VALUE` | ثابت |
| `تزكرون_دقيقة_بارسير_MIN_VALUE` | `tzcron.MinuteParser.MIN_VALUE` | ثابت |
| `تزكرون_ساعة_بارسير_MAX_VALUE` | `tzcron.HourParser.MAX_VALUE` | ثابت |
| `تزكرون_ساعة_بارسير_MIN_VALUE` | `tzcron.HourParser.MIN_VALUE` | ثابت |
| `تزكرون_شهر_بارسير_MAX_VALUE` | `tzcron.MonthParser.MAX_VALUE` | ثابت |
| `تزكرون_شهر_بارسير_MIN_VALUE` | `tzcron.MonthParser.MIN_VALUE` | ثابت |
| `تزكرون_شهر_يوم_بارسير_MAX_VALUE` | `tzcron.MonthDayParser.MAX_VALUE` | ثابت |
| `تزكرون_شهر_يوم_بارسير_MIN_VALUE` | `tzcron.MonthDayParser.MIN_VALUE` | ثابت |
