# 🇹🇼 Taiwan Post Helper (台灣郵政小幫手) - Google ADK Agent

This is a **Google Agent Development Kit (ADK)** agent designed to assist users with Taiwan postal services. It provides zip code lookups, postage estimation, and post office location queries using open data logic.

這是一個基於 **Google ADK** 開發的台灣郵政小幫手 Agent。它可以協助使用者查詢郵遞區號、估算郵資以及尋找附近的郵局。

## ✨ Features (功能)
- **Zip Code Lookup (郵遞區號查詢)**: Find the 3-digit zip code for any district in Taiwan. (查詢全台行政區的 3 碼郵遞區號)
- **Postage Calculator (郵資試算)**: Estimate costs for letters, postcards, and parcels. (試算信函、包裹郵資)
- **Post Office Search (郵局搜尋)**: Find nearby post offices. (搜尋附近郵局資訊)

## 🛠 Tech Stack (技術棧)
- **Framework**: Google ADK (Python)
- **Model**: Gemini 2.5 Flash
- **Deployment**: Docker / Make
- **Data Source**: Built-in lookup tables & Logic (Simulated Open Data).

## 🚀 Getting Started (快速開始)

### Prerequisites (前置需求)
- Python 3.11+
- [Google Gemini API Key](https://aistudio.google.com/)

### Installation (安裝)
1. Clone the repo:
   ```bash
   git clone https://github.com/simonliu-moltbot/adk-tw-post.git
   cd adk-tw-post
   ```

2. Set up environment variables:
   Create a `.env` file:
   ```bash
   GOOGLE_API_KEY=your_api_key_here
   ```

### Running Locally (CLI) (本地執行)
To test the agent in the terminal:
```bash
python tw_post/main.py
```

### Running ADK Web UI (Web 介面)
Use the Makefile to run in Docker or locally:

**With Docker:**
```bash
make build
make run
```
Access the UI at `http://localhost:8000`.

**Without Docker (Dev Mode):**
```bash
pip install -r requirements.txt
make dev
```

## 📂 Project Structure (專案結構)
- `tw_post/agent.py`: Agent definition & system prompt.
- `tw_post/tools.py`: Tool implementations (Zip code logic).
- `tw_post/main.py`: CLI entry point.

## 📝 License
MIT
