import streamlit as st

st.title("AICE 학습 도구 접속")
st.write("테스트 계정으로 로그인해 주세요. (ID: admin / PW: admin)")

# 1. 아이디와 비밀번호 입력창 만들기
user_id = st.text_input("아이디")
# 비밀번호는 화면에 보이지 않도록 type="password" 속성 추가
user_pw = st.text_input("비밀번호", type="password") 

# 2. 로그인 버튼 생성 및 클릭 시 동작(로직) 설정
if st.button("로그인"):
    # 입력한 아이디와 비밀번호가 둘 다 'admin'인지 확인
    if user_id == "admin" and user_pw == "admin":
        st.success("접속되었습니다.")
    else:
        st.error("아이디/비밀번호가 틀렸습니다.")
