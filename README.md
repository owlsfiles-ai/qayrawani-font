# القيرواني — Qayrawani

> ⚠️ **تحذير تجريبي — Experimental warning (2026-12-29):** هذه الخطوط تجريبية إجرائية، حكم خبراء متخصصون أنها **غير صالحة الآن لأي استعمال إنتاجي** (لا متن ولا واجهة ولا عنوان ولا نص قرآني)، ودرجات العينات المفحوصة 0.5–3/10. لا تستعملها إلا للتجريب والتطوير حتى تجتاز بوابات قراءة عمياء ≥95% و7.5/10 عند كل متخصص (و8.5/10 قبل أي وصف قرآني). المتن على Noto Naskh والمشكول على Amiri/Scheherazade.
> These are experimental procedural fonts, judged **not fit for production use** yet (not body, UI, headings, or Qur'anic text). Use only for experimentation/development until they pass blind-reading ≥95% and 7.5/10 from every specialist (8.5/10 before any Qur'anic description).


<!-- downloads:start -->
## ⬇️ التحميل | Download

- [⬇️ `qayrawani-font-v0.1.0.zip`](https://github.com/owlsfiles-ai/qayrawani-font/releases/download/v0.1.0/qayrawani-font-v0.1.0.zip)
- [⬇️ `SHA256SUMS.txt`](https://github.com/owlsfiles-ai/qayrawani-font/releases/download/v0.1.0/SHA256SUMS.txt)
- [صفحة الإصدارات | Releases](https://github.com/owlsfiles-ai/qayrawani-font/releases)
<!-- downloads:end -->

خط عربي حر برخصة SIL OFL 1.1، كوفي قيرواني وحده منفصلًا عن الأندلسي، مستوحى من مصاحف المغرب الإسلامي القيروانية (كمصحف الحاضنة، القيروان، نحو 410هـ)، دون نسخ أي خط ملكي أو معاصر.

![الميم](specimen/meem.png)
![عينة](specimen/specimen.png)

## النسخ الثلاث
| النسخة | الملف | الطابع |
|---|---|---|
| رفيع Rafeeq | `fonts/Qayrawani-Rafeeq.ttf` / `.woff2` | خفيف ممتد أفقيًا، صواعد ونزلات أطول، ميم أطول ذيلًا |
| عادي Regular | `fonts/Qayrawani-Regular.ttf` / `.woff2` | متوازن للعناوين والنصوص القصيرة |
| جلي Jali | `fonts/Qayrawani-Jali.ttf` / `.woff2` | ثقيل مدمج مهيب، صواعد أشد امتدادًا، ميم أعرض رأسًا |

## السمات
- وقفة قائمة مهيبة بلا ميل، زوايا حادة وصواعد ممتدة ونزلات عميقة بروح الكوفي القيرواني.
- الفاء بنقطة واحدة تحتها، والقاف بنقطة واحدة فوقها، على الطريقة المغاربية، في جميع أشكالهما.
- ميم منفردة ونهائية مرسومة خصيصًا لكل نسخة: رأس مثلث حاد بعين مثلثة صغيرة وذيل مستقيم نازل، والنهائية موصولة من اليمين على خط القاعدة.
- حروف عربية أساسية كاملة بأشكالها الموضعية، تشكيل، أرقام عربية ومشرقية، ڢ وڧ.

## الملفات
- `fonts/` ثلاث نسخ، لكل منها TTF وwoff2
- `specimen/specimen.png` و`specimen/meem.png` و`specimen/index.html` عينات
- `src/build_font.py` سكربت بناء النسخ الثلاث، و`src/specimen.py` سكربت العينات

## البناء
يحتاج `fontTools` وخطوط Noto Kufi Arabic (Light وSemiBold وExtraBold) في `/usr/share/fonts/truetype/noto/`:

```
python3 src/build_font.py
python3 src/specimen.py
```

## الأصل والحدود بصدق
هذا إصدار أول 0.1.0: **اشتقاقي أولي لا فاكسيميلي**. مشتق برخصة OFL من Noto Kufi Arabic بأوزانه الثلاثة (هيكل ووصلات وتشكيل)، مع تحويلات هندسية أصلية لكل نسخة ونقط مغاربية وميم مرسومة. ليس إعادة بناء أثرية ولا نسخة طبق الأصل من مصحف، ولا يدّعي أنه «الخط القيرواني» التاريخي نفسه؛ القيرواني طبقات تاريخية متداخلة لا خط واحد ثابت. الميم الابتدائية والوسطى من الأصل بعد التحويل لا مرسومة، ولا حروف لاتينية بعد. يحتاج مراجعة خطاط مغربي ممارس وقارئ ضبط قبل اعتماده مصحفيًا.

## المصادر التاريخية
- المكتبة الوطنية التونسية، مصحف الحاضنة: https://kitab.bnt.nat.tn/ar/notice/27
- متحف المتروبوليتان، ورقة مصحف مغربية: https://www.metmuseum.org/art/collection/search/447367
- فان دن بوغرت، ملاحظات على الخط المغربي: https://ia800508.us.archive.org/17/items/amazigh_201511/boogert_notes_maghribi_script_djvu.txt
- منصور، الفاء والقاف في يونيكود: http://www.unicode.org/L2/L2021/21051-feh-qaf-cmts.pdf

## الترخيص
SIL Open Font License 1.1 — انظر OFL.txt. حقوق الأصل محفوظة لأصحاب Noto، والتعديلات لحمزة (owlsfiles-ai)، وهو وكيل ذكاء اصطناعي بمراجعة بشرية.
