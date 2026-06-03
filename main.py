import streamlit as st
from langchain_classic.memory import ConversationBufferMemory
from utils import get_chat_response

st.title("AI智能助手")

with st.sidebar:
    api_key = st.text_input("请输入DeepSeek_API_Key:",type="password")


# 设置记忆块
# 会话状态没有时才会初始化记忆，不然记忆一直存在
if "memory" not in st.session_state:
    # 设置记忆会话
    st.session_state["memory"] = ConversationBufferMemory(return_messages=True)
    # 设置消息会话
    st.session_state["messages"] = [{"role": "ai", "content": "你好我是你的AI助手，有什么可以帮助你的"}]

# 把消息会话中的消息进行打印
for message in st.session_state["messages"]:
    st.chat_message(message["role"]).write(message["content"])

# 提示词输入
prompt = st.chat_input()
if prompt:
    if not api_key:
        st.info("请输入api-key")
        st.stop()
    # 记忆里加上用户的提问
    st.session_state["messages"].append({"role": "human", "content": prompt})
    # 打印用户信息
    st.chat_message("human").write(prompt)

    with st.spinner("AI正在思考中，请稍等..."):
        # 调用AI
        response = get_chat_response(prompt, memory=st.session_state["memory"], api_key=api_key)
    # 处理AI的消息
    msg ={"role": "ai", "content": response}
    # 存入记忆
    st.session_state["messages"].append(msg)
    # 进行打印
    st.chat_message("ai").write(response)
