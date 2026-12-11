import streamlit as st

st.set_page_config(
    page_title="Hindi Reel AI Studio",
    page_icon="🎬"
)

st.title("🎬 Hindi Reel AI Studio")
st.write("अपनी हिंदी Instagram Reel की तैयारी करें।")

topic = st.text_input(
    "वीडियो का टॉपिक लिखें",
    placeholder="जैसे: हवाई जहाज कैसे उड़ता है?"
)

style = st.selectbox(
    "वीडियो का प्रकार चुनें",
    ["Education", "Facts", "Comedy", "Motivation"]
)

duration = st.selectbox(
    "वीडियो कितने सेकंड की हो?",
    [30, 40, 60]
)

if st.button("Generate Reel"):
    if topic:
        st.subheader("आपका वीडियो टॉपिक")
        st.write(topic)

        st.subheader("वीडियो की शुरुआती लाइन")
        st.write(f"क्या आप जानते हैं? {topic}")

        st.subheader("वीडियो की जानकारी")
        st.write(f"Category: {style}")
        st.write(f"Duration: {duration} seconds")

        st.subheader("Caption")
        st.write(f"{topic} 🤯 जानिए पूरी जानकारी!")

        st.success("आपकी Reel का शुरुआती ड्राफ्ट तैयार है!")
    else:
        st.warning("पहले वीडियो का टॉपिक लिखें।")
