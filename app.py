## Invoice extractor using Google Gemini API

from dotenv import load_dotenv
load_dotenv()


import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## fn to load Gemini pro vision and get response
def get_gemini_response(input,image,prompt):
    #load the Gemini Pro Vision model
    model = genai.GenerativeModel("gemini-3-flash-preview")
    response = model.generate_content([input, image[0], prompt])
    return response.text


def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                "mime_type": uploaded_file.type,
                "data": bytes_data
            }
        ]

        return image_parts
    else:
        raise FileNotFoundError("No file uploaded. Please upload an image file.")
    

#iitialize our streamlit app

st.set_page_config(page_title="Invoice Extractor", page_icon=":invoice:", layout="wide")
st.header("Invoice Extractor using Google Gemini Pro Vision")
input = st.text_input("Input prompt :", key="input")
uploaded_file = st.file_uploader("Upload an image file", type=["jpg", "jpeg", "png"])
image= "" 
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image,caption="Uploaded Image", use_column_width=True)

submit = st.button("Tell me about the invoice")

input_prompt = """
You are an expert in unerstanding and extracting information from invoices.
You have to receive an image of an invoice and a prompt from the user. 
You have to understand the invoice and extract the relevant information based on the user prompt.
You have to return the extracted information in a structured format.

"""

if submit:
    image_data = input_image_setup(uploaded_file)
    response = get_gemini_response(input_prompt,image_data,input)
    st.subheader("Extracted Information:")
    st.write(response)