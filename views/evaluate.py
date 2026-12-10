import streamlit as st

from utils.config import GOOGLE_FORM_URL, KOBO_URL
from utils.ui import page_header

page_header(
    "Feedback", "Evaluate the app",
    "Tell us how the app worked for you. The questionnaire is the same on both platforms and takes about "
    "five minutes; fill in only one of them.",
)

forms = [
    ("KoboToolbox", KOBO_URL, ":material/assignment:",
     "Works well on a phone and even offline once the form is loaded."),
    ("Google Forms", GOOGLE_FORM_URL, ":material/description:",
     "Quick to fill in from a browser, with a Google account or without."),
]
cols = st.columns(2, gap="large")
for i, (col, (name, url, icon, text)) in enumerate(zip(cols, forms)):
    with col, st.container(border=True, key=f"card_form_{i}"):
        st.subheader(name)
        st.write(text)
        ready = "REPLACE_ME" not in url
        st.link_button(f"Open the {name} form", url, type="primary", icon=icon, disabled=not ready,
                       width="stretch")
        if not ready:
            st.caption("The link will be available once the form is published.")

st.caption(
    "The questionnaire covers your profile, how you used the app, its usefulness, ease of use, "
    "the problems you met and your overall satisfaction."
)
