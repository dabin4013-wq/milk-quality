import streamlit as st
import joblib
import numpy as np

# 1. 저장된 모델 불러오기
try:
    model = joblib.load('milk_model.pkl')
except:
    st.error("모델 파일('milk_model.pkl')을 찾을 수 없습니다.")

# 2. 웹 페이지 설정
st.set_page_config(page_title="유제품 품질 판정 시스템", page_icon="🥛")

st.title("🥛 우유 품질 판정 대시보드")
st.markdown("성분 데이터를 입력하여 우유의 품질 등급을 확인하세요.")

# 3. 사용자 입력창 (사이드바)
st.sidebar.header("📊 성분 입력")


def user_input_features():
    # 수치형 데이터 (슬라이더)
    ph = st.sidebar.slider('pH (수소이온농도)', 3.0, 9.5, 6.6, step=0.1)
    temp = st.sidebar.slider('Temperature (온도)', 34, 90, 37)

    # [수정] 범주형 데이터 (글자로 선택하고 숫자로 변환)
    odor_label = st.sidebar.selectbox('Odor (냄새)', ['안좋음', '좋음'])
    odor = 1 if odor_label == '좋음' else 0

    fat_label = st.sidebar.selectbox('Fat (지방 함량)', ['낮음', '높음'])
    fat = 1 if fat_label == '높음' else 0

    turbidity_label = st.sidebar.selectbox('Turbidity (탁도)', ['낮음', '높음'])
    turbidity = 1 if turbidity_label == '높음' else 0

    color = st.sidebar.slider('Colour (색상 수치)', 240, 255, 254)

    data = {
        'pH': ph,
        'Temprature': temp,
        'Odor': odor,
        'Fat': fat,
        'Turbidity': turbidity,
        'Colour': color
    }
    return np.array([list(data.values())])


input_data = user_input_features()

# 4. 판정 결과 출력
st.subheader("🔍 판정 결과")

if st.button("품질 분석 시작"):
    prediction = model.predict(input_data)[0]

    results = {
        0: {"label": "상급 (High)", "color": "green", "icon": "✨", "desc": "매우 신선하고 품질이 우수합니다."},
        1: {"label": "중급 (Medium)", "color": "blue", "icon": "✅", "desc": "정상적인 품질이나 보관에 유의하세요."},
        2: {"label": "하급 (Low)", "color": "red", "icon": "⚠️", "desc": "품질이 저하되었습니다. 사용에 주의가 필요합니다."}
    }

    res = results[prediction]

    # 결과 디자인 개선
    st.success(f"### 결과: {res['icon']} {res['label']}")
    st.write(f"**상세 설명:** {res['desc']}")

    # 분석 리포트
    st.divider()
    col1, col2, col3 = st.columns(3)
    col1.metric("입력 pH", f"{input_data[0][0]}")
    col2.metric("입력 온도", f"{input_data[0][1]}°C")
    col3.metric("색상 수치", f"{input_data[0][5]}")