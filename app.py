import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="EduPro Dashboard", layout="wide")
st.title("🎓 EduPro: Student Smart Dashboard")

try:
    df = pd.read_csv('data/clustered_users.csv')
    user_id = st.sidebar.selectbox("Student ID:", df['UserID'].unique())
    user_data = df[df['UserID'] == user_id].iloc[0]

    # Metrics
    c1, c2, c3 = st.columns(3)
    c1.metric("Courses", int(user_data['Total_Courses']))
    c2.metric("Spent", f"₹{user_data['Total_Spent']}")
    c3.metric("Completion",f"{float(user_data['Avg_Completion'])*100:.1f}%")

    st.divider()

    # Chart
    st.subheader("📊 Spending Analysis")
    fig = px.bar(df, x='UserID', y='Total_Spent', color='Total_Spent')
    st.plotly_chart(fig, use_container_width=True)

    # Recommendation
    st.subheader("🎯 Recommendation")
    if user_data['Segment'] == 0:
        st.success("Expert Student: Join Advanced AI")
    else:
        st.info("Growing Student: Join Python Basics")

except Exception as e:
    st.error("Data load nahi hua. Terminal mein 'python main.py' run karein.")