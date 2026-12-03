import datetime
import matplotlib.pyplot as plt
import requests

# Base URL for CoinGecko's public v3 API (no key required for basic testing)
COINGECKO_API_URL = "https://api.coingecko.com/api/v3"


def get_crypto_price(crypto_id: str) -> tuple[float, float]:
    """Fetch current USD price and 24-hour percentage change for a CoinGecko coin ID."""
    response = requests.get(
        f"{COINGECKO_API_URL}/simple/price",
        params={
            "ids": crypto_id,
            "vs_currencies": "usd",
            "include_24hr_change": "true",
        },
        timeout=10,
    )

    # Raise an error for HTTP issues (such as 429 rate limits or server errors)
    if response.status_code != 200:
        raise RuntimeError(f"Failed to fetch price data: {response.status_code} - {response.reason}")

    data = response.json()
    if crypto_id not in data:
        raise ValueError(f"Coin ID '{crypto_id}' not found. Use CoinGecko IDs like 'bitcoin' or 'ethereum'.")

    price = data[crypto_id]["usd"]
    change_percentage = data[crypto_id]["usd_24h_change"]
    return price, change_percentage


def get_historical_data(crypto_id: str, days: int) -> list[list]:
    """Fetch historical [timestamp_ms, price_usd] pairs over the given number of days."""
    response = requests.get(
        f"{COINGECKO_API_URL}/coins/{crypto_id}/market_chart",
        params={
            "vs_currency": "usd",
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


def plot_historical_data(historical_data: list[list], crypto_id: str, days: int) -> str:
    """Plot historical prices and save to a PNG file so it can be viewed in Codespaces."""
    # Convert millisecond Unix timestamps into datetime objects for the x-axis
    dates = [datetime.datetime.fromtimestamp(point[0] / 1000) for point in historical_data]
    prices = [point[1] for point in historical_data]

    plt.figure(figsize=(10, 6))
    plt.plot(dates, prices, marker="o", markersize=3, linestyle="-", color="b")
    plt.title(f"{crypto_id.capitalize()} Price (Last {days} Day(s))")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    # Save chart to disk; click the file in VS Code / Codespaces explorer to view it
    filename = f"{crypto_id}_{days}d_chart.png"
    plt.savefig(filename)
    plt.close()
    return filename


def main() -> None:
    """Prompt the user for a coin and timeframe, print stats, and generate a price chart."""
    crypto_id = input("Enter CoinGecko coin ID (e.g., bitcoin, ethereum, solana): ").strip().lower()

    try:
        price, change = get_crypto_price(crypto_id)
        print(f"\nCurrent price of {crypto_id}: ${price:,.2f}")
        print(f"24-hour change: {change:+.2f}%")
    except ValueError as e:
        print(f"Error: {e}")
        return
    except Exception as e:
        print(f"Error fetching price data: {e}")
        return

    # Loop until the user enters a positive integer for days
    while True:
        try:
            days = int(input("\nEnter number of days for historical chart (e.g., 1, 7, 30): "))
            if days <= 0:
                raise ValueError("Days must be greater than 0.")
            break
        except ValueError as e:
            print(f"Invalid input: {e}. Enter a positive whole number.")

    try:
        historical_data = get_historical_data(crypto_id, days)
        saved_file = plot_historical_data(historical_data, crypto_id, days)
        print(f"Chart saved to '{saved_file}' — open it from the file explorer to view.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error generating chart: {e}")


if __name__ == "__main__":
    main()
