# 📈 Stock Visualizer

A live stock market dashboard built with Python, Flask, yfinance and Matplotlib — search any Indian or US stock and visualize price history, moving averages, volume and compare two stocks side by side.

## Features

- **Live stock data** — fetches real-time data from Yahoo Finance (no API key needed)
- **Price history chart** — visualize closing price over 1 month to 2 years
- **Moving averages** — MA20 and MA50 overlaid on price chart
- **Volume chart** — see trading volume trends
- **Compare two stocks** — normalized performance comparison on the same chart
- **Return %** — see which stock performed better over a period
- **Quick pick chips** — one click for popular Indian and US stocks
- **Indian NSE stocks** — RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS, WIPRO.NS
- **US stocks** — AAPL, GOOGL, TSLA and more

## Tech Stack

- **Backend** — Python, Flask
- **Data Fetching** — yfinance (Yahoo Finance)
- **Data Analysis** — Pandas
- **Charts** — Matplotlib
- **Frontend** — HTML, CSS, JavaScript

## How to Run

1. Clone the repo
   ```
   git clone https://github.com/anagha656/stock-visualizer.git
   cd stock-visualizer
   ```

2. Install dependencies
   ```
   pip install flask flask-cors yfinance pandas matplotlib
   ```

3. Start the server
   ```
   python app.py
   ```

4. Open your browser
   ```
   http://127.0.0.1:5000
   ```

## How to Search Stocks

| Stock | Symbol to type |
|-------|---------------|
| Reliance Industries | RELIANCE.NS |
| TCS | TCS.NS |
| Infosys | INFY.NS |
| HDFC Bank | HDFCBANK.NS |
| Wipro | WIPRO.NS |
| Apple | AAPL |
| Google | GOOGL |
| Tesla | TSLA |

Add `.NS` after any NSE India stock symbol.

## Project Structure

```
stock-visualizer/
├── app.py        # Flask backend — data fetching, chart generation
├── index.html    # Interactive dashboard frontend
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Dashboard UI |
| GET | /stock?symbol=RELIANCE.NS&period=3mo | Single stock data + charts |
| GET | /compare?s1=RELIANCE.NS&s2=TCS.NS&period=3mo | Compare two stocks |

## What I Learned

- Fetching live financial data using yfinance
- Time series data analysis with Pandas
- Calculating moving averages (MA20, MA50)
- Normalising stock prices for fair comparison
- Generating and serving charts as base64 images via Flask API
- Building an interactive multi-tab dashboard

## Author

Anagha — B.Tech Computer Science, 4th Semester
