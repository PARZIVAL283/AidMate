# 🚑 AidMate — AI Emergency First-Aid Guide

<div align="center">

  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=28&pause=1000&color=00C9A7&center=true&vCenter=true&width=600&lines=Your+AI-Powered+First-Aid+Companion;Understand+Emergencies+Better;Get+Instant+First-Aid+Guidance" alt="Typing SVG" />

  **An AI-powered first-aid guidance assistant built with Python, Streamlit, and Groq.**

  <p>
    <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" />
    <img src="https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit&logoColor=white" />
    <img src="https://img.shields.io/badge/AI-Groq-orange" />
    <img src="https://img.shields.io/badge/Status-Deployed-success" />
    <img src="https://img.shields.io/badge/License-MIT-green" />
  </p>

  **[Live Demo](https://ai-resume-screening-n5flqvu6h5a2s3yanuoumj.streamlit.app/) · [Report Bug](https://github.com/PARZIVAL283/AidMate/issues) · [Request Feature](https://github.com/PARZIVAL283/AidMate/issues)**

</div>

---

## 🎬 See AidMate in Action

<div align="center">

  <!-- Replace this path with your actual demo GIF -->
  <img src="assets/aidmate-demo.gif" width="850" alt="AidMate application demo" />

  *AidMate — From describing a situation to receiving AI-generated first-aid guidance.*

</div>

---

## 💡 About the Project

**AidMate** is an AI-powered first-aid guidance assistant designed to provide accessible, general educational information about common emergency situations.

Users can describe an incident or select a common situation, and AidMate uses the Groq API to generate relevant first-aid guidance with urgency indicators.

The goal is simple: make general first-aid information easier to access through an intuitive AI-powered interface.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 AI-Powered Guidance | Generates first-aid information using Groq |
| 🚨 Urgency Indicators | Displays emergency, urgent, or general guidance labels |
| 🩹 Common Situations | Supports common scenarios such as cuts, burns, choking, and fainting |
| 💬 Interactive Interface | Simple and user-friendly Streamlit interface |
| ⚡ Fast Responses | Uses Groq-powered AI inference |
| ☁️ Cloud Deployment | Deployed using Streamlit Community Cloud |

## 🛠️ Tech Stack

<div align="center">

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Groq API | AI-powered response generation |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control and hosting |
| Streamlit Community Cloud | Deployment |

</div>

## 🏗️ Project Architecture

```text
                 ┌──────────────────────┐
                 │       User           │
                 │ Describes Situation  │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   Streamlit UI       │
                 │       app.py         │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   AI Utility Layer   │
                 │     utils/ai.py      │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │      Groq API        │
                 │   AI Processing      │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Generated Guidance   │
                 │ + Urgency Indicator  │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    User Interface    │
                 └──────────────────────┘
```

## 📂 Project Structure

```text
AidMate/
│
├── app.py
│
├── utils/
│   ├── __init__.py
│   └── ai.py
│
├── assets/
│   └── aidmate-demo.gif
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/PARZIVAL283/AidMate.git
```

### 2. Navigate to the project directory

```bash
cd AidMate
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 6. Run the application

```bash
streamlit run app.py
```

Your application will be available at:

```text
http://localhost:8501
```

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used to access Groq |

**Important:** Never upload your `.env` file or expose your API key publicly. For cloud deployment, configure secrets through Streamlit Community Cloud.

## 🌐 Deployment

AidMate is deployed using **Streamlit Community Cloud**.

To deploy your own version:

1. Fork this repository.
2. Connect your GitHub account to Streamlit Community Cloud.
3. Select the repository and `app.py`.
4. Add `GROQ_API_KEY` under the app's Secrets settings.
5. Deploy!

## 🔮 Future Improvements

- [ ] Multilingual first-aid guidance.
- [ ] Voice-based emergency descriptions.
- [ ] Improved emergency intent detection.
- [ ] More comprehensive first-aid scenarios.
- [ ] Integration with verified first-aid reference materials.
- [ ] Improved accessibility and mobile experience.

## ⚠️ Medical Disclaimer

AidMate is an educational prototype. It does not provide medical diagnosis, professional treatment, or clinically validated emergency instructions.

**In a life-threatening emergency, contact your local emergency services immediately.** Never delay professional medical care to use this application. Always follow qualified medical professionals and official emergency-dispatcher instructions.

## 👨‍💻 Author

<div align="center">

  <h3>Sourodip Das Gupta</h3>

  **CSE Student | AI & Machine Learning Enthusiast**

  <a href="https://github.com/PARZIVAL283">
    <img src="https://img.shields.io/badge/GitHub-PARZIVAL283-181717?style=for-the-badge&logo=github" />
  </a>

  <a href="https://www.linkedin.com/in/sourodip-das-gupta-3b97a62a6/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" />
  </a>

  <a href="mailto:sourodipdasgupta283@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail&logoColor=white" />
  </a>

</div>

---

<div align="center">

  ⭐ **If you find AidMate interesting, consider giving this repository a star!**

  *Built with curiosity, code, and a mission to make first-aid information more accessible.*

</div>
