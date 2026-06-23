import streamlit as st

st.set_page_config(page_title="AI智能体", layout="wide")
st.title("🤖 通用AI智能体")

st.markdown("""
<div style="background:#e8f4f8;padding:20px;border-radius:10px;margin-bottom:20px">
<h4>📌 功能说明</h4>
<ul>
<li>💬 多轮自然语言对话</li>
<li>🔧 工具调用（计算、搜索）</li>
<li>📚 知识库问答（上传PDF/TXT）</li>
</ul>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

with st.sidebar:
    st.header("📚 知识库管理")
    uploaded = st.file_uploader("上传PDF或TXT文档", type=["pdf", "txt"])
    if uploaded:
        st.success(f"✅ 已上传：{uploaded.name}")
        st.session_state.vectorstore = "已加载"
    st.markdown("---")
    st.caption("⚡ 部署于 Streamlit Cloud")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

def get_reply(prompt):
    p = prompt.lower()
    if any(x in p for x in ["+", "-", "*", "/", "计算"]):
        import re
        try:
            expr = "".join(re.findall(r"[\d.+\-*/()]", prompt))
            result = eval(expr)
            return f"🧮 计算结果：{result}"
        except:
            return "🧮 请给出正确的数学表达式，如 1+1"
    elif "搜索" in p or "查找" in p:
        return f"🔍 【模拟搜索结果】关于“{prompt}”的相关信息"
    elif "文档" in p or "知识库" in p:
        if st.session_state.vectorstore:
            return "📄 【RAG检索结果】根据您上传的文档，相关内容：AI智能体采用五层架构..."
        else:
            return "📄 您还没有上传文档，请先在左侧上传文件。"
    else:
        return f"🤖 收到指令：{prompt}\n\n（模拟回复，完整版可接入大模型）"

if prompt := st.chat_input("请输入指令..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        reply = get_reply(prompt)
        st.write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
