import streamlit as st

st.set_page_config(page_title="成绩查询器", page_icon="🎓")

st.title("🎓 Python 成绩查询器")
st.write("欢迎使用成绩查询系统！")

score = st.number_input(
    "请输入你的考试成绩",
    min_value=0,
    max_value=100,
    value=85,
    step=1,
)

if st.button("查询成绩"):
    if score >= 90:
        st.success("优秀 🎉")
    elif score >= 80:
        st.info("良好 👍")
    elif score >= 60:
        st.warning("及格 😊")
    else:
        st.error("不及格，继续努力！")
