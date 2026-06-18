import streamlit as st
import time
import random

st.set_page_config(page_title="RPG Incremental", layout="wide")

# ======================
# 저장 데이터
# ======================

if "gold" not in st.session_state:
    st.session_state.gold = 0
    st.session_state.level = 1
    st.session_state.exp = 0
    st.session_state.attack = 5
    st.session_state.auto_gold = 0
    st.session_state.prestige = 0
    st.session_state.souls = 0
    st.session_state.enemy_hp = 20
    st.session_state.enemy_max_hp = 20

# ======================
# 자동 생산
# ======================

now = time.time()

if "last_tick" not in st.session_state:
    st.session_state.last_tick = now

elapsed = now - st.session_state.last_tick

if elapsed >= 1:
    st.session_state.gold += int(
        st.session_state.auto_gold * elapsed
    )
    st.session_state.last_tick = now

# ======================
# 레벨업
# ======================

need_exp = st.session_state.level * 20

while st.session_state.exp >= need_exp:
    st.session_state.exp -= need_exp
    st.session_state.level += 1
    st.session_state.attack += 2
    need_exp = st.session_state.level * 20

# ======================
# 화면
# ======================

st.title("⚔️ RPG Incremental")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Gold", f"{st.session_state.gold:,}")

with col2:
    st.metric("⭐ Level", st.session_state.level)

with col3:
    st.metric("⚔️ Attack", st.session_state.attack)

st.progress(
    st.session_state.exp /
    (st.session_state.level * 20)
)

st.write(
    f"EXP : {st.session_state.exp}/{st.session_state.level*20}"
)

# ======================
# 몬스터
# ======================

st.subheader("👾 Monster")

hp_ratio = (
    st.session_state.enemy_hp /
    st.session_state.enemy_max_hp
)

st.progress(hp_ratio)

st.write(
    f"HP {st.session_state.enemy_hp}/{st.session_state.enemy_max_hp}"
)

if st.button("공격"):
    dmg = st.session_state.attack

    if random.random() < 0.1:
        dmg *= 2
        st.success("치명타!")

    st.session_state.enemy_hp -= dmg

    if st.session_state.enemy_hp <= 0:

        reward = random.randint(10, 20)

        st.session_state.gold += reward
        st.session_state.exp += 10

        st.success(
            f"몬스터 처치! +{reward} Gold"
        )

        hp = 20 + st.session_state.level * 5

        st.session_state.enemy_hp = hp
        st.session_state.enemy_max_hp = hp

        st.rerun()

# ======================
# 상점
# ======================

st.subheader("🏪 Shop")

if st.button("공격력 업그레이드 (50 Gold)"):

    if st.session_state.gold >= 50:
        st.session_state.gold -= 50
        st.session_state.attack += 5
        st.rerun()

if st.button("자동 골드 +1/s (100 Gold)"):

    if st.session_state.gold >= 100:
        st.session_state.gold -= 100
        st.session_state.auto_gold += 1
        st.rerun()

st.write(
    f"자동 골드 : {st.session_state.auto_gold}/초"
)

# ======================
# 환생
# ======================

st.subheader("✨ Prestige")

if st.session_state.gold >= 10000:

    gain = int(
        (st.session_state.gold / 10000) ** 0.5
    )

    st.write(
        f"획득 영혼 : {gain}"
    )

    if st.button("환생"):

        st.session_state.souls += gain

        st.session_state.gold = 0
        st.session_state.level = 1
        st.session_state.exp = 0
        st.session_state.attack = 5 + (
            st.session_state.souls * 2
        )

        st.session_state.auto_gold = 0

        st.rerun()

st.write(
    f"보유 영혼 : {st.session_state.souls}"
)

# ======================
# 영혼 강화
# ======================

st.subheader("💎 Soul Shop")

cost = 5

if st.button(
    f"영구 공격력 +10 ({cost} 영혼)"
):

    if st.session_state.souls >= cost:
        st.session_state.souls -= cost
        st.session_state.attack += 10
        st.rerun()

# ======================
# 업적
# ======================

st.subheader("🏆 Achievement")

if st.session_state.gold >= 100:
    st.success("첫 100 Gold 달성")

if st.session_state.level >= 10:
    st.success("레벨 10 달성")

if st.session_state.souls >= 10:
    st.success("영혼 수집가")
