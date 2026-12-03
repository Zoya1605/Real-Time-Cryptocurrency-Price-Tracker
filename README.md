# Cryptocurrency Price Tracker with CoinGecko API

## Project Overview

The **Real-Time Cryptocurrency Price Tracker** is a Python script that allows users to retrieve real-time cryptocurrency prices, percentage price changes, and historical price data using the CoinGecko public API. The script also offers a visualization of historical price trends saved as an image file. Refer to [CoinGecko API](https://docs.coingecko.com/v3.0.1/reference/introduction) and [CoinGecko Coins List](https://api.coingecko.com/api/v3/coins/list) for more information and valid coin IDs.

## Features

- **Real-Time Price Retrieval**: Enter a CoinGecko coin ID (for example, `bitcoin`, `ethereum`, or `solana`) to retrieve its current price in USD.
- **24-Hour Price Change**: Displays the 24-hour percentage change in price for the selected cryptocurrency.
- **Historical Price Data**: Retrieve historical price data for a specified number of days (for example, `1`, `7`, or `30` days) and visualize it in a chart.
- **Chart Export (`*.png`)**: Uses `matplotlib` to generate a line chart of historical price data and saves it as `<coin_id>_<days>d_chart.png` so it can be viewed easily in browser environments like GitHub Codespaces as well as locally.

## Technologies Used

- **Python**: The core programming language used to build the script.
- **CoinGecko API**: A free public API used to fetch cryptocurrency prices, percentage changes, and historical data.
- **Requests**: A Python library for making HTTP requests to the CoinGecko API.
- **Matplotlib**: A Python library used to visualize historical cryptocurrency price data in a line chart format and save it as a PNG.
- **Datetime**: Python `datetime` module used to convert and handle Unix timestamps when plotting historical price data.

## Dependencies

Install the required packages before running the script:

```bash
pip install requests matplotlib
