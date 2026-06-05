import streamlit as st
import requests
from requests.exceptions import ConnectionError

server_loc = "http://127.0.0.1:8001"
st.title("AI PDF DOCUMENT QUESTION ANSWER BOT")

c_file = st.file_uploader("Choose PDF", type=["pdf"])
if st.button("Upload PDF"):
    if c_file is None:
        st.error("Please choose a PDF file first.")
    else:
        files = {"file": c_file}
        try:
            res = requests.post(f"{server_loc}/uploads", files=files, timeout=10)
        except ConnectionError:
            st.error(f"Could not connect to backend at {server_loc}. Start the backend server and try again.")
            st.markdown(f"Backend URL: [{server_loc}]({server_loc})")
            st.code(
                "cd ai_pdf/be\n" +
                "c:/10kcooders/ai_pdf_i_h/.venv/Scripts/python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000",
                language="powershell",
            )
        except Exception as e:
            st.error(f"Upload failed: {e}")
        else:
            if res.status_code == 200:
                st.success(res.json().get("msg", "Upload complete"))
            else:
                st.error(res.text)

st.markdown("---")
question = st.text_input("Ask a question about the uploaded PDF")
if st.button("Ask Question"):
    if not question:
        st.error("Enter a question first.")
    else:
        try:
            res = requests.post(f"{server_loc}/query", json={"question": question}, timeout=10)
        except ConnectionError:
            st.error(f"Could not connect to backend at {server_loc}. Start the backend server and try again.")
            st.markdown(f"Backend URL: [{server_loc}]({server_loc})")
            st.code(
                "cd ai_pdf/be\n" +
                "c:/10kcooders/ai_pdf_i_h/.venv/Scripts/python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000",
                language="powershell",
            )
            st.stop()
        except Exception as e:
            st.error(f"Query failed: {e}")
            st.stop()

        data = res.json()
        if res.status_code == 200:
            if data.get("error"):
                st.error(data["error"])
            else:
                st.subheader("Question")
                st.write(data.get("question", ""))

                if data.get("answer"):
                    st.subheader("Answer")
                    st.write(data["answer"])

                st.write(f"**Retrieved chunks:** {data.get('retrieved_chunks', 0)}")

                if data.get("sources"):
                    st.subheader("Related vector chunks")
                    for idx, source in enumerate(data["sources"], start=1):
                        st.write(f"**Chunk {idx}:**")
                        st.write(source.get("content", ""))
                        metadata = source.get("metadata", {})
                        if metadata:
                            st.caption(f"Metadata: {metadata}")
        else:
            st.error(res.text)
