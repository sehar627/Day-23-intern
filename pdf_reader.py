import streamlit as st

from pypdf import PdfReader

from groq import Groq


client=Groq(api_key="YOUR _API_KEY")

st.set_page_config(
    page_title="PDF Reader",
    page_icon="📄",
)

st.title("AI PDF Reader")
st.write("Upload a PDF file and let the AI extract and summarize its content for you!")

uploaded_file=st.file_uploader("Choose a PDF file", type="pdf")

analysis_type=st.selectbox("Select Analysis Type",["Summarize","Extract Key Points","Generate Questions","Explain like I'm 5 year old"])

#process the uploaded file

if uploaded_file is not None:

    pdf_reader=PdfReader(uploaded_file)

    file_content=""

    for page in pdf_reader.pages:

        text=page.extract_text()

        file_content+=text +"\n"


    if not file_content:

        st.warning("No readable text")
        st.stop()

    file_content=file_content[:15000]

    st.subheader("Document Preview")

    st.text_area(
        "Content",
        file_content[:2000],
        height=200
    )

    if st.button("Analyze Document"):

        if analysis_type=="Summarize":

            prompt=f"""
            Summarize the following document

            {file_content}

"""
        elif analysis_type=="Extract Key Points":

            prompt=f"""
        Read the document and provide the important key points as bullet
        {file_content}

    """

        elif analysis_type=="Generate Questions":

            prompt=f"""
Read the document and give me 5 MCQ questions in the following format

Question 1
a)
b)
c)
d)

Document: {file_content}
"""

        elif analysis_type=="Explain like I'm 5 year old":
            prompt=f"""
    Explain the document in a way how you will explain a 5 year old student
    """

        with st.spinner("Analysing your document..."):
        
                response=client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[
                        
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
        
                        temperature=0.7,
                        max_tokens=500,
                )
                result=response.choices[0].message.content

        st.success("Analysis is completed")

        st.subheader("AI output")

        st.text_area("Result",result,height=200)


        