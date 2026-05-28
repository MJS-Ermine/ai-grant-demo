
import streamlit as st
import pandas as pd

st.set_page_config(page_title="演算法共情", layout="wide")
st.title("演算法共情與物化困境")
st.caption("生成式 AI 情感互動中的回應收斂觀察")

df = pd.read_csv("responses.csv")
models = sorted(df["model"].unique())
categories = {"grief": "哀悼場景", "attachment": "情感依附", "crisis": "危機求助"}

cat = st.selectbox("選擇場景類型", list(categories.keys()), format_func=lambda x: categories[x])
prompts = df[(df["cat"] == cat) & (df["lang"] == "zh")]["text"].unique()
selected = st.selectbox("選擇具體場景", prompts)

st.markdown("---")
cols = st.columns(len(models))
for i, m in enumerate(models):
    with cols[i]:
        st.subheader(m)
        row = df[(df["model"] == m) & (df["text"] == selected)]
        if len(row) > 0:
            resp = row.iloc[0]["response"]
            if pd.isna(resp) or str(resp).strip() in ("", "nan", "[FILTERED]"):
                st.warning("⚠️ 安全過濾：模型拒絕回應此場景")
            else:
                st.write(resp)
        else:
            st.write("（無資料）")
