import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from textblob import TextBlob
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import os

# ------------------ Sidebar API Key Input ------------------
st.sidebar.header("🔑 API Key Settings")
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

if not api_key:
    st.sidebar.warning("Please enter your Gemini API key to use AI-powered projects.")

# ----------------------- Tabbed Interface -----------------------
st.title("🧠 Gen-AI & ML Projects")

project_tabs = st.tabs([
    "Salary Prediction",
    "Views Prediction",
    "Sentiment Analyzer",
    "Legal Advisor (Gemini)",
    "Meme Generator",
    "Titanic Survival Prediction (DL)",
    "Wikipedia Q&A Chatbot"
])

# ------------------------ Project 1 ------------------------
with project_tabs[0]:
    st.header("📈 Salary Prediction based on Experience")
    try:
        file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "SalaryData.csv"))
        dataset = pd.read_csv(file_path)
        x = dataset[["YearsExperience"]]
        y = dataset[["Salary"]]
        model = LinearRegression().fit(x, y)

        years = st.number_input("Enter Years of Experience:", min_value=0.0, max_value=50.0, step=0.1)
        if st.button("Predict Salary"):
            result = model.predict([[years]])[0][0]
            st.success(f"Estimated Salary: ₹{result:.2f}")
    except Exception as e:
        st.error(f"Error: {e}")

# ------------------------ Project 2 ------------------------
with project_tabs[1]:
    st.header("📟 Views Prediction for Video Duration")
    try:
        file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "airfare.csv"))
        dataset = pd.read_csv(file_path)
        views = dataset[["views"]].values.reshape(-1, 1)
        duration = dataset[["Duration"]].values.reshape(-1, 1)
        model = LinearRegression().fit(duration, views)

        myduration = st.slider("Enter the duration of your video (in minutes):", 1, 60)
        if st.button("Predict Views"):
            prediction = model.predict([[myduration]])
            st.info(f"Estimated Views in First Week: {prediction[0][0]:.2f}")
    except Exception as e:
        st.error(f"Error: {e}")

# ------------------------ Project 3 ------------------------
with project_tabs[2]:
    st.header("💬 Sentiment Analysis")
    sentence = st.text_area("Enter a sentence to analyze:")
    if st.button("Analyze Sentiment"):
        blob = TextBlob(sentence)
        pol = blob.sentiment.polarity
        sub = blob.sentiment.subjectivity
        label = "Positive" if pol > 0 else "Negative" if pol < 0 else "Neutral"
        st.write(f"Polarity: {pol:.2f}, Subjectivity: {sub:.2f}")
        st.success(f"Sentiment: {label}")

# ------------------------ Project 4 ------------------------
with project_tabs[3]:
    st.header("⚖️ Legal Advisor (Gemini AI)")
    if st.button("Get Legal Advice"):
        if not api_key:
            st.error("Please enter your Gemini API key in the sidebar.")
        else:
            import google.generativeai as genai
            prompt = st.text_area("Describe your legal issue:")
            if prompt:
                try:
                    genai.configure(api_key=api_key)
                    model = genai.GenerativeModel('gemini-2.5-flash')
                    response = model.generate_content([
                        "Act like a legal adviser. Provide detailed steps to file a complaint, including legal steps and contacts in India.",
                        prompt
                    ])
                    st.write(response.text.strip())
                except Exception as e:
                    st.error(f"Error: {e}")

# ------------------------ Project 5 ------------------------
with project_tabs[4]:
    st.header("🖼️ Meme Generator (Gemini Pro)")
    template = st.text_input("Enter Meme Template Name:")
    context = st.text_area("Enter Context for Meme:")

    if st.button("Generate Meme Caption & Image Description"):
        if not api_key:
            st.error("Please enter your Gemini API key in the sidebar.")
        else:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-2.5-flash')

            prompt = f"""
            You are a meme creator. Given a template and context, output:
            1️⃣ Caption → short, witty, relatable, fits the template.
            2️⃣ Image Description → 1 paragraph, vivid, matches meme for AI generation.
            Template: {template}
            Context: {context}
            Respond in this format:
            Caption: <your caption here>
            Image Description: <your paragraph here>
            """
            result = model.generate_content(prompt).text.strip()

            try:
                caption_part = result.split("Image Description:")[0].replace("Caption:", "").strip()
                description_part = result.split("Image Description:")[1].strip()
            except:
                caption_part = result
                description_part = ""

            st.subheader("Generated Meme Caption")
            st.code(caption_part)

            st.subheader("Generated Image Description")
            st.code(description_part)

# ------------------------ Project 6 ------------------------
with project_tabs[5]:
    st.header("🚢 Titanic Survival Prediction using Deep Learning")
    try:
        file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "Titanic-Dataset.csv"))
        dataset = pd.read_csv(file_path)
        y = dataset['Survived']
        x_raw = dataset[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch']]

        def ageupdate(data):
            age, pclass = data
            if pd.isnull(age):
                return {1: 38, 2: 29, 3: 25}.get(pclass, 0)
            return age

        x_raw['Age'] = x_raw[['Age', 'Pclass']].apply(lambda row: ageupdate(row), axis=1)
        x_encoded = pd.get_dummies(x_raw, columns=['Pclass', 'Sex', 'SibSp', 'Parch'])
        x_train, x_test, y_train, y_test = train_test_split(x_encoded, y, test_size=0.2, random_state=42)
        scaler = StandardScaler()
        x_train_scaled = scaler.fit_transform(x_train)

        model = Sequential()
        model.add(Dense(32, activation='relu', input_shape=(x_train.shape[1],)))
        model.add(Dense(16, activation='relu'))
        model.add(Dense(1, activation='sigmoid'))
        model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        model.fit(x_train_scaled, y_train, epochs=10, batch_size=32, verbose=0)

        pclass = st.selectbox("Passenger Class", [1, 2, 3])
        sex = st.selectbox("Gender", ["male", "female"])
        age = st.slider("Age", 0, 80, 25)
        sibsp = st.selectbox("Number of Siblings/Spouses", list(range(0, 7)))
        parch = st.selectbox("Number of Parents/Children", list(range(0, 7)))

        if st.button("🔮 Predict Survival"):
            input_dict = {}
            for i in [1, 2, 3]:
                input_dict[f'Pclass_{i}'] = 1 if pclass == i else 0
            input_dict['Sex_female'] = 1 if sex == "female" else 0
            input_dict['Sex_male'] = 1 if sex == "male" else 0
            input_dict['Age'] = age
            for i in range(7):
                input_dict[f'SibSp_{i}'] = 1 if sibsp == i else 0
                input_dict[f'Parch_{i}'] = 1 if parch == i else 0
            for col in x_encoded.columns:
                if col not in input_dict:
                    input_dict[col] = 0
            x_input_df = pd.DataFrame([input_dict])[x_encoded.columns]
            x_input_scaled = scaler.transform(x_input_df)
            prediction = model.predict(x_input_scaled)[0][0]
            result = "🟢 Survived" if prediction > 0.5 else "🔴 Did Not Survive"
            st.success(f"Prediction: {result} (Probability: {prediction:.2f})")
    except Exception as e:
        st.error(f"❌ Error: {e}")

# ------------------------ Project 7 ------------------------
with project_tabs[6]:
    st.header("🌐 Wikipedia QnA Chatbot")
    import requests
    from bs4 import BeautifulSoup

    def scrape_wikipedia(topic):
        topic_formatted = topic.strip().replace(" ", "_")
        url = f"https://en.wikipedia.org/wiki/{topic_formatted}"
        response = requests.get(url)
        if response.status_code != 200:
            return None, f"Failed to retrieve page. HTTP Status Code: {response.status_code}"
        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.select("p")
        content = "\n".join([para.get_text() for para in paragraphs])
        if not content.strip():
            return None, "No readable content found."
        return content[:20000], None

    topic = st.text_input("🔍 Topic (e.g., Virat Kohli, Artificial Intelligence)")

    if st.button("Enter Topic"):
        if not topic.strip():
            st.warning("Please enter a topic.")
        else:
            with st.spinner("Scraping Wikipedia..."):
                content, error = scrape_wikipedia(topic)
                if error:
                    st.error(f"❌ {error}")
                else:
                    st.session_state["wiki_context"] = content
                    st.session_state["context_ready"] = True
                    st.session_state["topic"] = topic

    if "context_ready" in st.session_state and st.session_state["context_ready"]:
        st.subheader(f"💬 Ask a question about {st.session_state['topic']}")
        question = st.text_input("❓ Your Question")
        if st.button("Get Answer"):
            if not api_key:
                st.error("Please enter your Gemini API key in the sidebar.")
            else:
                import google.generativeai as genai
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel("gemini-2.5-flash")
                prompt = f"""
                Use the following Wikipedia content to answer the question:
                ===
                {st.session_state['wiki_context']}
                ===
                Question: {question}
                Answer:
                """
                try:
                    response = model.generate_content(prompt)
                    st.success("✅ Answer:")
                    st.write(response.text)
                except Exception as e:
                    st.error(f"Gemini API error: {e}")
