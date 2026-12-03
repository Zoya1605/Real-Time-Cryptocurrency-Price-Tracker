# Cryptocurrency Price Tracker with CoinGecko API

## Project Overview

The **Real-Time Cryptocurrency Price Tracker** is a Python script that retrieves real-time cryptocurrency prices, 24-hour percentage price changes, and historical price charts using CoinGecko's public API.

## Features

- **Real-Time Price Retrieval**: Enter a CoinGecko coin ID (for example, `bitcoin`, `ethereum`, or `solana`) to fetch the current USD price.
- **24-Hour Price Change**: Displays the 24-hour percentage price change.
- **Historical Price Data**: Fetches historical price points over a positive number of days (for example, `1`, `7`, or `30`).
- **Chart Export (`*.png`)**: Uses `matplotlib` to plot price history and saves it as `<coin_id>_<days>d_chart.png` so you can view it easily in browser environments like GitHub Codespaces as well as locally.

## Dependencies

Install the required third-party packages before running the script:

```bash
pip install requests matplotlib
