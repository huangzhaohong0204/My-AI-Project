import streamlit as st

# -------------------------- 作业要求：显示学号和姓名 --------------------------
st.set_page_config(page_title="我的AI项目展示", layout="centered")
st.title("📊 AI 前端展示项目")
st.subheader("👤 个人信息")
st.write("**学号：** 423830204 ")
st.write("**姓名：** 黄昭鸿 ")
st.divider()

# -------------------------- 前沿AI功能 --------------------------
st.subheader("🤖 AI 文本生成演示")
user_input = st.text_input("请输入你的问题：", placeholder="比如：介绍一下这个项目")
if st.button("生成AI回答"):
    # 模拟AI生成（也可以接入真实大模型API，比如通义千问、文心一言）
    ai_response = f"你好！这是一个结合AI技术的前端展示项目，已完成课程作业要求，前端界面显示了学号和姓名，项目代码已托管到GitHub。"
    st.success("AI 回答：")
    st.write(ai_response)

# 项目说明
st.divider()
st.info("本项目为课程作业，基于Streamlit搭建，结合AI技术，满足GitHub项目托管、前端展示个人信息的要求。")