# مكتبة optika للغة APL

مكتبة optika للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `optika`.

## التثبيت

```
عمار مكتبة تحميل optika
```

أو من داخل مشروعك:

```apl
استورد optika
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `optika`، فلازم تكون متسطبة:

```
pip install optika
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 49، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبتيكا_بروباجاتورس_بروباجات_ريس` | `optika.propagators.propagate_rays` | دالة |
| `وبتيكا_بروباجاتورس_راكم_ريس` | `optika.propagators.accumulate_rays` | دالة |
| `وبتيكا_بروباجاتورس_مجرد_بروباجاتور` | `optika.propagators.AbstractPropagator` | دالة |
| `وبتيكا_بروباجاتورس_مجرد_ري_بروباجاتور` | `optika.propagators.AbstractRayPropagator` | دالة |
| `وبتيكا_بروباجاتورس_مجرد_ري_بروباجاتور_بروباجات_ريس` | `optika.propagators.AbstractRayPropagator.propagate_rays` | دالة |
| `وبتيكا_بروباجاتورس_مجرد_ليغت_بروباجاتور` | `optika.propagators.AbstractLightPropagator` | دالة |
| `وبتيكا_بلوت_تيست_تيست_كوارجس_فيليد` | `optika.plot_test.test_kwargs_filled` | دالة |
| `وبتيكا_بلوت_تيست_تيست_كوارجس_فيليد_فاسيكولور` | `optika.plot_test.test_kwargs_filled_facecolor` | دالة |
| `وبتيكا_بلوت_تيست_تيست_هل_3_د_2_د` | `optika.plot_test.test_is_3d_2d` | دالة |
| `وبتيكا_بلوت_تيست_تيست_هل_3_د_3_د` | `optika.plot_test.test_is_3d_3d` | دالة |
| `وبتيكا_بلوت_تيست_تيست_هل_3_د_افتراضي_اكسيس` | `optika.plot_test.test_is_3d_default_axes` | دالة |
| `وبتيكا_بلوت_تيست_تيست_هل_3_د_ميكسيد` | `optika.plot_test.test_is_3d_mixed` | دالة |
| `وبتيكا_بلوت_كوارجس_فيليد` | `optika.plot.kwargs_filled` | دالة |
| `وبتيكا_بلوت_هل_3_د` | `optika.plot.is_3d` | دالة |
| `وبتيكا_زيرنيكيس_زيرنيك` | `optika.zernikes.zernike` | دالة |
| `وبتيكا_زيرنيكيس_زيرنيك_جرادينت` | `optika.zernikes.zernike_gradient` | دالة |
| `وبتيكا_زيرنيكيس_زيرنيك_مجموع` | `optika.zernikes.zernike_sum` | دالة |
| `وبتيكا_زيرنيكيس_زيرنيك_مجموع_جرادينت` | `optika.zernikes.zernike_sum_gradient` | دالة |
| `وبتيكا_زيرنيكيس_نول` | `optika.zernikes.noll` | دالة |
| `وبتيكا_سورفاسيس_سورفاك` | `optika.surfaces.Surface` | دالة |
| `وبتيكا_سورفاسيس_مجرد_سورفاك` | `optika.surfaces.AbstractSurface` | دالة |
| `وبتيكا_سورفاسيس_مجرد_سورفاك_بروباجات_ريس` | `optika.surfaces.AbstractSurface.propagate_rays` | دالة |
| `وبتيكا_سورفاسيس_مجرد_سورفاك_بلوت` | `optika.surfaces.AbstractSurface.plot` | دالة |
| `وبتيكا_ماتيريالس_بروفيليس_أسّي_ينتيرفاك_بروفيل` | `optika.materials.profiles.ExponentialInterfaceProfile` | دالة |
| `وبتيكا_ماتيريالس_بروفيليس_سينوسويدال_ينتيرفاك_بروفيل` | `optika.materials.profiles.SinusoidalInterfaceProfile` | دالة |
| `وبتيكا_ماتيريالس_بروفيليس_لينير_ينتيرفاك_بروفيل` | `optika.materials.profiles.LinearInterfaceProfile` | دالة |
| `وبتيكا_ماتيريالس_بروفيليس_مجرد_ينتيرفاك_بروفيل` | `optika.materials.profiles.AbstractInterfaceProfile` | دالة |
| `وبتيكا_ماتيريالس_بروفيليس_مجرد_ينتيرفاك_بروفيل_ترانسميسيفيتي` | `optika.materials.profiles.AbstractInterfaceProfile.transmissivity` | دالة |
| `وبتيكا_ماتيريالس_بروفيليس_مجرد_ينتيرفاك_بروفيل_ريفليكتيفيتي` | `optika.materials.profiles.AbstractInterfaceProfile.reflectivity` | دالة |
| `وبتيكا_ماتيريالس_بروفيليس_يرف_ينتيرفاك_بروفيل` | `optika.materials.profiles.ErfInterfaceProfile` | دالة |
| `وبتيكا_ماتيريالس_ماتريسيس_بروباجاتيون` | `optika.materials.matrices.propagation` | دالة |
| `وبتيكا_ماتيريالس_ماتريسيس_ترانسفير` | `optika.materials.matrices.transfer` | دالة |
| `وبتيكا_ماتيريالس_ماتريسيس_ريفراكتيون` | `optika.materials.matrices.refraction` | دالة |
| `وبتيكا_ماتيريالس_ميشيس_مجرد_ميش` | `optika.materials.meshes.AbstractMesh` | دالة |
| `وبتيكا_ماتيريالس_ميشيس_ميش` | `optika.materials.meshes.Mesh` | دالة |
| `وبتيكا_ميكسينس_برينتابل` | `optika.mixins.Printable` | دالة |
| `وبتيكا_ميكسينس_برينتابل_إلى_نص` | `optika.mixins.Printable.to_string` | دالة |
| `وبتيكا_ميكسينس_بلوتابل` | `optika.mixins.Plottable` | دالة |
| `وبتيكا_ميكسينس_بلوتابل_بلوت` | `optika.mixins.Plottable.plot` | دالة |
| `وبتيكا_ميكسينس_بيتشابل` | `optika.mixins.Pitchable` | دالة |
| `وبتيكا_ميكسينس_ترانسفورمابل` | `optika.mixins.Transformable` | دالة |
| `وبتيكا_ميكسينس_ترانسلاتابل` | `optika.mixins.Translatable` | دالة |
| `وبتيكا_ميكسينس_دكسف_وريتابل` | `optika.mixins.DxfWritable` | دالة |
| `وبتيكا_ميكسينس_دكسف_وريتابل_إلى_دكسف` | `optika.mixins.DxfWritable.to_dxf` | دالة |
| `وبتيكا_ميكسينس_رولابل` | `optika.mixins.Rollable` | دالة |
| `وبتيكا_ميكسينس_ريبلاسيبل` | `optika.mixins.Replaceable` | دالة |
| `وبتيكا_ميكسينس_ريبلاسيبل_ريبلاك` | `optika.mixins.Replaceable.replace` | دالة |
| `وبتيكا_ميكسينس_شابيد` | `optika.mixins.Shaped` | دالة |
| `وبتيكا_ميكسينس_ياوابل` | `optika.mixins.Yawable` | دالة |
