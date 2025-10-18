
import os
import sys
import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent.resolve()
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analyzer import load_all_excels, analyze, DATA_DIR  # noqa: E402

st.set_page_config(page_title="Weekly Assessments Analyzer", layout="wide")
st.title("📊 Weekly Assessments Analyzer")
st.write("حلّل ملفات Excel من مجلد `data/` أو ارفعيها مباشرة من جهازك.")

with st.sidebar:
    st.header("⚙️ مصدر البيانات")
    mode = st.radio("الوضع:", ["مجلد data/ في المستودع", "رفع ملفات من جهازك"])
    data_dir = st.text_input("مسار البيانات (للوضع الأول)", value=DATA_DIR)

run = st.button("تشغيل التحليل الآن")

def analyze_and_show(raw_df: pd.DataFrame):
    st.success(f"تم تحميل {len(raw_df)} صف ✅")
    grp, overall = analyze(raw_df)
    st.subheader("ملخّص الطالب × المادة")
    st.dataframe(grp, use_container_width=True)
    st.subheader("الترتيب الإجمالي للطلاب")
    st.dataframe(overall, use_container_width=True)
    st.download_button("تنزيل ملخص الطالب × المادة (CSV)",
                       grp.to_csv(index=False).encode("utf-8"),
                       "student_subject_summary.csv", "text/csv")
    st.download_button("تنزيل الترتيب الإجمالي (CSV)",
                       overall.to_csv(index=False).encode("utf-8"),
                       "student_overall_ranking.csv", "text/csv")

uploaded = None
if mode == "رفع ملفات من جهازك":
    uploaded = st.file_uploader("ارفعي ملفات .xlsx (يمكن أكثر من ملف)",
                                type=["xlsx"], accept_multiple_files=True)

if run:
    try:
        if mode == "مجلد data/ في المستودع":
            raw = load_all_excels(data_dir)
            analyze_and_show(raw)
        else:
            if not uploaded:
                st.warning("ارفعي ملفًا واحدًا على الأقل.")
            else:
                tmp_dir = tempfile.mkdtemp(prefix="uploads_")
                for uf in uploaded:
                    with open(os.path.join(tmp_dir, uf.name), "wb") as out:
                        out.write(uf.getbuffer())
                raw = load_all_excels(tmp_dir)
                analyze_and_show(raw)
    except SystemExit as e:
        st.error(str(e))
    except Exception as ex:
        st.exception(ex)
else:
    st.info("اختاري المصدر ثم اضغطي **تشغيل التحليل الآن**.")
