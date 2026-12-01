"""Offline demonstration using fictional prices; no credentials or network."""
import json
from statistics import mean

def run():
    prices = [100 + i * 0.4 + (i % 5 - 2) * 0.3 for i in range(60)]
    price = prices[-1]
    sma20, sma50 = mean(prices[-20:]), mean(prices[-50:])
    entry, stop, target = round(price, 2), round(price * .97, 2), round(price * 1.06, 2)
    return {"data": "synthetic", "symbol": "DEMO", "price": entry,
            "sma20": round(sma20, 2), "sma50": round(sma50, 2),
            "trend": "positive" if sma20 > sma50 else "negative",
            "illustrative_stop": stop, "illustrative_target": target,
            "reward_risk": round((target-entry)/(entry-stop), 2),
            "notice": "Illustrative calculation, not a validated trading signal."}

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
