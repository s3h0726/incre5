import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="RPG Incremental", layout="wide")

st.markdown("""
<style>
.stApp {background: #0b1220;}
.card {
    background:#172033;
    padding:15px;
    border-radius:15px;
    border:1px solid #334155;
    color:white;
}
.legendary {color:orange;font-weight:bold;}
.epic {color:violet;font-weight:bold;}
.rare {color:dodgerblue;font-weight:bold;}
.uncommon {color:limegreen;font-weight:bold;}
.common {color:silver;font-weight:bold;}
</style>
""", unsafe_allow_html=True)

if "gold" not in st.session_state:
    st.session_state.gold = 1000
    st.session_state.gems = 25
    st.session_state.level = 5

st.title("⚔️ RPG Incremental")

c1,c2,c3 = st.columns(3)
c1.metric("💰 Gold", f"{st.session_state.gold:,}")
c2.metric("💎 Gems", st.session_state.gems)
c3.metric("⭐ Level", st.session_state.level)

left, mid, right = st.columns([2,2,2])

with left:
    st.subheader("👾 몬스터")
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/3/30/Blue_slime.svg/512px-Blue_slime.svg.png", width=200)
    st.progress(70)
    st.button("공격")

with mid:
    st.subheader("🎒 인벤토리")
    items = [
        ("전설 검","+12","legendary"),
        ("영웅 갑옷","+8","epic"),
        ("희귀 반지","+5","rare"),
        ("고급 장화","+3","uncommon"),
    ]
    for n,s,r in items:
        st.markdown(f"<div class='{r}'>{n} {s}</div>", unsafe_allow_html=True)

with right:
    st.subheader("📈 성장 그래프")
    df = pd.DataFrame({
        "Gold":[100,120,180,260,400,700,1200,2000]
    })
    st.line_chart(df)

st.success("디자인 예제 파일입니다.")
