import streamlit as st
from transformers import pipeline

# Load the text generation pipeline
generator = pipeline('text-generation', model='gpt2')

st.title('AI Blog Writer')

# Get user input
topic = st.text_input('Enter a blog topic:')
max_length = st.slider('Select max length of the blog post:', 100, 1000, 250)

# Generate the blog post
if st.button('Generate Blog Post'):
    if topic:
        with st.spinner('Generating blog post...'):
            # Generate text
            response = generator(topic, max_length=max_length, num_return_sequences=1)
            blog_post = response[0]['generated_text']
            
            # Display the generated blog post
            st.subheader('Generated Blog Post:')
            st.write(blog_post)
    else:
        st.warning('Please enter a blog topic.')
