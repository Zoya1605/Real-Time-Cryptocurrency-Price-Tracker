import datetime
import matplotlib.pyplot as plt
import requests

COINGECKO_API_URL = "https://api.coingecko.com/api/v3"

CURRENCY_SYMBOLS = {
    "inr": "₹",
    "usd": "$",
}


def get_crypto_price(crypto_id: str, currency: str = "inr") -> tuple[float, float]:
    """Fetch current price and 24-hour percentage change in the chosen currency (e.g., 'inr' or 'usd')."""
    response = requests.get(
        f"{COINGECKO_API_URL}/simple/price",
        params={
            "ids": crypto_id,
            "vs_currencies": currency,
            "include_24hr_change": "true",
        },
        timeout=10,
    )

    if response.status_code != 200:
        raise RuntimeError(f"Failed to fetch price data: {response.status_code} - {response.reason}")

    data = response.json()
    if crypto_id not in data:
        raise ValueError(f"Coin ID '{crypto_id}' not found. Use CoinGecko IDs like 'bitcoin' or 'ethereum'.")

    coin_data = data[crypto_id]
    price = coin_data[currency]
    change_percentage = coin_data[f"{currency}_24h_change"]
    return price, change_percentage


def get_historical_data(crypto_id: str, days: int, currency: str = "inr") -> list[list]:
    """Fetch historical [timestamp_ms, price] pairs in the chosen currency over the given days."""
    response = requests.get(
        f"{COINGECKO_API_URL}/coins/{crypto_id}/market_chart",
        params={
            "vs_currency": currency,
            "days": days,
        },
        timeout=10,
    )

    if response.status_code != 200:
        raise RuntimeError(f"Failed to fetch historical data: {response.status_code} - {response.reason}")

    data = response.json()
    prices = data.get("prices")
    if not prices:
        raise ValueError(f"No historical price data available for '{crypto_id}'.")

    return prices


def plot_historical_data(historical_data: list[list], crypto_id: str, days: int, currency: str = "inr") -> str:
    """Plot historical prices in the selected currency and save to a PNG file."""
    dates = [datetime.datetime.fromtimestamp(point[0] / 1000) for point in historical_data]
    prices = [point[1] for point in historical_data]
    symbol = CURRENCY_SYMBOLS.get(currency, f"{currency.upper()} ")

    plt.figure(figsize=(10, 6))
    plt.plot(dates, prices, marker="o", markersize=3, linestyle="-", color="b")
    plt.title(f"{crypto_id.capitalize()} Price in {currency.upper()} (Last {days} Day(s))")
    plt.xlabel("Date")
    plt.ylabel(f"Price ({currency.upper()})")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    filename = f"{crypto_id}_{days}d_{currency}_chart.png"
    plt.savefig(filename)
    plt.close()
    return filename


def main() -> None:
    """Prompt the user for a coin, currency (defaulting to INR), and timeframe."""
    crypto_id = input("Enter CoinGecko coin ID (e.g., bitcoin, ethereum, solana): ").strip().lower()
    currency = input("Enter currency ('inr' or 'usd', press Enter for 'inr'): ").strip().lower() or "inr"

    if currency not in {"inr", "usd"}:
        print("Unsupported choice for this prompt; defaulting to 'inr'.")
        currency = "inr"

    symbol = CURRENCY_SYMBOLS.get(currency, f"{currency.upper()} ")

    try:
        price, change = get_crypto_price(crypto_id, currency)
        print(f"\nCurrent price of {crypto_id}: {symbol}{price:,.2f}")
        print(f"24-hour change: {change:+.2f}%")
    except ValueError as e:
        print(f"Error: {e}")
        return
    except Exception as e:
        print(f"Error fetching price data: {e}")
        return

    while True:
        try:
            days = int(input("\nEnter number of days for historical chart (e.g., 1, 7, 30): "))
            if days <= 0:
                raise ValueError("Days must be greater than 0.")
            break
        except ValueError as e:
            print(f"Invalid input: {e}. Enter a positive whole number.")

    try:
        historical_data = get_historical_data(crypto_id, days, currency)
        saved_file = plot_historical_data(historical_data, crypto_id, days, currency)
        print(f"Chart saved to '{saved_file}' — open it from the file explorer to view.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error generating chart: {e}")


if __name__ == "__main__":
    main()
