import streamlit as st
import requests
from PIL import Image

st.title(" Displaying Class and Marketing Caption")
st.header("Upload an image to see the top 5 predictions and a marketing caption.")

# Backend API URL
backend_url = 'http://127.0.0.1:8000/detect/'

# Upload image widget
uploaded_image = st.file_uploader("Upload an image file", type=['jpg', 'jpeg', 'png'])

if uploaded_image is not None:
    preview = Image.open(uploaded_image)
    st.image(preview, caption="Preview of Uploaded Image", use_container_width=True)

    img_data = uploaded_image.getvalue()
    #  Field name must match FastAPI endpoint parameter: "uploaded_file"
    payload = {'uploaded_file': ('upload.jpg', img_data, 'multipart/form-data')}

    try:
        api_response = requests.post(backend_url, files=payload)

        if api_response.status_code == 200:
            parsed_result = api_response.json()

            st.subheader(" Top 5 Predicted Categories")
            predictions = parsed_result.get('predicted_classes', {})
            if predictions:
                for prediction, score in predictions.items():
                    st.markdown(f"- **{prediction.title()}**: {score:.2%}")
            else:
                st.warning(" No predictions found.")

            st.subheader(" Marketing Caption")
            st.markdown(f"> {parsed_result.get('marketing_caption', 'No caption returned')}")



        else:
            st.error(f" API call failed with status code {api_response.status_code}")
            st.write(" Raw response:", api_response.text)

    except Exception as e:
        st.error(f" An error occurred: {e}")
