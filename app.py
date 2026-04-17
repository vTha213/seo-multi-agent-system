import streamlit as st
from dotenv import load_dotenv
from litellm import completion
import os

load_dotenv()

MODEL = "groq/llama-3.1-8b-instant"
memory_store = []

def keyword_tool(topic):
    return f"Top keywords for {topic}: AI tools, automation, future tech"

def title_tool(topic):
    return f"Top 10 Secrets About {topic}"

def meta_tool(topic):
    return f"This blog explains everything about {topic} in simple terms."

def outline_tool(topic):
    return f"Intro → Benefits → Use cases → Future of {topic}"

def competitor_tool(topic):
    return f"Competitors are focusing on SEO + AI content for {topic}"

def audience_tool(topic):
    return f"Target audience: beginners, developers, business owners"

def readability_tool(text):
    return "Content is easy to read and engaging"

def slug_tool(topic):
    return topic.lower().replace(" ", "-")

def social_post_tool(topic):
    return {
        "facebook": f"🚀 Discover {topic}! Learn how it is changing the future.",
        "twitter": f"{topic} is the future 🔥 #AI #Tech",
        "linkedin": f"Professional insight on {topic} and its business impact."
    }

def reel_script_tool(topic):
    return f"""
🎬 Reel Script:

Hook: "Did you know about {topic}?"
Content: Explain 1 key benefit in simple words
CTA: "Follow for more AI insights!"
"""

def video_idea_tool(topic):
    return f"Top 5 things about {topic} explained in 60 seconds"

def youtube_link_tool(topic):
    return f"https://www.youtube.com/results?search_query={topic.replace(' ', '+')}"

def research_agent(topic):
    response = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are an SEO research expert."},
            {"role": "user", "content": f"Give research about {topic}"}
        ]
    )
    result = response["choices"][0]["message"]["content"]
    memory_store.append({"topic": topic, "research": result})
    return result

def strategy_agent(topic):
    return {
        "keywords": keyword_tool(topic),
        "audience": audience_tool(topic),
        "competitor": competitor_tool(topic)
    }

def writer_agent(topic, research):
    response = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a blog writer."},
            {"role": "user", "content": f"Write a blog using:\n{research}"}
        ]
    )
    return response["choices"][0]["message"]["content"]

def seo_agent(topic, blog):
    return {
        "title": title_tool(topic),
        "meta": meta_tool(topic),
        "slug": slug_tool(topic),
        "readability": readability_tool(blog)
    }

def social_agent(topic):
    return {
        "posts": social_post_tool(topic),
        "reel_script": reel_script_tool(topic),
        "video_idea": video_idea_tool(topic),
        "youtube_link": youtube_link_tool(topic)
    }

def crew(topic):
    research = research_agent(topic)
    strategy = strategy_agent(topic)
    blog = writer_agent(topic, research)
    seo = seo_agent(topic, blog)
    social = social_agent(topic)
    return {
        "strategy": strategy,
        "blog": blog,
        "seo": seo,
        "social": social,
        "memory": memory_store
    }

st.title("SEO Multi-Agent Marketing System")

topic = st.text_input("Enter topic", "AI in Digital Marketing")

if st.button("Generate"):
    result = crew(topic)

    st.subheader("Strategy")
    st.write(result["strategy"])

    st.subheader("Blog")
    st.write(result["blog"])

    st.subheader("SEO")
    st.write(result["seo"])

    st.subheader("Social Posts")
    st.write(result["social"]["posts"])

    st.subheader("Reel Script")
    st.text(result["social"]["reel_script"])

    st.subheader("Video Idea")
    st.write(result["social"]["video_idea"])

    st.subheader("YouTube Link")
    st.write(result["social"]["youtube_link"])

    st.subheader("Memory")
    st.write(result["memory"])