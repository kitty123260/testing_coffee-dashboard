import streamlit as st
import pandas as pd

st.set_page_config(page_title="咖啡店報表系統", layout="wide")
st.title("📊 咖啡店數據診斷中心")

try:
    df = pd.read_excel("sales_data.xlsx")

    # --- 側邊欄：互動式篩選器 ---
    st.sidebar.header("🔍 數據篩選")
    
    # 讓使用者選擇講師 (多選)
    all_instructors = df['講師名稱'].unique().tolist()
    selected_instructors = st.sidebar.multiselect(
        "選擇講師", 
        options=all_instructors, 
        default=all_instructors
    )

    # 根據選擇過濾數據
    mask = df['講師名稱'].isin(selected_instructors)
    filtered_df = df[mask]

    # --- 顯示過濾後的指標 ---
    col1, col2 = st.columns(2)
    col1.metric("選定範圍總人數", filtered_df['參與人數'].sum())
    col2.metric("選定範圍總金額", f"${filtered_df['銷售金額'].sum():,}")

    # --- 圖表展示 ---
    st.markdown("---")
    st.subheader(f"📅 {', '.join(selected_instructors)} 的表現趨勢")
    st.line_chart(filtered_df.set_index('日期')['銷售金額'])

    # 顯示過濾後的明細
    with st.expander("查看過濾後的數據清單"):
        st.write(filtered_df)

except Exception as e:
    st.error(f"讀取失敗：{e}")

from sklearn.linear_model import LinearRegression
import numpy as np

# --- 新增：預測分析區塊 ---
st.markdown("---")
st.header("🔮 3. 預測分析 (Predictive Analysis)")

# 準備數據：將日期轉換為數字 (第1天, 第2天...)
df['日數'] = np.arange(len(df))
X = df[['日數']]
y = df['銷售金額']

# 訓練一個超簡單的預測模型
model = LinearRegression()
model.fit(X, y)

# 預測「明天」 (最後一天 + 1)
next_day_index = len(df)
prediction = model.predict([[next_day_index]])

# 顯示預測結果
col_p1, col_p2 = st.columns(2)
with col_p1:
    st.info(f"根據目前趨勢，預測明天的銷售額為：")
    st.subheader(f"💰 ${prediction[0]:,.0f}")

with col_p2:
    st.write("💡 **建議動作：**")
    if prediction[0] > df['銷售金額'].mean():
        st.success("趨勢看漲！建議增加咖啡豆庫存量。")
    else:
        st.warning("趨勢放緩，建議推出促銷活動吸引顧客。")
