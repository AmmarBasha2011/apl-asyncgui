Last updated: 2026-12-06

# مكتبة asyncgui للغة APL

مكتبة asyncgui للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asyncgui`.

## التثبيت

```
عمار مكتبة تحميل asyncgui
```

أو من داخل مشروعك:

```apl
استورد asyncgui
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asyncgui`، فلازم تكون متسطبة:

```
pip install asyncgui
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 28، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسينكجوي_افتح_نورسيري` | `asyncgui.open_nursery` | دالة |
| `اسينكجوي_بدء` | `asyncgui.start` | دالة |
| `اسينكجوي_تاسك` | `asyncgui.Task` | دالة |
| `اسينكجوي_تاسك_أغلق` | `asyncgui.Task.close` | دالة |
| `اسينكجوي_تاسك_حالة` | `asyncgui.TaskState` | دالة |
| `اسينكجوي_تاسك_كانسيل` | `asyncgui.Task.cancel` | دالة |
| `اسينكجوي_ستاتيفول_يفينت` | `asyncgui.StatefulEvent` | دالة |
| `اسينكجوي_ستاتيفول_يفينت_امسح` | `asyncgui.StatefulEvent.clear` | دالة |
| `اسينكجوي_ستاتيفول_يفينت_انتظار` | `asyncgui.StatefulEvent.wait` | دالة |
| `اسينكجوي_ستاتيفول_يفينت_فير` | `asyncgui.StatefulEvent.fire` | دالة |
| `اسينكجوي_كاونتير` | `asyncgui.Counter` | دالة |
| `اسينكجوي_كاونتير_انتظار_فور_زيرو` | `asyncgui.Counter.wait_for_zero` | دالة |
| `اسينكجوي_كاونتير_ديكريس` | `asyncgui.Counter.decrease` | دالة |
| `اسينكجوي_كاونتير_ينكريس` | `asyncgui.Counter.increase` | دالة |
| `اسينكجوي_كورينت_تاسك` | `asyncgui.current_task` | دالة |
| `اسينكجوي_نورسيري` | `asyncgui.Nursery` | دالة |
| `اسينكجوي_نورسيري_أغلق` | `asyncgui.Nursery.close` | دالة |
| `اسينكجوي_نورسيري_بدء` | `asyncgui.Nursery.start` | دالة |
| `اسينكجوي_نوم_فوريفير` | `asyncgui.sleep_forever` | دالة |
| `اسينكجوي_يفينت` | `asyncgui.Event` | دالة |
| `اسينكجوي_يفينت_انتظار` | `asyncgui.Event.wait` | دالة |
| `اسينكجوي_يفينت_فير` | `asyncgui.Event.fire` | دالة |
| `اسينكجوي_يكسكلوسيف_يفينت` | `asyncgui.ExclusiveEvent` | دالة |
| `اسينكجوي_يكسكلوسيف_يفينت_انتظار` | `asyncgui.ExclusiveEvent.wait` | دالة |
| `اسينكجوي_يكسكلوسيف_يفينت_انتظار_ارجس` | `asyncgui.ExclusiveEvent.wait_args` | دالة |
| `اسينكجوي_يكسكلوسيف_يفينت_انتظار_ارجس_0` | `asyncgui.ExclusiveEvent.wait_args_0` | دالة |
| `اسينكجوي_يكسكلوسيف_يفينت_فير` | `asyncgui.ExclusiveEvent.fire` | دالة |
| `اسينكجوي_ينفاليد_حالة_خطأ` | `asyncgui.InvalidStateError` | دالة |
| `اسينكجوي_CORO_سوسبينديد` | `asyncgui.CORO_SUSPENDED` | ثابت |
| `اسينكجوي_CORO_كريتيد` | `asyncgui.CORO_CREATED` | ثابت |
