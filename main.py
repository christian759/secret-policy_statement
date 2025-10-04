import streamlit as st
from datetime import date

# --- Page Config ---
st.set_page_config(
    page_title="Privacy Policy – Secret Pixel",
    page_icon="🔒",
    layout="centered",
)

# --- Title ---
st.title("🔒 Secret Pixel Privacy Policy")
st.write(f"**Effective Date:** {date.today().strftime('%B %d, %Y')}")

st.divider()

# --- 1. Introduction (always visible) ---
st.subheader("📖 Introduction")
st.markdown("""
Welcome to **Secret Pixel**, a steganography tool built for **privacy, data control, and transparency**.

This Privacy Policy explains **what we do — and what we *don’t do*** — with your data.
Secret Pixel operates **entirely on your device**:
- ✅ No remote storage
- ✅ No silent transfers
- ✅ No access to your hidden data
""")

st.divider()

# --- Expandable Sections ---
with st.expander("📷 Information We Collect", expanded=False):
    st.markdown("""
- **Personal Information**: None (no accounts, no identifiers).
- **Images & Hidden Data**: All processing is **local to your device**.
- **Optional Usage Data**: Only crash logs, *if you enable them*.
""")

with st.expander("⚙️ How We Use Information", expanded=False):
    st.markdown("""
If analytics are enabled, they’re used strictly for:
- 🛠️ Debugging
- 🧩 Stability improvements
- 🔧 Reliability

🚫 No advertising, no profiling, no reselling.
""")

with st.expander("🔐 Data Security", expanded=False):
    st.markdown("""
- No servers, syncs, or silent uploads.
- Data stays encrypted and bound to your device.
- Delete the app → everything is erased.
""")

with st.expander("🛡️ Third-Party Services", expanded=False):
    st.markdown("""
- No ads, no trackers, no SDKs.
- If integrations ever arrive, you’ll choose **before** anything changes.
""")

with st.expander("⚖️ Your Rights", expanded=False):
    st.markdown("""
You already hold the keys:
- 🗑️ Uninstalling the app wipes all hidden data.
- 🔒 No external servers = no lingering information.
""")

with st.expander("👶 Children’s Privacy", expanded=False):
    st.markdown("""
Not intended for children under 9.
We do not knowingly collect any data from minors.
""")

with st.expander("🔄 Policy Updates", expanded=False):
    st.markdown("""
Our Privacy Policy may evolve with technology and standards.
The **Effective Date** always reflects the most recent version.
""")

with st.expander("📬 Contact Us", expanded=False):
    st.markdown("""
📧 **contact@secretpixel.app**
🌐 **www.secretpixel.app**
""")

st.divider()

# --- Summary Card ---
st.subheader("✨ Quick Summary")
st.success("""
**Secret Pixel = Privacy by Design**

- 🔒 Your data never leaves your device
- 👀 No one can access your secrets
- 🧩 Simple, local, secure steganography

Your secrets stay **yours** — encrypted, unseen, and under your full control.
""")

# --- Footer ---
st.caption(
    f"© {date.today().year} Secret Pixel · Privacy by design · Security by default"
)
