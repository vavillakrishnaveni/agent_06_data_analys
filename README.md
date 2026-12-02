# 📊 AI-Powered Data Analyst Agent

An AI-powered Multi-Agent Data Analyst System built using Python and Google Gemini. It automates the complete data analysis workflow, from data loading and cleaning to business insights and professional report generation.

## 🚀 Project Overview

The AI Data Analyst Agent processes CSV and Excel datasets using seven specialized agents. It analyzes business data, identifies anomalies, generates AI-powered insights, and produces professional PDF and Excel reports with visualizations.

## ✨ Key Features

- **Data Loading Agent:** Loads CSV and Excel datasets.
- **Data Profiling Agent:** Identifies missing values, duplicates, data types, and statistical summaries.
- **Data Cleaning Agent:** Handles missing values, duplicate records, and inconsistent formatting.
- **Statistical Analysis Agent:** Performs revenue analysis by product, category, and region.
- **Anomaly Detection Agent:** Identifies statistical outliers using the IQR method.
- **AI Insights Agent:** Generates business insights and recommendations using Google Gemini.
- **Report Generation Agent:** Creates PDF reports, Excel workbooks, and business charts.

## 🧠 Multi-Agent Architecture

```text
                 Main Orchestrator
                        |
          +-------------+-------------+
          |             |             |
      Data Loader   Data Profiler  Data Cleaner
          |             |             |
          +-------------+-------------+
                        |
             Statistical Analyzer
                        |
                Anomaly Detector
                        |
                AI Insights Agent
                        |
               Report Generator
                        |
          +-------------+-------------+
          |             |             |
         PDF           Excel         Charts
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Scikit-learn | Anomaly and data analysis support |
| Google Gemini API | AI-powered business insights |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization library |
| ReportLab | PDF report generation |
| OpenPyXL | Excel report generation |
| Rich | Terminal formatting |

## 📂 Project Structure

```text
agent_06_data_analyst/
│
├── agents/
│   ├── data_loader.py
│   ├── data_profiler.py
│   ├── data_cleaner.py
│   ├── statistical_analyzer.py
│   ├── anomaly_detector.py
│   ├── ai_insights.py
│   └── report_generator.py
│
├── utils/
│   └── gemini_service.py
│
├── sample_data/
│   ├── sales_data.csv
│   └── messy_sales_data.csv
│
├── outputs/
│   ├── charts/
│   └── reports/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vavillakrishnaveni/AI-Agent-Projects.git
```

### 2. Navigate to the Project

```bash
cd AI-Agent-Projects/agent_06_data_analyst
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using `.env.example`.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite

REPORT_CURRENCY=INR
REPORT_CURRENCY_SYMBOL=₹
```

### 6. Run the Application

```bash
python main.py
```

Enter your dataset path when prompted, or press Enter to use the sample dataset.

## 📈 Generated Outputs

The system generates:

**1. PDF Business Analysis Report**
- Executive summary
- Revenue analysis
- Business visualizations
- AI-generated insights

**2. Excel Business Report**
- Dataset
- Business metrics
- Revenue by product
- Revenue by category
- Revenue by region
- Anomaly information
- AI insights

**3. Business Visualizations**
- Revenue by product
- Revenue by category
- Revenue by region

All generated files are saved in the `outputs/` directory.

## 🤖 AI Integration

Google Gemini analyzes statistical results and detected anomalies to generate business findings, identify top-performing products and regions, highlight potential risks, and suggest actionable recommendations.

An offline fallback mode is also included when the Gemini service is unavailable.

## 💡 Future Enhancements

- Interactive business intelligence dashboard
- Support for larger datasets
- Automated business forecasting
- More advanced anomaly detection
- Interactive data visualizations

## 👩‍💻 Author

**Vavilla Krishnaveni**

B.Tech – Computer Science and Engineering (AI & ML)

## 📌 Project Status

**Completed – Seven-agent data analysis workflow with AI-powered insights and automated report generation.**
