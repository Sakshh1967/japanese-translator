import os

import streamlit as st

from translate import translate_text

col1,col2 = st.columns(2)

with col1:
    st.title("JAPANESE TRANSLATOR 🈯",width="stretch")
    st.header("This Is Convert Your English Content To Japanese")

with col2:
    st.image(os.path.join(os.getcwd(),"static","images.png"))

english_text = st.text_area("Enter Your English Text Here",height=200)
translate_button=st.button("Translate To Japanese")

if translate_button:
    if english_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        try:
            translated_text = translate_text(english_text.strip())
        except RuntimeError as error:
            st.error(f"Translation failed: {error}")
        else:
            st.success("Translation Complete!")
            st.text_area("Translated Japanese Text", value=translated_text, height=200)