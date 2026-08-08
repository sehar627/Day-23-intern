import streamlit as st

from groq import Groq

from urllib.parse import quote

client = Groq(api_key="YOUR_API_KEY")  # Replace with your
#page configuration
st.set_page_config(
    page_title="AI Email Generator",
    page_icon="📩",
    layout="centered"
)

#title
st.title("AI Email Generator")

st.write("Generate professional emails effortlessly with the power of AI. Just provide a few details, and let the AI craft the perfect email for you!") 

email_type=st.selectbox("Select Email Type",["Formal Email","leave Request","Complaint Email","Thank You Email"])

topic=st.text_input("Enter the subject of your email",placeholder="e.g., Request for Meeting, Feedback on Project, etc.")

recipient_name=st.text_input("Enter the recipient's name",placeholder="e.g., John Doe")

recipient_email=st.text_input("Enter the recipient's email address",placeholder="e.g., john.doe@example.com")

generate_button=st.button("Generate Email")         


if generate_button:

    if not topic or not recipient_name or not recipient_email:
        st.warning("Please fill in all the required fields.")
        st.stop()


    #Prompt engineering

    if email_type=="Formal Email":

        prompt= f"""
            You are an AI email generator. Your task is to create a professional and formal email based on the following details:

            Recipient Name: {recipient_name}

            topic: {topic}

            recipient Email: {recipient_email}

            Return ONLY the email

            Formal Email:

            Subject:....

            Dear...

            Email content...


            Regards,
            Sender

"""

    elif email_type=="leave Request":

        prompt= f"""
            You are an AI email generator. Your task is to create a professional leave request email based on the following details:

            Recipient Name: {recipient_name}

            topic: {topic}

            recipient Email: {recipient_email}

            Return ONLY the email

            Leave Request Email:

            Subject:....

            Dear...

            Email content...


            Regards,
            Sender

        """
    elif email_type=="Complaint Email":
        
        prompt= f"""
            You are an AI email generator. Your task is to create a professional complaint email based on the following details:

            Recipient Name: {recipient_name}

            topic: {topic}

            recipient Email: {recipient_email}

            Return ONLY the email

            Complaint Email:

            Subject:....

            Dear...

            Email content...


            Regards,
            Sender

        """

    elif email_type=="Thank You Email":
        prompt= f"""
            You are an AI email generator. Your task is to create a professional thank you email based on the following details:

            Recipient Name: {recipient_name}

            topic: {topic}

            recipient Email: {recipient_email}

            Return ONLY the email

            Thank You Email:

            Subject:....

            Dear...

            Email content...


            Regards,
            Sender

        """

    with st.spinner("Generating your email..."):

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
        email_content=response.choices[0].message.content


    st.success("Email generated successfully!")

    mailto_link=(
        f"mailto:{quote(recipient_email)}"
        f"?subject={quote(topic)}"
        f"&body={quote(email_content)}"
    )

    st.link_button(
        "Open in Gmail",
        mailto_link,
        
    )