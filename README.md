# 🛒 Blinkit AI Discovery Engine

An AI-powered Product Discovery Engine built as part of the **NextLeap Product Management Fellowship**.

The application analyzes **live Blinkit Google Play Store reviews** using AI to identify recurring user behaviour, shopping patterns, trust barriers, and product opportunities that can help increase **cross-category purchases**.

---

## 🚀 Features

- 📱 Live Blinkit Play Store review scraping
- 🧹 Automatic review cleaning and filtering
- 🧠 AI-powered theme extraction
- 🧩 Behaviour clustering
- ✅ Evidence validation
- 📊 Product research report generation
- 💡 AI-native product opportunity recommendations
- 📄 Downloadable research report

---

## 📋 Research Questions Answered

The AI Discovery Engine helps answer:

- Why do users repeatedly buy from the same categories?
- What prevents users from exploring new categories?
- How do users discover products today?
- What role do habits play in shopping behavior?
- What information do users need before trying a new category?
- What frustrations emerge repeatedly?
- Which user segments are more likely to experiment?
- What unmet needs emerge consistently across discussions?

---

## 🛠️ Tech Stack

- Python
- Streamlit
- OpenRouter API (DeepSeek V3)
- Google Play Scraper
- Pandas

---

## 📂 Project Structure

```
blinkit-ai-discovery-engine/
│
├── app.py                  # Streamlit application
├── analysis.py             # AI Discovery Engine
├── scraper.py              # Live Play Store scraper
├── requirements.txt
├── README.md
├── .env                    # API key (not committed)
└── outputs/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/blinkit-ai-discovery-engine.git
```

Move into the project

```bash
cd blinkit-ai-discovery-engine
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file in the project root.

Add your OpenRouter API key:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🧪 How to Use

1. Launch the Streamlit application.
2. Enter a research question (or use the default question).
3. Choose the number of reviews to analyze.
4. Click **Analyze Live Reviews**.
5. The application will:
   - Scrape live Blinkit Play Store reviews
   - Clean and filter reviews
   - Extract recurring themes using AI
   - Cluster user behaviours
   - Validate evidence
   - Generate a Product Research Report
6. Download the generated report using the **Download Report** button.

---

## 🔄 AI Discovery Workflow

```
Live Play Store Reviews
        │
        ▼
Review Cleaning
        │
        ▼
AI Theme Extraction
        │
        ▼
Behaviour Clustering
        │
        ▼
Evidence Validation
        │
        ▼
Research Insights
        │
        ▼
AI Product Opportunities
```

---

## 📌 Notes

- The application analyzes **live** Google Play Store reviews.
- AI insights are generated using the OpenRouter API.
- Findings should be interpreted as decision-support insights and validated with additional user research where appropriate.

---

## 📄 License

Created for educational purposes as part of the **NextLeap Product Management Fellowship**.