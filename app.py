import yfinance as yf
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


# ─────────────────────────────────────────
# HELPER — convert chart to base64
# ─────────────────────────────────────────
def chart_to_base64():
    buf = io.BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight", dpi=100)
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")


# ─────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────

@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/stock")
def get_stock():
    """
    Fetch stock data for a given symbol and period.
    Example: /stock?symbol=RELIANCE.NS&period=3mo
    """
    symbol = request.args.get("symbol", "RELIANCE.NS").upper()
    period = request.args.get("period", "3mo")

    try:
        ticker = yf.Ticker(symbol)
        data   = ticker.history(period=period)
        info   = ticker.info

        if data.empty:
            return jsonify({"error": f"No data found for {symbol}. Check the symbol."}), 404

        # ── key stats ──
        current_price = round(data["Close"].iloc[-1], 2)
        open_price    = round(data["Open"].iloc[-1], 2)
        high          = round(data["High"].iloc[-1], 2)
        low           = round(data["Low"].iloc[-1], 2)
        prev_close    = round(data["Close"].iloc[-2], 2)
        change        = round(current_price - prev_close, 2)
        change_pct    = round((change / prev_close) * 100, 2)
        volume        = int(data["Volume"].iloc[-1])
        name          = info.get("longName", symbol)

        # ── price chart ──
        fig, ax = plt.subplots(figsize=(9, 4))
        color = "#22a06b" if change >= 0 else "#E24B4A"
        ax.plot(data.index, data["Close"], color=color, linewidth=2)
        ax.fill_between(data.index, data["Close"], alpha=0.1, color=color)
        ax.set_title(f"{name} — Close Price ({period})")
        ax.set_ylabel("Price")
        ax.set_xlabel("Date")
        plt.xticks(rotation=45)
        plt.tight_layout()
        price_chart = chart_to_base64()

        # ── moving average chart ──
        data["MA20"] = data["Close"].rolling(window=20).mean()
        data["MA50"] = data["Close"].rolling(window=50).mean()

        fig, ax = plt.subplots(figsize=(9, 4))
        ax.plot(data.index, data["Close"], label="Close",  color="#378ADD", linewidth=1.5)
        ax.plot(data.index, data["MA20"],  label="MA 20",  color="#BA7517", linewidth=1.5, linestyle="--")
        ax.plot(data.index, data["MA50"],  label="MA 50",  color="#E24B4A", linewidth=1.5, linestyle="--")
        ax.set_title(f"{name} — Moving Averages ({period})")
        ax.set_ylabel("Price")
        ax.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        ma_chart = chart_to_base64()

        # ── volume chart ──
        fig, ax = plt.subplots(figsize=(9, 3))
        ax.bar(data.index, data["Volume"], color="#378ADD", alpha=0.6)
        ax.set_title(f"{name} — Volume ({period})")
        ax.set_ylabel("Volume")
        plt.xticks(rotation=45)
        plt.tight_layout()
        volume_chart = chart_to_base64()

        return jsonify({
            "symbol":        symbol,
            "name":          name,
            "current_price": current_price,
            "open":          open_price,
            "high":          high,
            "low":           low,
            "prev_close":    prev_close,
            "change":        change,
            "change_pct":    change_pct,
            "volume":        volume,
            "price_chart":   price_chart,
            "ma_chart":      ma_chart,
            "volume_chart":  volume_chart
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/compare")
def compare():
    """Compare two stocks on the same chart."""
    s1     = request.args.get("s1", "RELIANCE.NS").upper()
    s2     = request.args.get("s2", "TCS.NS").upper()
    period = request.args.get("period", "3mo")

    try:
        d1 = yf.Ticker(s1).history(period=period)["Close"]
        d2 = yf.Ticker(s2).history(period=period)["Close"]

        if d1.empty or d2.empty:
            return jsonify({"error": "One or both symbols not found"}), 404

        # normalise to 100 so both start at same point
        d1_norm = (d1 / d1.iloc[0]) * 100
        d2_norm = (d2 / d2.iloc[0]) * 100

        fig, ax = plt.subplots(figsize=(9, 4))
        ax.plot(d1_norm.index, d1_norm.values, label=s1, color="#378ADD", linewidth=2)
        ax.plot(d2_norm.index, d2_norm.values, label=s2, color="#E24B4A", linewidth=2)
        ax.set_title(f"{s1} vs {s2} — Normalised Performance ({period})")
        ax.set_ylabel("Performance (base 100)")
        ax.axhline(y=100, color="#aaa", linestyle="--", linewidth=1)
        ax.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()

        return jsonify({
            "chart":   chart_to_base64(),
            "s1_return": round(float(d1_norm.iloc[-1]) - 100, 2),
            "s2_return": round(float(d2_norm.iloc[-1]) - 100, 2),
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
