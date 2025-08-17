# Data-Analyst-Agent
Data Analyst Agent: A smart Python agent that eats CSVs, PDFs, images, and spits out insights, charts, and answers using LLMs. Tracks context with follow-up memory and runs interactive dashboards via Streamlit/Gradio—turning raw data into instant decisions.
# Data Analyst Agent

The **Data Analyst Agent** is a Python-powered intelligent agent designed to **ingest, analyze, and visualize data** from multiple file formats including **CSV, XLSX, PDF, DOCX, TXT, and images**. By leveraging **LLM-based natural language understanding**, the agent allows users to interactively query datasets and receive **insights, summaries, and visualizations** without manual coding.

## Features

* **Multi-format Data Ingestion**: Supports structured and unstructured data including spreadsheets, PDFs, and images.
* **LLM-Powered Analysis**: Ask questions in plain English and get precise insights, summaries, and actionable recommendations.
* **Follow-up Memory**: Enables multi-turn conversations and context-aware responses for iterative analysis.
* **Automated Preprocessing**: Handles missing values, type detection, and data cleaning for robust results.
* **Visualization**: Generate charts, tables, and statistical summaries on demand.
* **Interactive Interface**: Optional **Streamlit/Gradio dashboards** for easy, real-time data exploration.
* **Scalable Workflows**: Efficiently processes large datasets, reducing repetitive manual work.

## Tech Stack

* **Languages & Libraries**: Python, Pandas, NumPy, Matplotlib, Seaborn
* **AI/ML**: LLMs, Generative AI, Prompt Engineering
* **Web Interface (Optional)**: Streamlit, Gradio

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd <repo-name>
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Place your data files in the `data/` folder.
2. Run the main script:

```bash
python data_agent.py
```

3. For interactive dashboards, launch Streamlit or Gradio interfaces as configured.

## Benefits

* Saves **hours of manual data exploration**.
* Bridges **raw data to actionable intelligence** using AI.
* Suitable for **business intelligence, research, and education**.
