import streamlit as st
import json
from module_extractor import extract_modules

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Pulse | Module Extraction AI Agent",
    page_icon="📘",
    layout="wide"
)

# ------------------ Session State ------------------
if "extracted" not in st.session_state:
    st.session_state.extracted = False
if "modules" not in st.session_state:
    st.session_state.modules = None

# ------------------ Custom CSS ------------------
st.markdown("""
<style>
.center-box {
    max-width: 700px;
    margin: auto;
    padding-top: 120px;
}
.title {
    font-size: 2.3rem;
    font-weight: 700;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #6b7280;
    margin-bottom: 2rem;
}
.top-box {
    background-color: #f9fafb;
    padding: 1.2rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
}
</style>
""", unsafe_allow_html=True)

# ------------------ Header ------------------
st.markdown('<div class="title">Pulse – Module Extraction AI Agent</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Extract structured modules and submodules from help documentation</div>',
    unsafe_allow_html=True
)

# =================================================
# 1️⃣ INITIAL CENTER-ALIGNED VIEW
# =================================================
if not st.session_state.extracted:

    with st.container():
        st.markdown('<div class="center-box">', unsafe_allow_html=True)

        urls_input = st.text_area(
            "Enter documentation URLs",
            height=180,
            placeholder="https://help.zluri.com/\nhttps://wordpress.org/documentation/"
        )

        extract_btn = st.button("🚀 Extract Modules", use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)

        if extract_btn:
            urls = [u.strip() for u in urls_input.split("\n") if u.strip()]
            if not urls:
                st.error("Please enter at least one valid URL.")
            else:
                with st.spinner("Processing documentation..."):
                    modules = extract_modules(urls)
                    st.session_state.modules = modules
                    st.session_state.extracted = True
                    st.rerun()

# =================================================
# 2️⃣ LEFT-ALIGNED INPUT + RIGHT OUTPUT VIEW
# =================================================
else:
    left, right = st.columns([1, 3])

    # ------------------ LEFT PANEL ------------------
    with left:
        st.subheader("📥 Documentation URLs")

        urls_input = st.text_area(
            "Edit URLs if needed",
            height=200
        )

        if st.button("🔁 Re-extract Modules", use_container_width=True):
            urls = [u.strip() for u in urls_input.split("\n") if u.strip()]
            if urls:
                with st.spinner("Reprocessing documentation..."):
                    st.session_state.modules = extract_modules(urls)
                    st.rerun()

    # ------------------ RIGHT PANEL ------------------
    with right:
        modules = st.session_state.modules

        module_count = len(modules)
        submodule_count = sum(len(m["Submodules"]) for m in modules)

        # -------- TOP SUMMARY BOX --------
        st.markdown('<div class="top-box">', unsafe_allow_html=True)

        st.success("Extraction complete")
        st.write("Modules extracted successfully!")

        col1, col2, col3 = st.columns([1, 1, 1])

        col1.metric("📦 Total Modules", module_count)
        col2.metric("🧩 Total Submodules", submodule_count)

        json_data = json.dumps(modules, indent=2)

        col3.download_button(
            "⬇️ Download JSON",
            data=json_data,
            file_name="pulse_module_extraction.json",
            mime="application/json",
            use_container_width=True
        )

        st.markdown("</div>", unsafe_allow_html=True)

        # -------- MODULE VIEW --------
        st.subheader("📂 Extracted Modules")

        for mod in modules:
            with st.expander(f"📘 {mod['module']}"):
                st.markdown(f"**Description:** {mod['Description']}")

                if mod["Submodules"]:
                    for name, desc in mod["Submodules"].items():
                        st.markdown(f"- **{name}**: {desc}")
                else:
                    st.caption("No submodules detected")

        # -------- RAW JSON --------
        st.subheader("📄 Raw JSON Output")
        st.json(modules)
