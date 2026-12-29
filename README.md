<div dir="rtl">

# Portal 2 — تعريب كامل + لعب لاعبين على جهاز واحد

مودان لنسخة **Portal 2** على الكمبيوتر (Steam):

1. **SplitScreen** — اللعب التعاوني لشخصين على نفس الجهاز بدون إنترنت (شاشة مقسومة، بيدَي تحكم).
2. **Arabic** — تعريب كامل: ترجمة الحوار (3,037 سطرًا)، ووصف المؤثرات الصوتية، وتعليقات المطورين، والقوائم والإنجازات وأسماء المراحل.

> لا يحتوي هذا المستودع على أي ملفات من اللعبة. أداة البناء تقرأ ملفات اللعبة من نسختك أنت وتُنتج ملفات الترجمة.
> مشروع من المعجبين وغير تابع لشركة Valve.

## 1) مود اللاعبين (شاشة مقسومة)

**المتطلبات:** يدا تحكم (Xbox أو متوافقة) موصولتان قبل تشغيل اللعبة.

1. شغّل `SplitScreen\install.bat`
   (إذا كانت اللعبة في مسار مختلف: `install.bat "C:\مسار\Portal 2"`).
2. من مجلد اللعبة شغّل `Portal2_SplitScreen.bat` واختر:
   - `1` المحور التعاوني، الشاشة جنبًا إلى جنب (موصى به)
   - `2` المحور التعاوني، أعلى/أسفل
   - `3` البدء من مسار المعايرة

## 2) مود التعريب

**المتطلبات:** Python 3.10+، ثم:

```
pip install arabic-reshaper python-bidi
```

1. شغّل `Arabic\install.bat` (أو `install.bat "C:\مسار\Portal 2"`).
   - يُنشئ المجلد `portal2_dlc3` داخل مجلد اللعبة، ويستبدل `update\resource\basemodui_tu_english.txt` مع حفظ نسخة احتياطية.
2. في اللعبة: **الخيارات ← الصوت/الفيديو** ← فعّل الترجمة («ترجمة كاملة» أو «الحوار فقط»).
3. أول تشغيل قد يتأخر دقيقة أو دقيقتين (بناء ذاكرة الصوت) — هذا طبيعي.

**الإزالة:** `Arabic\uninstall.bat`

**ملاحظة:** «التحقق من ملفات اللعبة» في Steam يعيد ملف `update` إلى الإنجليزية؛ أعد تشغيل `install.bat` بعدها.

لم تُترجم كلمات أغنية النهاية (محمية بحقوق النشر)، ولا النصوص المتبقية من Left 4 Dead التي لا تظهر في اللعبة.

</div>

---

## English

Two mods for **Portal 2** (PC/Steam):

- **SplitScreen** — offline two-player co-op on one PC (two controllers). Run `SplitScreen\install.bat`, then `Portal2_SplitScreen.bat` from the game folder.
- **Arabic** — full Arabic translation (subtitles, sound-effect captions, developer commentary, menus, achievements). Requires Python 3 with `arabic-reshaper` and `python-bidi`; run `Arabic\install.bat ["path to Portal 2"]`.

How it works: `Arabic/translations/*.json` hold the Arabic text. `Arabic/tools/build.py` reads the English caption/UI files from your own install, swaps in the translations (pre-shaped with arabic-reshaper + python-bidi, since Source renders left-to-right), compiles VCCD `.dat` caption files, switches fonts to Tahoma, and writes everything to an auto-mounted `portal2_dlc3` folder. No game files are included in this repository.

Not affiliated with or endorsed by Valve.
