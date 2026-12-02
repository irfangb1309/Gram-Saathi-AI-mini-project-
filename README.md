# Gram Saathi AI – Decision-Making Coach for Rural India

An engineering mini-project providing accessible, practical decision guidance for rural citizens across Agriculture, Education, Employment, Government Schemes, and Financial Awareness in **Kannada (ಕನ್ನಡ)** and **English**.

---

## 🏛️ Project Architecture

```
Gram_Saathi_AI/
├── .env.example              # Environment configuration template
├── .gitignore                # Git exclusions (pycache, env, venv)
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── app.py                    # Application entry point & router
│
├── config/                   # Configuration & Environment
│   ├── __init__.py
│   └── settings.py           # Paths, environment variables, theme palette, routes
│
├── core/                     # Core Domain Architecture
│   ├── __init__.py
│   └── state.py              # Centralized StateManager for session state
│
├── data/                     # Structured Datasets (Decoupled from UI & Logic)
│   ├── __init__.py
│   ├── karnataka_crops.py    # 22 major Karnataka crops + 31 districts data
│   ├── education_data.py     # Agricultural courses, KVK training & degree programs
│   ├── employment_data.py    # Agricultural jobs, skilled roles & self-employment
│   ├── schemes_data.py       # Central & Karnataka welfare, subsidy & insurance schemes
│   └── finance_data.py       # Agricultural loans, KCC, credit subventions & subsidies
│
├── services/                 # Pure Business Logic Layer (Separated from UI)
│   ├── __init__.py
│   ├── base.py               # ValidationResult data structure
│   ├── agriculture_service.py# Version 2 rule-based crop ranking & scoring engine
│   ├── education_service.py  # Version 3 education filtering & course ranking engine
│   ├── employment_service.py # Version 3 job & self-employment matching engine
│   ├── schemes_service.py    # Version 3 demographic scheme eligibility & ranking engine
│   ├── finance_service.py    # Version 3 budget math & agricultural credit matching
│   └── gemini_service.py     # Version 4 Google Gemini AI service & dataset grounding
│
├── modules/                  # UI Presentation Views (Delegates to Services)
│   ├── __init__.py
│   ├── agriculture.py        # Version 2 Smart Agriculture Coach with Top 5 Ranked Crops UI
│   ├── education.py          # Version 3 Education Coach with course recommendations
│   ├── employment.py         # Version 3 Employment Coach with job/enterprise roadmaps
│   ├── schemes.py            # Version 3 Government Scheme Advisor with eligibility details
│   ├── finance.py            # Version 3 Financial Awareness Coach with loans & cash flow
│   └── assistant.py          # Version 4 AI Assistant Chatbot with natural language QA
│
├── utils/                    # Shared Helpers & Localization
│   ├── __init__.py
│   ├── translations.py       # Bilingual dictionary & translation manager
│   └── ui.py                 # UI components (Header, Sidebar, Banners, Cards)
│
└── assets/                   # Static Media & Styles
    ├── styles/
    │   └── main.css          # Modularized CSS design system
    └── images/
        ├── hero_bg.jpg       # Homepage hero photo background
        ├── agriculture.jpg   # Agriculture card & banner
        ├── education.jpg     # Education card & banner
        ├── employment.jpg    # Employment card & banner
        ├── schemes.jpg       # Schemes card & banner
        └── finance.jpg       # Finance card & banner
```

---

## 🚀 Getting Started

### 1. Environment Setup
```powershell
cd "c:\Users\irfan\OneDrive\Desktop\Gram_Saathi_AI\Gram_Saathi_AI"
```

### 2. Run the Application
```powershell
streamlit run app.py
```
Or with specific Python interpreter:
```powershell
& "C:\Users\irfan\AppData\Local\Python\bin\python.exe" -m streamlit run app.py
```

---

## 🛠️ Key Architectural Features
- **Separation of Concerns**: UI views in `modules/`, structured crop dataset in `data/`, and pure rule-based decision logic in `services/`.
- **Version 2 – Agriculture AI**:
  - Structured dataset of 22 major Karnataka crops across all agro-climatic zones with 31 Karnataka districts.
  - Transparent heuristic scoring and ranking engine evaluating Soil (35pts), Season (30pts), Water (25pts), and District alignment (10pts).
  - Recommends Top 5 suitable crops with match percentages, color-coded badges, bilingual explanations, and step-by-step expandable cultivation guides (land prep, sowing, irrigation, fertilizer, pest control, harvesting).
  - Quick 1-click demonstration scenarios (Tumakuru, Mandya, Dharwad, Kolar) for immediate testing.
  - Prominent transparent decision-support advisory notices (no pseudo-scientific guarantees).
- **Version 3 – Complete Agricultural Decision Ecosystem**:
  - **Education AI**: Structured dataset of UAS degree/diploma programs, KVK vocational trainings, and rural skill certifications; rule-based matching based on qualification, interest, budget, and location.
  - **Employment AI**: Catalog of agricultural jobs, precision service roles (drone spraying, drip technician), and self-employment enterprises (custom hiring centers, dairy units, agro-input retail); evaluates skill affinity, experience, and local feasibility.
  - **Government Schemes AI**: Central and Karnataka welfare, subsidy, and insurance programs (PM-KISAN, Krishi Bhagya, Raitha Siri, PMFBY, KCC, PM Kusum, Pashu Bhagya, PM Kisan Maandhan); matches demographic profiles, documents checklist, and provides step-by-step application guidance.
  - **Financial Awareness AI**: Evaluates monthly household cash-flow, deficit status, and savings targets; recommends institutional credit products (KCC crop loan, AIF, dairy term loan, SHG microfinance, machinery finance) with clearly labeled illustrative terms.
  - **Demonstration Presets**: 4 interactive one-click sample scenarios in every module for instant evaluation.
  - **Transparent Guidance**: Explicit notices across all modules highlighting heuristic approximations, avoiding false guarantees, and emphasizing local official verification.
- **Version 4 – AI Assistant (Google Gemini Conversational Coach)**:
  - **Conversational Chatbot Interface**: Dedicated conversational companion (`modules/assistant.py`) accessible from the sidebar and homepage.
  - **Google Gemini API Integration**: Integrated using the official `google-genai` SDK (`gemini-2.5-flash`), with system instruction personas tailored for rural citizens.
  - **Secure Environment Variable Configuration**: Reads `GEMINI_API_KEY` strictly from the operating system environment variable, local `.env` file, or Streamlit secrets without hardcoding or logging.
  - **Zero Key Exposure**: Masked key display in status indicator (`AIza...****`) and strict `.gitignore` exclusion of `.env` files.
  - **Natural Language Multi-Domain QA**: Farmers can ask freeform questions in Kannada (ಕನ್ನಡ) or English covering:
    - *Agriculture*: Crop selection, soil matching, seasons, fertilizer dosage, pest control.
    - *Education*: UAS Bangalore/Dharwad degree programs, diplomas, KVK vocational trainings.
    - *Employment*: Agricultural jobs, drone spraying services, dairy units, Custom Hiring Centers.
    - *Government Schemes*: PM-KISAN, Raitha Siri, Krishi Bhagya, PMFBY insurance, subsidies, eligibility, and documents.
    - *Financial Awareness*: Kisan Credit Card (KCC 4% interest subvention), AIF, SHG loans, and repayment schedules.
  - **Dataset Grounding**: Automatically injects summaries of the 5 project datasets (`karnataka_crops`, `education_data`, `employment_data`, `schemes_data`, `finance_data`) directly into Gemini's system instructions for localized, factual accuracy.
  - **Clear Missing Key Fallback**: When `GEMINI_API_KEY` is not present, the chatbot gracefully switches to **Offline Dataset Mode**, answering questions directly from the 5 local datasets and displaying an expandable guide on how to configure the API key.
  - **Defensive Error Handling**: Safely catches API errors (invalid key, rate limits, network outages) without crashing, and falls back to local dataset grounding.
  - **1-Click Starter Prompts**: 5 quick bilingual scenario chips for instant testing across all domains.
- **Centralized State**: `core/state.py` manages session persistence, page routing, and language toggles safely without direct string key mutations in UI files.
- **Modularized CSS**: Clean external stylesheet in `assets/styles/main.css` eliminating bloated inline strings.
- **Defensive Error Handling**: Safe dynamic routing with fallback error states, structured validation results, and safe asset loaders.

---

## 🔑 How to Configure GEMINI_API_KEY Locally

Follow these simple steps to activate the Google Gemini AI Assistant:

### Step 1: Obtain a Free Google Gemini API Key
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Sign in with your Google account.
3. Click **"Create API key"** and copy the generated key.

### Step 2: Configure the Key Locally (Choose ONE method)

#### Method A: PowerShell Environment Variable (Immediate for current terminal)
```powershell
$env:GEMINI_API_KEY = "your_actual_api_key_here"
streamlit run app.py
```

#### Method B: Local `.env` File (Persistent for this project)
Create a file named `.env` in the project root (`Gram_Saathi_AI/`):
```ini
GEMINI_API_KEY=your_actual_api_key_here
```
*(Note: `.env` is already configured in `.gitignore` so your key will never be committed to git).*

#### Method C: Windows System Environment Variable (Permanent across all sessions)
1. Press `Win + S`, search for **"Edit the system environment variables"**, and press Enter.
2. Click the **"Environment Variables..."** button.
3. Under **"User variables for <YourUsername>"**, click **"New..."**.
4. Enter:
   - **Variable name**: `GEMINI_API_KEY`
   - **Variable value**: `your_actual_api_key_here`
5. Click **OK** on all dialogs, open a new PowerShell terminal, and run `streamlit run app.py`.

### Step 3: Verify in the Application
1. Launch the app (`streamlit run app.py`).
2. Navigate to **"AI Assistant"** from the sidebar or homepage.
3. Look for the green badge: **🟢 Gemini AI Active · gemini-2.5-flash · Key: AIza...****.
