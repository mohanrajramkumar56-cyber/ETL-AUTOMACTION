import streamlit as st
import pandas as pd
import google.generativeai as genai

# Use API key from Streamlit secrets
genai.configure(api_key=st.secrets["gemini"]["api_key"])

st.set_page_config(page_title="ETL Code Generator with GPT", layout="wide")
st.title("\u2705 ETL Code Generator with GPT")

# Upload CSV or Excel file
uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file is not None:
    ext = uploaded_file.name.split(".")[-1].lower()
    try:
        if ext == "csv":
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
        st.write("### Data Preview")
        st.dataframe(df.head())

        columns = df.columns.tolist()
        st.write("### Detected Columns")
        st.write(columns)

        st.write("### Field Mapping")
        field_mapping = {}
        for col in columns:
            new_name = st.text_input(f"Map '{col}' to", value=col)
            field_mapping[col] = new_name

        dest_type = st.selectbox("Select destination type", ["File (CSV)", "Database"])
        dest_detail = st.text_input("Enter destination details", "output.csv or db_name")

        if st.button("Generate ETL Code"):
            prompt = f"""
You are an expert ETL developer. Generate Python ETL code based on the following information:

Source Columns: {columns}
Field Mapping: {field_mapping}
Destination Type: {dest_type}
Destination Details: {dest_detail}

The code should:
1. Read the uploaded file.
2. Apply the field mapping.
3. Save the data to the destination.

Provide the full Python code.
"""
            try:
                model = genai.GenerativeModel("gemini-1.5-flash-latest")
                response = model.generate_content(prompt)
                generated_code = response.text
                st.success("\u2705 ETL Code generated successfully!")
                st.code(generated_code, language="python")
                st.download_button("Download Code", data=generated_code, file_name="etl_script.py", mime="text/x-python")
            except Exception as e:
                st.error(f"Gemini API error: {e}")
    except Exception as e:
        st.error(f"Error reading file: {e}")
else:
    st.info("Please upload a file to begin.")
