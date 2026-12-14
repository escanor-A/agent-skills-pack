# شرح بالعامية المصرية

## الأول: إيه هو الـ skill أصلاً؟

الـ skill هي فولدر فيه ملف اسمه `SKILL.md`. الملف ده بيبدأ بـ frontmatter فيه حاجتين: `name` (اسم الـ skill) و`description` (سطر بيقول هو بيعمل إيه وامتى يتفعّل). بعد كده بيجي نص عادي فيه التعليمات، وممكن يكون جانبه ملفات تانية: templates، scripts، references.

الـ agent بيقرا الـ `description` بس في الأول، ويقرر على أساسه: أستخدم الـ skill دي ولا لأ. لو الـ description مش واضح، الـ skill مش هتتفعّل في الوقت الصح، ومهما كانت تعليماتها حلوة مش هتفرق. ده سبب إن الفلتر عندنا بيرفض أي skill وصفها كلام عام.

## التاني: الفلتر بتاعنا — 6 شروط

1. **ملف `SKILL.md` حقيقي** فيه `name` و`description` بالشكل اللي الـ agents بتقراه.
2. **شغلانة واحدة واضحة**. الوصف لازم يقول بتعمل إيه وامتى تتفعّل. وصفه كلام تسويقي = رفض، مهما كان الـ repo مشهور.
3. **تشتغل لوحدها**. لو الـ skill بتشتغل جوه plugin معين أو محتاجة subagent مش موجود، نسخ الفولدر لوحده بيديك حاجة مكسورة.
4. **مش مكررة**. لو اتنين بيعملوا نفس الشغل، الأوضح هو اللي بيدخل، والتاني بيتكتب في `REJECTED.md` مع السبب.
5. **ترخيص تقدر تتحرك فيه**. Apache-2.0 أو MIT معناها إن السكربت يقدر ينسخ الـ skill ويحط ملف الترخيص جانبه. مفيش ترخيص = link-only، وبنقولها صريحة.
6. **لسه بتتحدّث**. آخر push خلال 90 يوم، والتاريخ اللي اتفحصت فيه مكتوب في `catalog.json`.

## التالت: كل skill وفقرة

### `xlsx`
بتشتغل على ملفات الـ Excel. المشكلة الحقيقية إن الملف اللي بيتولّد بالكود بيفتح عند المستخدم برسالة "الملف تالف" أو بيفقد الـ formulas والتنسيق. الـ skill دي فيها الفخاخ المعروفة في `openpyxl` و`pandas`، فبتطلّع ملف بيفتح عادي. مفيدة لأي شغل بيانات بينتهي بجدول.

### `docx`
بتبني ملف Word حقيقي: عناوين، table of contents، أرقام صفحات، جداول. الفرق بينها وبين إنك تلزق نص في مستند إنك مش بترجع تظبطه بإيدك بعدها.

### `pdf`
الشغل الممل اللي الناس محتاجاه فعلاً: تسحب نص من PDF، تدمج ملفين، تقسّم ملف، تملا form، أو تعمل OCR لسكان. كلها عمليات شائعة ومفيش داعي تعيد اختراعها كل مرة.

### `data-analyst`
بتنظّم الطريق من السؤال للـ query للجواب، وبتخلّيك تكتب تعريف الـ metric قبل ما تحسبه. ده اللي بيفرق بين رقم صح ورقم طالع بالصدفة.

### `doc-coauthoring`
بتقسّم كتابة أي مستند لثلاث مراحل: تجميع السياق، ترتيب الهيكل، وبعدين اختبار المسودة على قارئ. النتيجة مستند حد تاني يقدر يقراه، مش حاجة مفهومة لصاحبها بس. الـ skill دي link-only لأن فولدرها مش فيه ملف ترخيص.

### `brainstorming`
بتمنع الـ agent إنه يبني اللي هو افتكره، وبتخليه يسأل الأول: إنت عايز إيه بالظبط وليه. مفيدة قبل أي شغل جديد، سواء كود أو مقال أو خطة.

### `frontend-design`
بتدفع التصميم بعيد عن الشكل الـ template المتكرر: اختيار خطوط وألوان وتوزيع مقصود، ومناسب للموضوع نفسه. الفايدة إن الواجهة تبان معمولة لصاحبها مش منسوخة.

### `anti-ui-slop`
قائمة حالات لازم تتغطى قبل التسليم: loading، فاضي، خطأ، نص طويل. الـ agents عادةً بتصمم الحالة الحلوة بس، والـ skill دي بتقفل الباب ده.

### `writing-plans`
بتكتب خطة لشخص مش شايف الكود: أنهي ملفات، أنهي أسماء ودوال، وأنهي test يثبت كل خطوة. أهم فايدة عملية: بتكتشف إن الشغلانة أكبر من اللي كنت فاكره قبل ما تبدأ.

### `test-driven-development`
اكتب الـ test الأول، شوفه بيفشل، بعد كده اكتب الكود. خطوة "شوفه بيفشل" هي اللي بتضمن إن الـ test بيختبر حاجة فعلاً، مش بيعدّي من الأول.

### `systematic-debugging`
بتوقفك قبل ما تصلّح: هات السبب الحقيقي الأول، وبعدين صلّح. التصليح من غير سبب = نفس البجعة هترجع بشكل تاني.

### `verification-before-completion`
قبل ما تقول "خلصت"، شغّل الأمر واقرا الناتج. الدليل قبل الكلام. دي عادة مش أداة، وهي أول حاجة بتفرق في مقابلة شغل.

### `requesting-code-review`
بتجهّز للمراجع سياق صغير وكامل لوحده، بدل ما ترمي له تاريخ المحادثة كله. المراجعة بتبقى عن التغيير نفسه.

### `skill-creator`
بتعلّمك تكتب skill بنفسك: إزاي توصفها علشان تتفعّل في الوقت الصح، وإزاي تقيس إنها ساعدت فعلاً. دي الخطوة اللي بعد ما تستخدم skills حد تاني.

### `mcp-builder`
بتبني MCP server، يعني بتخلّي الـ agent يوصل لخدمة خارجية بأدوات حقيقية بدل ما تلزق نص. ده الطريق الصح لأي تكامل جدي.

### `security-audit`
مراجعة أمنية في مرة واحدة: OWASP Top 10، المصادقة، الأسرار اللي اتسربت في الكود، والمكتبات القديمة. بتتنفّذ قبل ما الحاجة تبقى public مش بعدها.

## الرابع: `install.py` سطر بسطر

### الاستيراد والمسارات

```python
import argparse, io, json, shutil, sys, tarfile, urllib.request
from pathlib import Path

CATALOG = Path(__file__).with_name("catalog.json")
DEFAULT_DEST = Path.home() / ".claude" / "skills"
```

- `argparse` بتقرا الـ command line arguments وتعمل `--help` لوحدها.
- `io` و`tarfile` بيفتحوا ملف الـ tar.gz اللي بننزّله من غير ما نكتبه على الديسك.
- `urllib.request` هي الـ HTTP client بتاعة الـ standard library، يعني مفيش `requests` ولا `pip install`.
- `CATALOG` مسار `catalog.json` جانب السكربت نفسه، علشان يشتغل من أي فولدر.
- `DEFAULT_DEST` الوجهة الافتراضية: فولدر الـ skills بتاع Claude Code في البيت.

### قراءة الكتالوج

```python
def load_catalog(path=CATALOG):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def find_entry(catalog, name):
    for entry in catalog["skills"]:
        if entry["name"] == name:
            return entry
    return None
```

- `json.load` بتحوّل الملف لـ dict فيه مفتاح `skills` وهو list.
- `find_entry` بحث خطي بسيط: بترجع الـ dict أو `None`. الـ `None` هي اللي بتخلي الـ CLI يقول "unknown skill" بدل ما يقع.

### التنزيل من الـ commit المثبّت

```python
def download_repo(entry, timeout=60):
    url = "https://codeload.github.com/{}/tar.gz/{}".format(entry["repo"], entry["ref"])
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return response.read()
```

- `codeload.github.com` هو نفس الرابط اللي GitHub بيستخدمه في زر "Download ZIP"، وبيرجّع `tar.gz` للـ repo كله عند commit معيّن.
- `entry["ref"]` هو الـ commit hash الكامل (40 حرف). ده اللي بيمنع إن حد يعدّل الـ repo فوق ويغيّر اللي إحنا بنثبته.
- `timeout` علشان السكربت ما يعلّقش للأبد لو الشبكة واقعة.

### تحديد الفولدر جوه الـ archive

```python
def archive_prefix(entry):
    repo_name = entry["repo"].split("/")[1]
    return "{}-{}/".format(repo_name, entry["ref"])
```

- الـ tarball بتاع GitHub بيحط كل حاجة جوه فولدر واحد اسمه `<repo>-<commit>/`. الدالة دي بتبني نفس الاسم علشان نعرف نفصل ملفات الـ skill عن باقي الـ repo.

### الاستخراج الآمن

```python
def extract_skill(data, entry, dest):
    prefix = archive_prefix(entry) + entry["path"].strip("/") + "/"
    dest = dest.resolve()
    written = []
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.name.startswith(prefix) or not member.isfile():
                continue
            relative = member.name[len(prefix):]
            target = (dest / relative).resolve()
            if dest != target and dest not in target.parents:
                raise ValueError("unsafe path in archive: {}".format(member.name))
            target.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(member) as source:
                target.write_bytes(source.read())
            written.append(relative)
    return written
```

- `io.BytesIO(data)` بيخلّي الـ bytes تتحسب كأنها ملف، فبنفتحها من الذاكرة من غير ملف مؤقت.
- الشرط الأول بيرمي أي حاجة بره فولدر الـ skill، والشرط التاني بيرمي الفولدرات نفسها وياخد الملفات بس.
- `relative` هو المسار جوه الـ skill (مثلاً `scripts/foo.py`)، وبنعيد بناءه تحت `dest`.
- سطر الأمان المهم: `if dest != target and dest not in target.parents: raise ValueError`. الـ archives ممكن يكون فيها مسار زي `../../etc/passwd`، والفحص ده بيمنع أي ملف يطلع بره الفولدر اللي إحنا اخترناه. دي الحاجة اللي بتفرّق بين سكربت شغال وسكربت خطر.
- `mkdir(parents=True, exist_ok=True)` بيعمل الفولدرات الناقصة، و`write_bytes` بيكتب الملف.

### الترخيص

```python
def fetch_licence(entry):
    if entry["licence_source"] != "repo" or not entry["licence_path"]:
        return None
    url = "https://raw.githubusercontent.com/{}/{}/{}".format(entry["repo"], entry["ref"], entry["licence_path"])
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()
```

- بعض الـ repos بتحط الترخيص جوه فولدر الـ skill نفسه (زي anthropics)، وساعتها الملف بييجي مع الاستخراج خلاص.
- الباقي بيحط الترخيص في جذر الـ repo، فبنجيبه من `raw.githubusercontent.com` ونكتبه جانب الـ skill. الـ MIT بيطلب إن إشعار حقوق النشر يفضل موجود، وده اللي بيحصل هنا.

### التركيب والأوامر

```python
def install(entry, dest_root, force=False):
    if entry["install"] == "link-only":
        print("{} is link-only, so nothing is copied.".format(entry["name"]))
        return None
    dest = Path(dest_root).expanduser() / entry["name"]
    if dest.exists() and not force:
        sys.exit("{} already exists. Use --force to replace it.".format(dest))
```

- لو الـ skill link-only، بنطبع الرابط وبنشرح السبب، ومش بننسخ حاجة. ده احترام الترخيص مش عيب في الأداة.
- `sys.exit` برسالة معناها خروج بـ exit code مش صفر، وده اللي بيخلي السكربتات التانية تعرف إن فيه مشكلة.

## الخامس: `check.py` في سطور

`check.py` بيسأل GitHub عن كل repo في الكتالوج: هل اتعمل له archive؟ آخر push كان امتى؟ والترخيص لسه زي ما كتبناه؟ لو أي حاجة اتغيرت بيطبع `CHECK` وسبب التغيير. الفكرة إن الكتالوج بيهرم، والأداة دي بتقولك امتى.

## السادس: الفقرة اللي تقولها بصوت عالي

> الناس بقت بتجمع الـ agent skills من كذا repo، وفي الفضا ده أكتر من ستة آلاف skill، ومحدش بيقولك أنهي واحدة تستاهل وقتك ولا أنهي واحدة مسموح لك تنسخها. أنا عملت كتالوج صغير: ستاشر skill، كل واحدة فيها سبب مكتوب لدخولها، وترخيصها، والـ commit اللي اتفحصت عنده. اللي اترفض مكتوب في ملف لوحده مع السبب، مش مخفي. والتركيب أمر واحد: السكربت بينزّل الـ repo عند نفس الـ commit وياخد فولدر الـ skill بس، ومعه ملف الترخيص بتاعه، فمفيش نسخ لأي حاجة مش مسموح بها. وفيه ملف شرح بالعامية لكل skill، علشان أي حد يبدأ من الصفر يعرف يستخدمها إمتى.
