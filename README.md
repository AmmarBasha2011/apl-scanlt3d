# مكتبة scanlt3d للغة APL

مكتبة scanlt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scanlt`.

## التثبيت

```
عمار مكتبة تحميل scanlt3d
```

أو من داخل مشروعك:

```apl
استورد scanlt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scanlt`، فلازم تكون متسطبة:

```
pip install scanlt3d
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 20، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكانلت_ابي_ديبث_يستيماتور` | `scanlt.api.DepthEstimator` | دالة |
| `سكانلت_ابي_ديبث_يستيماتور_بريديكت` | `scanlt.api.DepthEstimator.predict` | دالة |
| `سكانلت_ابي_ديتيكتور` | `scanlt.api.Detector` | دالة |
| `سكانلت_ابي_ديتيكتور_بريديكت` | `scanlt.api.Detector.predict` | دالة |
| `سكانلت_ابي_ديتيكتيون` | `scanlt.api.Detection` | دالة |
| `سكانلت_ابي_ديمو_ويبكام` | `scanlt.api.demo_webcam` | دالة |
| `سكانلت_ابي_شغّل` | `scanlt.api.run` | دالة |
| `سكانلت_ابي_فرام_ساورك` | `scanlt.api.FrameSource` | دالة |
| `سكانلت_ابي_نتيجة` | `scanlt.api.Result` | دالة |
| `سكانلت_ابي_ويبكام_ساورك` | `scanlt.api.WebcamSource` | دالة |
| `سكانلت_باكيندس_باكيند_تشويك` | `scanlt.backends.BackendChoice` | دالة |
| `سكانلت_باكيندس_تشوس_باكيند` | `scanlt.backends.choose_backend` | دالة |
| `سكانلت_موديل_زو_جلب_افتراضي_يولو_سيج_سبيكس` | `scanlt.model_zoo.get_default_yolo_seg_specs` | دالة |
| `سكانلت_موديل_زو_موديل_سبيك` | `scanlt.model_zoo.ModelSpec` | دالة |
| `سكانلت_موديل_زو_ينسور_موديل` | `scanlt.model_zoo.ensure_model` | دالة |
| `سكانلت_هو_جلب_هاردوار_معلومات` | `scanlt.hw.get_hardware_info` | دالة |
| `سكانلت_هو_هاردوار_معلومات` | `scanlt.hw.HardwareInfo` | دالة |
| `سكانلت_ونكس_يولو_سيج_ونكس_يولو_سيج_ديتيكتور` | `scanlt.onnx_yolo_seg.OnnxYoloSegDetector` | دالة |
| `سكانلت_ونكس_يولو_سيج_ونكس_يولو_سيج_ديتيكتور_بريديكت` | `scanlt.onnx_yolo_seg.OnnxYoloSegDetector.predict` | دالة |
| `سكانلت_ونكس_يولو_سيج_يولو_سيج_إعداد` | `scanlt.onnx_yolo_seg.YoloSegConfig` | دالة |
| `سكانلت_RUST_افيلابل` | `scanlt.RUST_AVAILABLE` | ثابت |
