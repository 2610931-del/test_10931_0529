import streamlit as st

# 1. 웹페이지 기본 설정
st.set_page_config(page_title="디지털 자판기", page_icon="🥤", layout="centered")

# 2. 자판기 상품 데이터 초기화 (세션 상태 활용)
if "products" not in st.session_state:
    st.session_state.products = {
        "🥤 콜라": {"price": 1500, "stock": 5},
        "🧃 사이다": {"price": 1200, "stock": 3},
        "☕ 커피": {"price": 1000, "stock": 8},
        "💧 생수": {"price": 800, "stock": 10},
    }

if "inserted_money" not in st.session_state:
    st.session_state.inserted_money = 0

# 3. UI 타이틀 및 설명
st.title("🥤 스마트 디지털 자판기")
st.write("원하는 음료를 선택하고 돈을 넣어주세요!")
st.markdown("---")

# 4. 상품 현황판 (화면 표시)
st.subheader("🛒 판매 상품 목록")
cols = st.columns(len(st.session_state.products))

for i, (name, info) in enumerate(st.session_state.products.items()):
    with cols[i]:
        st.metric(label=name, value=f"{info['price']}원")
        if info['stock'] > 0:
            st.caption(f"재고: {info['stock']}개")
        else:
            st.caption("🔴 품절")

st.markdown("---")

# 5. 금액 투입 섹션
st.subheader("💰 금액 투입")
money_col1, money_col2, money_col3 = st.columns(3)

with money_col1:
    if st.button("➕ 500원 넣기"):
        st.session_state.inserted_money += 500
with money_col2:
    if st.button("➕ 1,000원 넣기"):
        st.session_state.inserted_money += 1000
with money_col3:
    if st.button("🔄 금액 초기화"):
        st.session_state.inserted_money = 0

# 현재 투입된 금액 표시
st.info(f"💵 **현재 투입된 금액: {st.session_state.inserted_money:,}원**")

st.markdown("---")

# 6. 음료 선택 및 구매 섹션
st.subheader("🛍️ 음료 선택 및 구매")

# 현재 재고가 있는 상품만 선택지에 노출
available_products = [name for name, info in st.session_state.products.items()]
selected_product = st.selectbox("구매하실 음료를 골라주세요:", available_products)

if st.button("🛒 구매하기", type="primary"):
    product_info = st.session_state.products[selected_product]
    
    # 예외 처리 1: 재고 부족
    if product_info["stock"] <= 0:
        st.error(f"❌ 죄송합니다. {selected_product}은(는) 현재 품절입니다.")
    
    # 예외 처리 2: 잔액 부족
    elif st.session_state.inserted_money < product_info["price"]:
        st.warning(f"⚠️ 금액이 부족합니다! ({product_info['price'] - st.session_state.inserted_money}원 더 필요함)")
    
    # 구매 성공
    else:
        # 차액(잔돈) 계산 및 재고 차감
        change = st.session_state.inserted_money - product_info["price"]
        st.session_state.products[selected_product]["stock"] -= 1
        st.session_state.inserted_money = 0 # 구매 후 투입 금액 초기화 (또는 잔돈으로 반환)
        
        st.success(f"🎉 성공적으로 구매했습니다! 여기 {selected_product} 나왔습니다.")
        if change > 0:
            st.balloons() # 축하 효과
            st.warning(f"🪙 잔돈 **{change:,}원**을 받아 가세요!")