
import streamlit as st

from backend_api import upload_document_to_backend


def display_header():
    """Displays the Gemini-inspired main screen header."""

    st.markdown(
        """
        <div style="display:flex; justify-content:space-between;
                    align-items:center; margin-bottom:55px;">
            <div style="font-size:21px; font-weight:600;
                        letter-spacing:-0.5px;">
                ✦ AI Assistant
            </div>
            <div style="font-size:11px; color:#888;
                        letter-spacing:1.5px;">
                INTELLIGENCE / 001
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Show greeting only when the conversation is empty
    if not st.session_state.messages:
        st.markdown(
            """
            <div style="margin-top:65px; margin-bottom:35px;">
                <div style="
                    font-size:13px;
                    color:#888;
                    letter-spacing:2px;
                    margin-bottom:15px;">
                    YOUR PERSONAL AI WORKSPACE
                </div>

                <div class="welcome-title">
                    Hello, what are we<br>exploring today?
                </div>

                <div class="welcome-subtitle">
                    Ask a question. Explore an idea. Discover something new.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


def render_document_upload_section(fastapi_base_url: str):
    """Renders PDF upload controls in the sidebar."""

    with st.sidebar:
        st.markdown("### Knowledge Base")
        st.caption("UPLOAD YOUR DOCUMENTS")

        uploaded_file = st.file_uploader(
            "Choose a PDF file",
            type="pdf",
            key="pdf_uploader"
        )

        if st.button("＋ Upload PDF", key="upload_pdf_button",
                     use_container_width=True):

            if uploaded_file is not None:
                with st.spinner(f"Uploading {uploaded_file.name}..."):
                    try:
                        upload_data = upload_document_to_backend(
                            fastapi_base_url,
                            uploaded_file
                        )

                        st.success(
                            f"Uploaded successfully! "
                            f"{upload_data.get('processed_chunks')} chunks indexed."
                        )

                    except Exception as e:
                        st.error(f"Upload failed: {e}")

            else:
                st.warning("Please select a PDF first.")

        st.divider()


def render_agent_settings_section():
    """Renders agent settings in the sidebar."""

    with st.sidebar:
        st.markdown("### Agent Settings")

        st.checkbox(
            "Enable Web Search",
            key="web_search_enabled",
            help=(
                "When enabled, the agent can search the web "
                "when appropriate."
            )
        )

        st.divider()

        st.markdown("### System Status")

        st.markdown(
            """
            <div style="font-size:12px; line-height:2;">
                <span style="color:#34a853;">●</span> AI Agent<br>
                <span style="color:#34a853;">●</span> Knowledge Base<br>
                <span style="color:#34a853;">●</span> Conversation Engine
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption("AI ASSISTANT ·  INTERFACE")


def display_chat_history():
    """Displays conversation history."""

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def display_trace_events(trace_events: list):
    """Displays the agent workflow inside an expandable panel."""

    if trace_events:
        with st.expander("⚙️  Agent Workflow", expanded=False):

            for event in trace_events:
                details = event.get("details") or {}
                node_name = event.get("node_name", "unknown")

                icon_map = {
                    "router": "↗",
                    "rag_lookup": "▤",
                    "web_search": "◎",
                    "answer": "✦",
                    "__end__": "✓"
                }

                icon = icon_map.get(node_name, "•")

                st.markdown(
                    f"**{icon} Step {event.get('step', '?')}: "
                    f"{node_name.replace('_', ' ').title()}**"
                )

                st.write(event.get("description", ""))

                if node_name == "rag_lookup":
                    verdict = details.get("sufficiency_verdict")

                    if verdict == "Sufficient":
                        st.success("Relevant information found in your documents.")
                    elif verdict:
                        st.warning("Insufficient document information.")

                summary = details.get("retrieved_content_summary")

                if summary:
                    st.caption(summary)

                if node_name == "router" and details.get(
                    "router_override_reason"
                ):
                    st.info(details["router_override_reason"])

                st.divider()
