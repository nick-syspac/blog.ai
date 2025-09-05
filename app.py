import streamlit as st
import openai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set the OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("AI Blog Writer")

# Get user input
topic = st.text_input("Enter a blog topic:")
identity = st.text_input(
    "Who do you want to be? (e.g., a seasoned data scientist, a curious historian)"
)
max_length = st.slider("Select max length of the blog post:", 100, 5000, 250)

# Generate the blog post
if st.button("Generate Blog Post"):
    if topic and identity:
        with st.spinner("Generating blog post..."):
            try:
                # Create a more descriptive prompt
                messages = [
                    {"role": "system", "content": f"You are {identity}."},
                    {
                        "role": "user",
                        "content": f"Write a blog post on the topic of '{topic}'.",
                    },
                ]

                # Generate text using OpenAI API
                client = openai.OpenAI()
                response = client.chat.completions.create(
                    model="gpt-4", messages=messages, max_tokens=max_length
                )
                blog_post = response.choices[0].message.content.strip()

                # Display the generated blog post
                st.subheader("Generated Blog Post:")
                st.write(blog_post)
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a blog topic and an identity.")
