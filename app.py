import streamlit as st
import boto3
import json
import base64

st.set_page_config(page_title="EcoAgent Pro", page_icon="🌍")
st.title("🌍 EcoAgent: Agentic Sustainability")

bedrock = boto3.client(service_name='bedrock-runtime', region_name='us-east-1')

def ask_eco_agent(user_query, image_bytes=None, img_format=None):
    system_prompt = "You are an Agentic Eco-Assistant. Analyze the user's input to calculate carbon impact and provide actionable green advice."
    content = [{"text": f"{system_prompt}\n\nUser: {user_query}"}]
    if image_bytes:
        content.append({"image": {"format": img_format, "source": {"bytes": base64.b64encode(image_bytes).decode('utf-8')}}})

    body = json.dumps({"messages": [{"role": "user", "content": content}], "inferenceConfig": {"max_new_tokens": 1000}})
    response = bedrock.invoke_model(modelId='amazon.nova-lite-v1:0', body=body)
    return json.loads(response.get('body').read())['output']['message']['content'][0]['text']

uploaded_file = st.file_uploader("Upload product/waste photo", type=["jpg", "jpeg", "png"])
if uploaded_file:
    if st.button("Activate Agent"):
        res = ask_eco_agent("Analyze this and give me an action link for recycling.", uploaded_file.getvalue(), uploaded_file.type.split('/')[-1])
        st.subheader("Agent Decision:")
        st.write(res)
        st.success("Action Found: Searching for nearest facilities...")
        st.markdown("[Click here to find your nearest Recycling Center](https://www.google.com/maps/search/recycling+center+near+me)")
