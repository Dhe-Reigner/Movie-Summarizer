# movie_summarizer_with_trailer.py

import streamlit as st
from streamlit_chat import message
#from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate
)
from dotenv import load_dotenv
from youtubesearchpython import VideosSearch
import os

# Load env variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")


# Function to summarize movie
def generate_movie_summary(movie_title, api_key):
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        google_api_key=api_key
    )

    system_prompt = SystemMessagePromptTemplate.from_template("You are an intelligent movie summarizer")
    human_prompt = HumanMessagePromptTemplate.from_template("Generate information about {movie_title}")
    chat_prompt = ChatPromptTemplate.from_messages([system_prompt, human_prompt])
    messages = chat_prompt.format_prompt(movie_title=movie_title).to_messages()
    response = llm.invoke(messages)
    
    return response.content

# Function to get YouTube trailer link
def fetch_youtube_trailer(movie_title):
    search_query = f"{movie_title} official trailer"
    videos_search = VideosSearch(search_query, limit=1)
    result = videos_search.result()
    if result and result["result"]:
        video_url = result["result"][0]["link"]
        return video_url
    return None

# Main Streamlit app
def main():
    st.set_page_config(page_title='Movie Summarizer & Trailer')
    st.header("🎬 Movie Summarizer with Trailer")
    st.subheader("Get a movie summary and watch its trailer instantly!")

    movie_title = st.text_input("Enter Movie Title:", key="movie_input")

    if st.button("Summarize & Show Trailer"):
        if movie_title:
            with st.spinner("Generating summary and fetching trailer..."):
                summary = generate_movie_summary(movie_title, api_key)
                trailer_url = fetch_youtube_trailer(movie_title)

                st.success("✅ Done!")
                st.markdown("### 📝 Movie Summary")
                st.write(summary)
                message(summary, is_user=False)

                if trailer_url:
                    st.markdown("### 🎞️ Watch Trailer")
                    st.video(trailer_url)
                else:
                    st.warning("Could not find a trailer on YouTube.")
        else:
            st.warning("Please enter a movie title.")

    # with st.sidebar:
    #     st.markdown("📁 Optional PDF Upload (future feature)")
    #     st.file_uploader("Upload files", type="pdf")

if __name__ == "__main__":
    main()
