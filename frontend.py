import streamlit as st
import requests

# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# SIDEBAR OPEN BUTTON FIX
# =========================================================

st.markdown("""
<style>

/* SHOW STREAMLIT SIDEBAR OPEN/CLOSE BUTTON */

[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;

    position: fixed !important;

    top: 80px !important;
    left: 18px !important;

    z-index: 999999 !important;

    background: linear-gradient(
        135deg,
        #6366f1,
        #8b5cf6
    ) !important;

    border-radius: 12px !important;

    width: 48px !important;
    height: 48px !important;

    align-items: center !important;
    justify-content: center !important;

    box-shadow:
        0 8px 25px rgba(99, 102, 241, 0.45) !important;
}


/* SIDEBAR OPEN ICON */

[data-testid="stSidebarCollapsedControl"] button {

    display: flex !important;

    visibility: visible !important;

    opacity: 1 !important;

    width: 48px !important;
    height: 48px !important;

    align-items: center !important;
    justify-content: center !important;

    background: transparent !important;

    border: none !important;

}


/* MAKE ICON WHITE */

[data-testid="stSidebarCollapsedControl"] svg {

    fill: #ffffff !important;

    color: #ffffff !important;

    width: 25px !important;

    height: 25px !important;

    opacity: 1 !important;

}

</style>
""", unsafe_allow_html=True)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(99,102,241,0.15),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 20%,
            rgba(6,182,212,0.12),
            transparent 30%
        ),
        linear-gradient(
            135deg,
            #07111f 0%,
            #0b1220 50%,
            #111827 100%
        );
}


/* SIDEBAR */

[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            #0f172a 0%,
            #111827 100%
        );

    border-right:
        1px solid rgba(255,255,255,0.08);
}


[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {

    color: #f8fafc !important;

}


/* =====================================================
   FILE UPLOADER
===================================================== */

[data-testid="stFileUploader"] {

    background: #ffffff !important;

    border-radius: 16px !important;

    padding: 15px !important;

}


[data-testid="stFileUploaderDropzone"] {

    display: flex !important;

    flex-direction: column !important;

    align-items: center !important;

    justify-content: center !important;

    text-align: center !important;

    min-height: 120px !important;

}


[data-testid="stFileUploaderDropzone"] button {

    display: flex !important;

    align-items: center !important;

    justify-content: center !important;

    margin: auto !important;

    color: #111827 !important;

    background: #f8fafc !important;

    border: 1px solid #cbd5e1 !important;

    border-radius: 12px !important;

    font-weight: 600 !important;

}


[data-testid="stFileUploaderDropzone"] button * {

    color: #111827 !important;

}


[data-testid="stFileUploaderDropzoneInstructions"] {

    text-align: center !important;

}


[data-testid="stFileUploader"] small {

    color: #64748b !important;

    text-align: center !important;

}


/* =====================================================
   HERO SECTION
===================================================== */

.hero-container {

    padding: 35px;

    border-radius: 24px;

    background:
        linear-gradient(
            135deg,
            rgba(79,70,229,0.30),
            rgba(6,182,212,0.15)
        );

    border:
        1px solid rgba(255,255,255,0.12);

    margin-bottom: 25px;

    box-shadow:
        0 20px 50px rgba(0,0,0,0.25);

}


.hero-title {

    font-size: 52px;

    font-weight: 800;

    margin-bottom: 8px;

    background:
        linear-gradient(
            90deg,
            #a5b4fc,
            #67e8f9
        );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;

}


.hero-subtitle {

    font-size: 23px;

    color: #e2e8f0;

    font-weight: 600;

}


.hero-description {

    color: #94a3b8;

    font-size: 16px;

    margin-top: 12px;

    line-height: 1.7;

}


/* =====================================================
   FEATURE CARDS
===================================================== */

.feature-card {

    padding: 25px;

    border-radius: 18px;

    background:
        rgba(15,23,42,0.70);

    border:
        1px solid rgba(255,255,255,0.10);

    min-height: 165px;

}


.feature-title {

    font-size: 19px;

    font-weight: 700;

    color: #f8fafc;

    margin-bottom: 15px;

}


.feature-text {

    color: #94a3b8;

    font-size: 14px;

    line-height: 1.6;

}


/* =====================================================
   DOCUMENT CARD
===================================================== */

.document-card {

    padding: 20px;

    border-radius: 16px;

    background:
        linear-gradient(
            135deg,
            rgba(16,185,129,0.20),
            rgba(6,182,212,0.12)
        );

    border:
        1px solid rgba(52,211,153,0.35);

    margin-bottom: 20px;

    color: #e2e8f0;

}


/* =====================================================
   CHAT SECTION
===================================================== */

[data-testid="stChatMessage"] {

    background:
        rgba(15,23,42,0.85) !important;

    border:
        1px solid rgba(99,102,241,0.30) !important;

    border-radius:
        18px !important;

    padding:
        15px !important;

    margin-bottom:
        12px !important;

}


[data-testid="stChatMessage"] p {

    color:
        #f8fafc !important;

}


/* CHAT INPUT */

[data-testid="stChatInput"] {

    background:
        #ffffff !important;

    border:
        2px solid #6366f1 !important;

    border-radius:
        18px !important;

    box-shadow:
        0 0 25px rgba(99,102,241,0.25);

}


[data-testid="stChatInput"] textarea {

    color:
        #111827 !important;

    font-size:
        16px !important;

}


[data-testid="stChatInput"] textarea::placeholder {

    color:
        #64748b !important;

}


/* CHAT TITLE */

.chat-title {

    font-size:
        32px;

    font-weight:
        750;

    color:
        #f8fafc;

    margin-top:
        20px;

}


.chat-description {

    color:
        #94a3b8;

    font-size:
        15px;

    margin-bottom:
        20px;

}


/* =====================================================
   BUTTONS
===================================================== */

.stButton > button {

    border-radius:
        12px;

    font-weight:
        600;

}


/* =====================================================
   FOOTER
===================================================== */

.footer {

    text-align:
        center;

    color:
        #64748b;

    padding:
        20px;

    line-height:
        2;

}

/* =====================================================
   TEXT VISIBILITY FIX
===================================================== */

.stApp {
    color: #f8fafc;
}

/* NORMAL STREAMLIT TEXT */

[data-testid="stMarkdownContainer"] p {
    color: #f1f5f9 !important;
    opacity: 1 !important;
}

/* DOCUMENT CHAT DESCRIPTION */

.chat-description {
    color: #cbd5e1 !important;
    opacity: 1 !important;
}

/* =====================================================
   METRIC VISIBILITY
===================================================== */

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
    opacity: 1 !important;
}

[data-testid="stMetricLabel"] p {
    color: #cbd5e1 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    opacity: 1 !important;
}

[data-testid="stMetricValue"] div {
    color: #ffffff !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* =====================================================
   CHAT MESSAGE VISIBILITY
===================================================== */

[data-testid="stChatMessage"] {
    background: #111a30 !important;
    border: 1px solid #334155 !important;
    border-radius: 18px !important;
    opacity: 1 !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {
    color: #f8fafc !important;
    opacity: 1 !important;
}

[data-testid="stChatMessage"] strong {
    color: #ffffff !important;
    opacity: 1 !important;
}

/* =====================================================
   CHAT INPUT - COMPLETE COLORED BORDER
===================================================== */

[data-testid="stChatInput"] {
    position: relative !important;
    border: 2px solid transparent !important;
    border-radius: 18px !important;

    background:
        linear-gradient(#f8fafc, #f8fafc) padding-box,
        linear-gradient(
            90deg,
            #6366f1,
            #8b5cf6,
            #ec4899,
            #6366f1
        ) border-box !important;

    box-shadow:
        0 0 25px rgba(99, 102, 241, 0.30) !important;

    overflow: hidden !important;
}

/* REMOVE STREAMLIT INNER BORDER */

[data-testid="stChatInput"] > div {
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
    background: transparent !important;
}

[data-testid="stChatInput"] textarea {
    color: #0f172a !important;
    background: transparent !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
    font-size: 16px !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748b !important;
    opacity: 1 !important;
}

/* SEND BUTTON */

[data-testid="stChatInput"] button {
    border-radius: 50% !important;
}

/* =====================================================
   SIDEBAR SELECTED FILE VISIBILITY
===================================================== */

[data-testid="stFileUploaderFile"] {
    color: #111827 !important;
}

[data-testid="stFileUploaderFile"] span,
[data-testid="stFileUploaderFile"] p,
[data-testid="stFileUploaderFile"] small {
    color: #334155 !important;
    opacity: 1 !important;
}
            
/* SIDEBAR CLOSE BUTTON */

[data-testid="stSidebar"] button {
    visibility: visible !important;
    opacity: 1 !important;
}

[data-testid="stSidebar"] button svg {
    visibility: visible !important;
    opacity: 1 !important;
}
            
/* =====================================================
   FORCE SIDEBAR REOPEN BUTTON TO BE VISIBLE
===================================================== */

[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;

    position: fixed !important;
    top: 85px !important;
    left: 20px !important;

    width: 52px !important;
    height: 52px !important;

    background: linear-gradient(
        135deg,
        #6366f1,
        #8b5cf6,
        #ec4899
    ) !important;

    border: 2px solid #ffffff !important;
    border-radius: 14px !important;

    z-index: 9999999 !important;

    align-items: center !important;
    justify-content: center !important;

    box-shadow: 0 0 25px rgba(139, 92, 246, 0.7) !important;
}


/* SIDEBAR OPEN BUTTON */

[data-testid="stSidebarCollapsedControl"] button {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;

    width: 100% !important;
    height: 100% !important;

    align-items: center !important;
    justify-content: center !important;

    background: transparent !important;
    border: none !important;
}


/* SIDEBAR OPEN ICON */

[data-testid="stSidebarCollapsedControl"] svg {
    display: block !important;
    visibility: visible !important;
    opacity: 1 !important;

    color: #ffffff !important;
    fill: #ffffff !important;
    stroke: #ffffff !important;

    width: 28px !important;
    height: 28px !important;
}


/* STREAMLIT HEADER MUST NOT HIDE BUTTON */

[data-testid="stHeader"] {
    z-index: 999999 !important;
}


/* SIDEBAR CLOSE BUTTON */

[data-testid="stSidebar"] button {
    visibility: visible !important;
    opacity: 1 !important;
}
            
/* =====================================================
   FINAL SIDEBAR + UPLOAD VISIBILITY FIX
===================================================== */


/* ---------- SIDEBAR REOPEN CONTROL ---------- */

[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;

    position: fixed !important;
    top: 12px !important;
    left: 12px !important;

    width: 46px !important;
    height: 46px !important;

    background: #7c3aed !important;
    border: 2px solid #a78bfa !important;
    border-radius: 12px !important;

    align-items: center !important;
    justify-content: center !important;

    z-index: 9999999 !important;

    box-shadow:
        0 0 12px rgba(124, 58, 237, 0.8),
        0 0 25px rgba(236, 72, 153, 0.4) !important;
}


/* REOPEN BUTTON */

[data-testid="stSidebarCollapsedControl"] button {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;

    width: 46px !important;
    height: 46px !important;

    background: #7c3aed !important;
    border: none !important;
    border-radius: 10px !important;

    align-items: center !important;
    justify-content: center !important;
}


/* REOPEN ICON */

[data-testid="stSidebarCollapsedControl"] svg {
    display: block !important;
    visibility: visible !important;
    opacity: 1 !important;

    color: #ffffff !important;
    fill: none !important;
    stroke: #ffffff !important;

    width: 26px !important;
    height: 26px !important;

    stroke-width: 3px !important;
}


/* ---------- FILE UPLOADER ---------- */

[data-testid="stFileUploader"] {
    opacity: 1 !important;
}


/* UPLOADER WHITE BOX */

[data-testid="stFileUploaderDropzone"] {
    background: #ffffff !important;
    opacity: 1 !important;

    border: 2px dashed #8b5cf6 !important;
    border-radius: 18px !important;
}


/* SELECT YOUR PDF TEXT */

[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] small {
    color: #475569 !important;
    opacity: 1 !important;
}


/* UPLOAD BUTTON */

[data-testid="stFileUploaderDropzone"] button {
    background: #7c3aed !important;
    color: #ffffff !important;

    border: 2px solid #8b5cf6 !important;
    border-radius: 12px !important;

    opacity: 1 !important;

    font-weight: 700 !important;
    font-size: 15px !important;

    padding: 10px 20px !important;

    box-shadow: 0 5px 15px rgba(124, 58, 237, 0.35) !important;
}


/* FORCE UPLOAD WORD WHITE */

[data-testid="stFileUploaderDropzone"] button p,
[data-testid="stFileUploaderDropzone"] button span,
[data-testid="stFileUploaderDropzone"] button div {
    color: #ffffff !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}


/* UPLOAD ICON */

[data-testid="stFileUploaderDropzone"] button svg {
    color: #ffffff !important;
    stroke: #ffffff !important;
    opacity: 1 !important;
}


/* UPLOAD BUTTON HOVER */

[data-testid="stFileUploaderDropzone"] button:hover {
    background: #8b5cf6 !important;
    border-color: #c4b5fd !important;

    transform: translateY(-1px) !important;

    box-shadow: 0 8px 20px rgba(139, 92, 246, 0.5) !important;
}


/* UPLOADER INSTRUCTION TEXT */

[data-testid="stFileUploaderDropzoneInstructions"] span {
    color: #334155 !important;
    opacity: 1 !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] small {
    color: #64748b !important;
    opacity: 1 !important;
}
            
</style>
""", unsafe_allow_html=True)

# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_uploaded" not in st.session_state:
    st.session_state.document_uploaded = False

if "filename" not in st.session_state:
    st.session_state.filename = None

if "document_info" not in st.session_state:
    st.session_state.document_info = {}


# =========================================================
# BACKEND HEALTH CHECK
# =========================================================

def check_backend():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        return response.status_code == 200

    except requests.exceptions.RequestException:
        return False


backend_online = check_backend()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("🧠 DocuMind AI")

    st.caption("Intelligent Document Assistant")

    st.divider()

    st.header("📁 Upload Document")

    uploaded_file = st.file_uploader(
        "Select your PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.caption(
            f"Selected: {uploaded_file.name}"
        )

        if st.button(
            "🚀 Process Document",
            use_container_width=True
        ):

            if not backend_online:

                st.error(
                    "Backend is offline. Start FastAPI first."
                )

            else:

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                try:

                    with st.spinner(
                        "Reading, chunking and indexing document..."
                    ):

                        response = requests.post(
                            f"{API_URL}/documents/upload",
                            files=files,
                            timeout=300
                        )

                    if response.status_code == 200:

                        result = response.json()

                        st.session_state.document_uploaded = True

                        st.session_state.filename = result.get(
                            "filename"
                        )

                        st.session_state.document_info = result

                        st.session_state.messages = []

                        st.success(
                            "Document indexed successfully!"
                        )

                        st.rerun()

                    else:

                        st.error(
                            f"Upload failed: {response.text}"
                        )

                except requests.exceptions.RequestException as error:

                    st.error(
                        f"Connection error: {error}"
                    )

    st.divider()

    st.header("⚡ System Status")

    if backend_online:
        st.success("● Backend Connected")
    else:
        st.error("● Backend Offline")

    if st.session_state.document_uploaded:

        st.success("● Vector Database Ready")

        st.info("● RAG Engine Active")

    else:

        st.warning("● Waiting for Document")

    st.divider()

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


# =========================================================
# HERO SECTION
# =========================================================

st.markdown(
    """<div class="hero-container">
<div class="hero-title">DocuMind AI</div>
<div class="hero-subtitle">Chat with your documents using Artificial Intelligence</div>
<div class="hero-description">Upload a PDF, transform its content into vector embeddings, retrieve relevant information and generate intelligent answers using Retrieval-Augmented Generation.</div>
</div>""",
    unsafe_allow_html=True
)


# =========================================================
# FEATURE CARDS
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """<div class="feature-card">
<div class="feature-title">📄 Smart PDF Processing</div>
<div class="feature-text">Automatically extracts and processes textual content from uploaded PDF documents.</div>
</div>""",
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        """<div class="feature-card">
<div class="feature-title">🔎 Semantic Search</div>
<div class="feature-text">Uses vector embeddings and similarity search to retrieve relevant document information.</div>
</div>""",
        unsafe_allow_html=True
    )


with col3:

    st.markdown(
        """<div class="feature-card">
<div class="feature-title">🤖 AI-Powered Answers</div>
<div class="feature-text">Generates context-aware answers using a local Ollama large language model.</div>
</div>""",
        unsafe_allow_html=True
    )


st.write("")


# =========================================================
# DOCUMENT INFORMATION
# =========================================================

if st.session_state.document_uploaded:

    info = st.session_state.document_info

    st.markdown(
        f"""<div class="document-card">
<b>📄 Active Document</b><br><br>
{st.session_state.filename}
</div>""",
        unsafe_allow_html=True
    )

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Characters",
        info.get("characters", 0)
    )

    metric2.metric(
        "Text Chunks",
        info.get("chunks", 0)
    )

    metric3.metric(
        "Embeddings",
        info.get("embeddings", 0)
    )

else:

    st.info(
        "👈 Upload a PDF document from the sidebar to activate DocuMind AI."
    )


st.divider()


# =========================================================
# CHAT SECTION
# =========================================================

st.markdown(
    """<div class="chat-title">💬 Document Chat</div>
<div class="chat-description">
Ask intelligent questions based on the content of your uploaded document.
</div>""",
    unsafe_allow_html=True
)


for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


question = st.chat_input(
    "Ask DocuMind AI about your document...",
    disabled=not st.session_state.document_uploaded
)


if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)


    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "Searching document and generating answer..."
            ):

                response = requests.post(
                    f"{API_URL}/chat/",
                    json={
                        "question": question
                    },
                    timeout=300
                )


            if response.status_code == 200:

                result = response.json()

                answer = result.get(
                    "answer",
                    "No answer was generated."
                )

                st.markdown(answer)

            else:

                answer = (
                    f"Unable to generate answer: "
                    f"{response.text}"
                )

                st.error(answer)


        except requests.exceptions.RequestException as error:

            answer = (
                f"Backend connection failed: {error}"
            )

            st.error(answer)


    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    """<div class="footer">
<b>DocuMind AI • Retrieval-Augmented Generation System</b><br>
FastAPI • ChromaDB • Sentence Transformers • Ollama • Streamlit
</div>""",
    unsafe_allow_html=True
)