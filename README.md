
<!-- Animated Header -->
<div align="center">

  <img width="100%"
       src="https://capsule-render.vercel.app/api?type=waving&color=0:064E3B,50:047857,100:00C9A7&height=230&section=header&text=AidMate&fontSize=65&fontColor=ffffff&fontAlignY=38&desc=AI-Powered%20First-Aid%20Guidance%20Assistant&descSize=18&descAlignY=60&animation=fadeIn"
       alt="AidMate Animated Header"/>

  <p align="center">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2800&pause=900&color=00C9A7&center=true&vCenter=true&width=700&lines=AI-Powered+First-Aid+Guidance;Making+First-Aid+Information+Accessible;Powered+by+Python+%26+Groq;Built+with+Streamlit" alt="Typing animation"/>
  </p>

  <p>
    <a href="https://aidmate-n5flqvu6h5a2s3yanuoumj.streamlit.app/">
      <img src="https://img.shields.io/badge/🚀_LIVE_DEMO-00A67E?style=for-the-badge&logo=streamlit&logoColor=white"/>
    </a>
    <a href="https://github.com/PARZIVAL283/AidMate">
      <img src="https://img.shields.io/badge/⭐_SOURCE_CODE-181717?style=for-the-badge&logo=github&logoColor=white"/>
    </a>
  </p>

</div>

---

<!-- ===================================================== -->
<!--                    AIDMATE README                     -->
<!-- ===================================================== -->

<div align="center">

  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=28&pause=1000&color=00C9A7&center=true&vCenter=true&width=750&lines=AidMate+-+AI-Powered+First-Aid+Assistant;Making+First-Aid+Information+Accessible;Built+with+Python+%26+Groq" alt="AidMate Typing Animation"/>

  <h3>🚑 AI-Powered First-Aid Guidance Assistant</h3>

  <p>
    An interactive AI-powered web application designed to make general first-aid information more accessible through natural language interaction.
  </p>

  <br/>

  <a href="https://aidmate-n5flqvu6h5a2s3yanuoumj.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Try%20AidMate-00A67E?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo"/>
  </a>

  <a href="https://github.com/PARZIVAL283/AidMate">
    <img src="https://img.shields.io/badge/Source%20Code-GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repository"/>
  </a>

  <br/><br/>

  ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
  ![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
  ![Groq](https://img.shields.io/badge/Groq-AI%20Inference-F55036?style=flat-square)
  ![Deployment](https://img.shields.io/badge/Deployment-Streamlit%20Cloud-success?style=flat-square)

</div>

---

## 📌 Project Overview

**AidMate** is an AI-powered first-aid guidance assistant developed to make general first-aid information easier to access through an interactive web application.

Users can describe an incident in natural language or select from predefined common emergency scenarios. The application uses the Groq API to generate contextual first-aid information and presents an urgency indicator alongside the response.

The project explores how Large Language Model (LLM) integration and conversational interfaces can improve access to general first-aid educational information.

### 🎯 Problem Statement

During unexpected injuries or emergency situations, people may struggle to quickly find relevant and understandable first-aid information.

Information is often scattered across different sources, making it difficult for users to identify relevant educational guidance in a stressful situation.

### 💡 Proposed Solution

AidMate provides a simple AI-powered interface that allows users to:

- Describe an incident using natural language.
- Select from predefined first-aid scenarios.
- Receive AI-generated contextual first-aid information.
- View an urgency indicator accompanying the generated response.
- Access the application through a web-based interface.

---

## ✨ Key Features

<table>
  <tr>
    <td width="50%">
      <h3>🤖 AI-Powered Guidance</h3>
      <p>Generates contextual first-aid information using the Groq API.</p>
    </td>
    <td width="50%">
      <h3>💬 Natural Language Input</h3>
      <p>Allows users to describe an incident in their own words.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>🩹 Predefined Scenarios</h3>
      <p>Provides access to common situations such as cuts, burns, choking, fainting, and allergies.</p>
    </td>
    <td width="50%">
      <h3>🚨 Urgency Indicators</h3>
      <p>Displays an urgency category alongside generated guidance.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>⚡ Fast AI Inference</h3>
      <p>Uses Groq-powered inference to generate AI responses.</p>
    </td>
    <td width="50%">
      <h3>☁️ Cloud Deployment</h3>
      <p>Accessible through Streamlit Community Cloud.</p>
    </td>
  </tr>
</table>

---

## 🎬 Application Demo

<div align="center">

  <img src="assets/aidmate-demo.gif" width="90%" alt="AidMate Application Demonstration"/>

  <p><i>Demonstration of the AidMate application workflow.</i></p>

</div>

> **Note:** Upload your actual demonstration GIF to `assets/aidmate-demo.gif`. If you haven't recorded one yet, temporarily remove the image element to avoid a broken image.

---

## 🧠 System Architecture

AidMate follows a straightforward application workflow connecting user input, the Streamlit interface, an AI utility layer, and the Groq API.

```mermaid
flowchart TD
    A["User Input"] --> B["Streamlit Interface"]
    B --> C["AI Utility Layer"]
    C --> D["Groq API"]
    D --> E["AI-Generated Guidance"]
    E --> F["Urgency Indicator"]
    F --> G["Display Results"]

    style A fill:#d1fae5,stroke:#059669,color:#064e3b
    style D fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    style G fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
```

### Workflow Explanation

| Step | Component | Responsibility |
|---|---|---|
| 01 | User Input | Collects the user's incident description or selected scenario |
| 02 | Streamlit Interface | Handles user interaction and application presentation |
| 03 | AI Utility Layer | Prepares the request and manages AI integration |
| 04 | Groq API | Processes the request and generates an AI response |
| 05 | Response Processing | Handles the generated response and urgency indicator |
| 06 | Result Display | Presents the generated guidance through the interface |

**Important:** The urgency indicator is an application-level indicator, not a clinically validated emergency assessment.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Groq API | AI inference and response generation |
| Python-dotenv | Local environment variable management |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Application deployment |

---

## 📂 Project Structure

```text
AidMate/
│
├── app.py
│   └── Main Streamlit application
│
├── utils/
│   ├── __init__.py
│   └── ai.py
│       └── AI integration and response generation
│
├── assets/
│   └── aidmate-demo.gif
│
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## ⚙️ Installation & Local Setup

Follow these steps to run AidMate on your local machine.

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

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/keys).

### 6. Launch the application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 🔐 Environment Variables & Security

AidMate uses an API key to communicate with the Groq service.

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used for Groq API access |

### Security Practices

- Never upload your `.env` file to GitHub.
- Keep API credentials private.
- Add `.env` and virtual environment directories to `.gitignore`.
- Use Streamlit Secrets for cloud deployment.
- Never expose API keys in application source code.

Example `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.py[cod]
.streamlit/secrets.toml
```

---

## ☁️ Deployment

AidMate is deployed using **Streamlit Community Cloud**.

| Deployment Detail | Information |
|---|---|
| Application | [Launch AidMate](https://aidmate-n5flqvu6h5a2s3yanuoumj.streamlit.app/) |
| Source Code | [GitHub Repository](https://github.com/PARZIVAL283/AidMate) |
| Hosting Platform | Streamlit Community Cloud |
| AI Provider | Groq |

For deployment, connect the GitHub repository to Streamlit Community Cloud and configure the `GROQ_API_KEY` under the application's Secrets settings.

---

## 🔮 Future Enhancements

Potential improvements for future versions include:

- [ ] Multilingual first-aid guidance.
- [ ] Voice-based incident descriptions.
- [ ] Improved emergency intent classification.
- [ ] Integration with verified first-aid reference materials.
- [ ] Expanded first-aid scenario coverage.
- [ ] Improved accessibility and mobile responsiveness.
- [ ] Systematic safety testing and response evaluation.
- [ ] Better handling of ambiguous or incomplete user descriptions.

---

## ⚠️ Medical Disclaimer

AidMate is an educational prototype designed to provide general AI-generated first-aid information. It is **not a substitute for professional medical advice, diagnosis, treatment, or emergency services**.

AI-generated responses may be incomplete, inaccurate, or inappropriate for a particular situation. The application has not been established as a clinically validated medical decision-support system.

- Do not rely on AidMate as the sole source of emergency instructions.
- Do not delay professional medical assistance to use this application.
- In a life-threatening emergency, contact local emergency services immediately.
- Follow qualified healthcare professionals and official emergency-dispatcher instructions.

---

## 👨‍💻 About the Developer

<div align="center">

  <h2>Sourodip Das Gupta</h2>

  **Computer Science & Engineering Student**

  Aspiring AI/ML Engineer | Python Developer

  Interested in building practical AI-powered applications using Machine Learning, APIs, and Large Language Models.

</div>

---

## 🤝 Connect With Me

<div align="center">

  <a href="https://github.com/PARZIVAL283">
    <img src="https://img.shields.io/badge/GitHub-PARZIVAL283-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/>
  </a>

  <a href="https://www.linkedin.com/in/sourodip-das-gupta-3b97a62a6/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
  </a>

  <a href="mailto:sourodipdasgupta283@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
  </a>

</div>

---

<div align="center">

  **⭐ If you find AidMate interesting, consider giving the repository a star!**

  <p><i>Building technology with purpose.</i></p>

</div>


<!-- Animated Footer -->
<div align="center">

  <h3>💚 Thanks for visiting AidMate!</h3>

  <p>
    <i>Making useful first-aid information more accessible through AI.</i>
  </p>

  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=17&duration=3000&pause=1000&color=00C9A7&center=true&vCenter=true&width=500&lines=Built+with+Python;Powered+by+Groq;Designed+with+Purpose" alt="Footer typing animation"/>

  <br/>

  <img width="100%"
       src="https://capsule-render.vercel.app/api?type=waving&color=0:00C9A7,50:047857,100:064E3B&height=120&section=footer"
       alt="AidMate Animated Footer"/>

</div>

