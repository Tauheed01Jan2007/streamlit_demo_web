from PIL import Image
import io
import streamlit as st
import datetime

st.header("PixoraPDF")
file_uploaded= st.file_uploader(":green[**Any type photo convert pdf**]", type=["png", "jpg", "jpeg", "webp", "csv"], max_upload_size=100,accept_multiple_files=True)

if file_uploaded:
    images = [Image.open(p).convert("RGB") for p in file_uploaded]
    filename = f"{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.pdf"
    pdf_buffer = io.BytesIO()
    images[0].save(
        pdf_buffer, 
        format="PDF", 
        all_save = True, 
        append_images=images[1:]
    )
    
    #  download Button - click on download
    st.download_button(
        "Download Now",
        data=pdf_buffer.getvalue(),
        file_name=filename,
        mime="application/pdf"
    )
