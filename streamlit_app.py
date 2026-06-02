import streamlit as st

popcorn_options = ('기본', '카라멜', '어니언')  # '가본'을 '기본'으로 수정했어요!
drink_options = ('생수', '탄산음료')

st.title("🍿 영화관 세트 메뉴 조합")

# 반복문을 돌며 화면에 그대로 출력
for popcorn in popcorn_options:
    for drink in drink_options:
        st.write(f"🎬 세트메뉴: {popcorn} 팝콘 + 음료: {drink}")