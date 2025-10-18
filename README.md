
# Weekly Assessments Analyzer (Streamlit Cloud Ready)

- يدمج ويحلّل شيتات تقييمات أسبوعية من عدة ملفات Excel.
- يعمل محليًا أو على **Streamlit Cloud**.
- يدعم **رفع الملفات من المتصفح** مباشرة.

## التشغيل على Streamlit Cloud
1) اربطي المستودع `main` بملف تشغيل `app.py`.
2) لا يوجد مجلد tests.
3) كل شيء منصّب عبر `requirements.txt`.

## التشغيل محليًا (اختياري)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
python -m pip install -U pip
pip install -r requirements.txt
streamlit run app.py
```

## الأعمدة المتوقعة
`student_name, subject, assessment_id, is_solved` (١ = حل، ٠ = لم يُحل)

## المخرجات
- ملخص لكل طالب × مادة
- الترتيب الإجمالي وتصنيف: Platinum / Gold / Silver / Bronze / Needs Improvement
