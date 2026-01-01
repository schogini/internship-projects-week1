Excellent 👍
Below are **clean, copy-paste ready `README.md` files for each lab**, written in a **teachable, intern-friendly, portfolio-ready style**.

You can drop each one directly into its respective repo.

---

# 📘 Lab 0 — Streamlit Hello World (uv)

## 🎯 Goal

Learn how a **Python script becomes a web app** using Streamlit, and how to run it using **uv**.

---

## 🧠 What you learn

* What Streamlit is and why it’s useful
* How Streamlit reruns your script automatically
* Running Streamlit apps using `uv`

---

## 📂 Files

```
app.py
pyproject.toml
.gitignore
```

---

## ▶️ Run the app

```bash
uv venv
uv pip install streamlit
uv run streamlit run app.py
```

---

## 🧩 Key concepts

* Streamlit executes your script **top to bottom**
* Widgets automatically preserve state
* No HTML, CSS, or JavaScript required

---

## ✅ Outcome

You now have your **first Streamlit web app** running locally.

---

## 🚀 Next

In Lab 1, we’ll turn inputs and outputs into a **chat interface**.

---

# 📘 Lab 1 — Echo Chat (Mock Chatbot)

## 🎯 Goal

Build a **chat-style UI** using Streamlit — without any AI.

---

## 🧠 What you learn

* `st.chat_input` and `st.chat_message`
* How to store memory using `st.session_state`
* How reruns work in chat apps

---

## 📂 Files

```
app.py
pyproject.toml
.gitignore
```

---

## ▶️ Run the app

```bash
uv venv
uv pip install streamlit
uv run streamlit run app.py
```

---

## 🧩 How it works

* Messages are stored in `st.session_state`
* Each rerun redraws the full chat history
* The assistant simply echoes what the user says

---

## 💡 Exercises

* Add timestamps to each message
* Add a “Clear Chat” button
* Change the echo logic (reverse text, count words, etc.)

---

## ✅ Outcome

You’ve built the **UI foundation of ChatGPT** — without AI.

---

## 🚀 Next

In Lab 2, we’ll connect a **real AI (Gemini)**.

---

# 📘 Lab 2 — Gemini Joke Bot (AI Chatbot)

## 🎯 Goal

Connect Streamlit to the **Gemini API** and create a real AI chatbot.

---

## 🧠 What you learn

* Calling an external AI API
* Using `st.secrets` for secure keys
* Basic prompt engineering
* AI + UI integration

---

## 📂 Files

```
app.py
requirements.txt
.gitignore
```

---

## 🔑 Setup secrets

Create this file (do NOT commit it):

```
.streamlit/secrets.toml
```

```toml
GEMINI_API_KEY="your_api_key_here"
```

---

## ▶️ Run the app

```bash
uv venv
uv pip install -r requirements.txt
uv run streamlit run app.py
```

---

## 🧩 How it works

* User input → Gemini API
* Prompt forces **helpful answer + joke**
* Response is rendered in chat UI

---

## ⚠️ Best practices

* Never hardcode API keys
* Never commit secrets
* Use `st.secrets` for cloud + local

---

## ✅ Outcome

You’ve built a **real AI chatbot** using Streamlit.

---

## 🚀 Next

In Lab 3, we deploy it **publicly**.

---

# 📘 Lab 3 — Deploy to Streamlit Community Cloud

## 🎯 Goal

Make your Streamlit app **live on the internet**.

---

## 🧠 What you learn

* GitHub → Streamlit Cloud workflow
* Using `requirements.txt`
* Cloud secrets management
* Debugging deployment issues

---

## 📂 Files

```
app.py
requirements.txt
.gitignore
```

---

## ▶️ Deployment steps

1. Push this repo to GitHub
2. Go to **Streamlit Community Cloud**
3. Click **New App**
4. Select repo, branch, and `app.py`
5. Deploy 🚀

---

## 🔐 Practice secrets

Add in Streamlit Cloud → **Settings → Secrets**

```toml
DEMO_SECRET="hello-from-cloud"
```

---

## 🧩 Common mistakes

* Missing dependencies
* Wrong file path
* Secrets not added

---

## ✅ Outcome

You now have a **public portfolio app**.

---

## 🚀 Next

In Lab 4, we’ll control **AI behavior using UI + prompts**.

---

# 📘 Lab 4 — Gemini Style Selector (Normal / Jovial / Poetic)

## 🎯 Goal

Learn **prompt engineering** using UI controls while calling a real AI.

---

## 🧠 What you learn

* `st.sidebar` layout
* `st.radio` selection
* Dynamic system prompts
* Style-controlled AI responses

---

## 📂 Files

```
app.py
.gitignore
```

---

## 🔑 Required secret

```
.streamlit/secrets.toml
```

```toml
GEMINI_API_KEY="your_api_key_here"
```

---

## ▶️ Run the app

```bash
uv venv
uv pip install streamlit google-genai
uv run streamlit run app.py
```

---

## 🎭 Styles explained

* **Normal** → concise, professional answer
* **Jovial** → helpful + light humor
* **Poetic** → accurate but expressive language

Each style uses a **different system prompt**.

---

## 🧠 Key insight (very important)

> The same model behaves differently **only because the prompt changes**.

This is the core idea behind:

* ChatGPT personalities
* AI agents
* AI products

---

## 💡 Exercises

* Add “Teacher” or “Pirate” style
* Add a verbosity slider
* Log prompts and responses

---

## ✅ Final Outcome

You can now:

* Build Streamlit apps
* Create chat UIs
* Integrate real AI
* Control AI behavior
* Deploy to the cloud

🎉 **You are officially Streamlit Zero → Hero** 🎉

---


