import os
import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# =========================
# 初期設定
# =========================
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# =========================
# LLM呼び出し関数（課題要件）
# =========================
def ask_llm(input_text: str, expert_type: str) -> str:

    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY が設定されていません。")

    # 専門家タイプでSystemMessageを切り替える
    if expert_type == "栄養・健康アドバイザー":
        system_content = (
            "あなたは栄養と健康の専門家です。"
            "安全で実行しやすいアドバイスを、箇条書き中心でわかりやすく提供してください。"
        )
    else:
        system_content = (
            "あなたは旅行プランナーの専門家です。"
            "具体的で実行しやすい旅行プランを提案してください。"
        )

    llm = ChatOpenAI(
        model_name="gpt-4o-mini",
        temperature=0.3,
        api_key=OPENAI_API_KEY
    )

    messages = [
        SystemMessage(content=system_content),
        HumanMessage(content=input_text)
    ]

    # invokeを使用
    result = llm.invoke(messages)

    return result.content


# =========================
# Streamlit UI
# =========================
st.title("LangChain × LLM Webアプリ")

st.write("##### アプリ概要")
st.write("入力フォームにテキストを入力し、専門家タイプを選択して送信すると、LLMから回答が表示されます。")

st.write("##### 操作方法")
st.write("1. 専門家タイプを選択")
st.write("2. テキストを入力")
st.write("3. 『実行』ボタンを押す")

st.divider()

selected_item = st.radio(
    "専門家タイプを選択してください。",
    ["栄養・健康アドバイザー", "旅行プランナー"]
)

input_message = st.text_input(
    label="LLMに渡すテキストを入力してください。"
)

if st.button("実行"):

    st.divider()

    if input_message:

        try:
            answer = ask_llm(input_message, selected_item)
            st.write("### 回答")
            st.write(answer)

        except Exception as e:
            st.error(f"エラーが発生しました: {e}")

    else:
        st.error("テキストを入力してから『実行』ボタンを押してください。")