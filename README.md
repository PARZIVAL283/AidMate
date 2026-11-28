# 🚑 AidMate — AI-Powered First-Aid Guidance Assistant

<div align="center">

  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=25&pause=1000&color=00C9A7&center=true&vCenter=true&width=650&lines=AI-Powered+First-Aid+Guidance;Making+First-Aid+Information+Accessible;Built+with+Python+%26+Groq" alt="Typing animation" />

  **An intelligent web application that provides AI-generated general first-aid guidance for common emergency situations.**

  <br/>

  <a href="https://aidmate-n5flqvu6h5a2s3yanuoumj.streamlit.app/">
  <img src="https://img.shields.io/badge/Live_Demo-Try_AidMate-00A67E?style=for-the-badge&logo=streamlit&logoColor=white" />
</a>
  <a href="https://github.com/PARZIVAL283/AidMate">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" />
  </a>

  <br/><br/>

  ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
  ![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
  ![Groq](https://img.shields.io/badge/Groq-AI_Inference-F55036?style=flat-square)
  ![Status](https://img.shields.io/badge/Deployment-Live-success?style=flat-square)

</div>

---

## 📌 Project Overview

**AidMate** is an AI-powered first-aid guidance assistant developed to make general first-aid information more accessible through an interactive web application.

Users can describe an incident in natural language or select from a list of common emergency situations. AidMate processes the input using the Groq API and generates relevant first-aid guidance along with an urgency indicator.

The application focuses on providing an intuitive experience that helps users access general educational first-aid information quickly.

### 🎯 Problem Statement

During unexpected injuries or emergency situations, people may struggle to find relevant first-aid information quickly. Existing information can be scattered across different sources and may not always be easy to understand.

AidMate explores how AI-powered natural language interaction can make general first-aid information easier to access through a simple web interface.

### 💡 Proposed Solution

AidMate provides a conversational approach to accessing first-aid information:

- Accepts user-described emergency situations.
- Offers predefined common first-aid scenarios.
- Uses an AI model through Groq to generate relevant guidance.
- Displays urgency indicators to distinguish emergency, urgent, and general responses.
- Provides a simple and accessible interface through Streamlit.

---

## 🎬 Application Demo

<div align="center">

  <!-- Add your recorded application GIF here -->
  <img src="assets/aidmate-demo.gif" width="850" alt="AidMate application demonstration" />

  *A quick demonstration of the AidMate user experience.*

</div>

> **Note:** Add your recorded GIF at `assets/aidmate-demo.gif`. Until then, you can replace this section with application screenshots.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 AI-Powered Guidance | Generates contextual first-aid information using Groq |
| 📝 Natural Language Input | Allows users to describe an incident in their own words |
| 🩹 Common Emergency Scenarios | Includes cuts, burns, choking, fainting, allergies, and more |
| 🚨 Urgency Indicators | Categorizes responses into emergency, urgent, and general guidance |
| ⚡ Fast AI Inference | Uses Groq-powered model inference |
| 🖥️ Interactive Interface | Built with Streamlit for a straightforward user experience |
| ☁️ Cloud Deployment | Accessible through Streamlit Community Cloud |

---

## 🧠 How It Works

<div align="center">

  ```mermaid
  flowchart TD
      A["User Input"] --> B["Streamlit Interface"]
      B --> C["AI Utility Layer"]
      C --> D["Groq API"]
      D --> E["AI-Generated Guidance"]
      E --> F["Urgency Identification"]
      F --> G["Display Results"]
  ```

</div>

### Workflow Explanation

1. **User Input:** The user describes an incident or selects a predefined situation.
2. **Input Processing:** Streamlit collects and forwards the input to the AI utility module.
3. **AI Inference:** The Groq API processes the request and generates relevant first-aid information.
4. **Urgency Identification:** The application identifies the urgency category from the generated response.
5. **Result Presentation:** The application displays the guidance and corresponding urgency indicator.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Frontend and web application framework |
| Groq API | AI-powered inference and response generation |
| Python-dotenv | Environment variable management |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Application deployment |

---

## 📂 Project Structure

```text
AidMate/
│
├── app.py                  # Main Streamlit application
│
├── utils/
│   ├── __init__.py
│   └── ai.py               # AI integration and response generation
│
├── assets/
│   └── aidmate-demo.gif    # Application demonstration
│
├── requirements.txt        # Project dependencies
├── .gitignore              # Git ignored files
├── .env                    # Local environment variables
└── README.md               # Project documentation
```

---

## ⚙️ Installation and Setup

Follow these steps to run AidMate locally.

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

Activate the environment:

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

### 5. Configure environment variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/keys).

### 6. Run the application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 🔐 Environment Configuration

AidMate uses an API key to communicate with the Groq service.

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key for Groq API access |

**Security considerations:**

- Never commit `.env` files to GitHub.
- Keep API credentials private.
- Configure cloud deployment secrets through Streamlit Community Cloud.
- Ensure `.env` is included in `.gitignore`.

---

## ☁️ Deployment

AidMate is deployed using **Streamlit Community Cloud**.

Deployment configuration:

- **Live Application:** https://aidmate-n5flqvu6h5a2s3yanuoumj.streamlit.app/
- **Repository:** https://github.com/PARZIVAL283/AidMate
- **Platform:** Streamlit Community Cloud
- **AI Provider:** Groq

For your own deployment, connect your GitHub repository to Streamlit Community Cloud and configure the `GROQ_API_KEY` secret.

---

## 🔮 Future Enhancements

- [ ] Multilingual first-aid guidance.
- [ ] Voice-based incident descriptions.
- [ ] Improved emergency intent classification.
- [ ] Integration with verified first-aid reference materials.
- [ ] Expanded first-aid scenario coverage.
- [ ] Enhanced accessibility and mobile responsiveness.
- [ ] More robust safety validation and response evaluation.

---

## ⚠️ Medical Disclaimer

AidMate is an educational prototype and is not a substitute for professional medical advice, diagnosis, or treatment.

The generated information is not clinically validated and should not be relied upon as the sole source of emergency instructions.

**In a life-threatening emergency, contact your local emergency services immediately.** Never delay professional medical care to use this application. Always follow qualified medical professionals and official emergency-dispatcher instructions.

---

## 👨‍💻 Author

<div align="center">

  <h2>Sourodip Das Gupta</h2>

  **Computer Science & Engineering Student**  
  AI & Machine Learning Enthusiast

  <br/>

  <a href="https://github.com/PARZIVAL283">
    <img src="https://img.shields.io/badge/GitHub-PARZIVAL283-181717?style=for-the-badge&logo=github&logoColor=white" />
  </a>

  <a href="https://www.linkedin.com/in/sourodip-das-gupta-3b97a62a6/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>

  <a href="mailto:sourodipdasgupta283@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail&logoColor=white" />
  </a>

</div>

---

<div align="center">

  **If you find this project interesting, consider giving it a ⭐!**

  *Building technology with purpose.*

</div>
