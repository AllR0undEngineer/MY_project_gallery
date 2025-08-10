import streamlit as st
import os 

st.set_page_config(page_title="📘 My Blog Page", layout="wide")
st.title("📖 My Technical Blogs")

st.markdown("Welcome to my blog space! Each post here captures my journey and experiments with AI, DevOps, ML, Docker, and more. Click 'Read on LinkedIn' to explore the full post.")
file_pathl=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","linux.png"))
file_pathd=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","docker.png"))
file_pathg=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","Gui.png"))
file_patho=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","optimizers.png"))
file_pathi=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","initializers.png"))
file_patht1=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","activation.png"))
file_patht2=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","imputation.png"))
file_patht3=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","onehot.png"))
file_patht4=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","finetune.png"))
file_pathlt=os.path.abspath(os.path.join(os.path.dirname(__file__), "..","linuxicon.png"))


# Sample placeholder blogs
blogs = [
    {
        "image_url":file_pathl,  # 👉 Replace with blog image URL
        "title": "🐧 Why Do Tech Giants Choose Linux? Here's the Real Deal. 💡",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_internship2025-linuxworld-vimaldaga-activity-7355801753595858946-sqT6?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"  # 👉 Replace with actual LinkedIn blog link
    },
    {
        "image_url": file_pathd,
        "title": "🐳 Why Do Companies Like Spotify, Uber & PayPal Use Docker?",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_internship2025-linuxworld-vimaldaga-activity-7359966906843385856-KcOv?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },
    {
        "image_url": file_pathg,
        "title": "🐧 5 Common Linux GUI Apps — But with a Terminal Twist! ⚙️💻",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_internship2025-linuxworld-vimaldaga-activity-7355820627322171392-r5_h?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },
     {
        "image_url": file_patho,
        "title": "Optimizers are the engines that push your neural network to learn. From SGD to Adam — each has its own magic. Know when to use what!⚙️💻",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_internship2025-linuxworld-vimaldaga-activity-7359433230560776192-0MY8?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },
    {
        "image_url": file_pathi,
        "title": "Ever wondered why your neural network learns too slow or not at all? The problem might be in the starting point — the weights! Discover the world of weight initializers and how to choose the right one.⚙️💻",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_internship2025-linuxworld-vimaldaga-activity-7359270173087862784-jsDE?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },
    {
        "image_url": file_patht1,
        "title": "🚀 Deep Dive into CNN Magic 🎯",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_internship2025-linuxworld-vimaldaga-activity-7360369347992719360-YI80?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },
    {
        "image_url": file_patht2,
        "title": "🚀 Fine-Tuning GPT-2 on DevOps Data",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_datascience-machinelearning-datacleaning-activity-7360360764915769347-d4Lk?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },
    {
        "image_url": file_patht3,
        "title": "🚀 Hands-on with One-Hot Encoding & Linear Regression",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_internship2025-linuxworld-vimaldaga-activity-7360365570833174528-uDdi?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },
    {
        "image_url": file_patht4,
        "title": "📊 Mastering Categorical Data Imputation",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_ai-ml-deeplearning-activity-7360365572070494208-Mb02?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    },{
        "image_url": file_pathlt,
        "title": "🎯 Linux Customization Edition I explored something fun and creative — changing the icons of Linux applications! 🎨✨",
        "link": "https://www.linkedin.com/posts/priyanshchandwani_linux-customization-linuxdesktop-activity-7360369356725260288-mh33?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEYzEOEBWkCQD8J10ej1HZ2SI53JMOxi-RA"
    }
]

# Display blog cards in rows of 3
for i in range(0, len(blogs), 3):
    cols = st.columns(3)
    for idx, blog in enumerate(blogs[i:i+3]):
        with cols[idx]:
            st.image(blog["image_url"], use_column_width=True)
            st.markdown(f"### {blog['title']}")
            # st.markdown(f"{blog['description']}")
            if blog["link"]:
                st.link_button("🔗 Read on LinkedIn", blog["link"])
            st.markdown("---")
