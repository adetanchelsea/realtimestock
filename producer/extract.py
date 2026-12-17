import requests
from config import logger, headers, url

def connect_to_api():

	stocks = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA"]
	json_response = []
	
	for stock in range(0, len(stocks)):
		querystring = {"symbol": stocks[stock],
					   "function": "TIME_SERIES_INTRADAY",
					   "datatype": "json", 
					   "interval": "5min",
					   "outputsize": "compact"}

		try:
			response = requests.get(url, headers=headers, params=querystring)
			response.raise_for_status()

			data = response.json()
			logger.info(f"{stocks[stock]} Stocks loaded successfully")
			json_response.append(data)

			print (response.json())

		except requests.exceptions.RequestException as e:
			logger.error(f"Error on stock {stocks[stock]}: {e}")
			break

	return json_response

def extract_json(response):
	records = []

	for data in response:
		symbol = data['Meta Data']['2. Symbol']

		for date_str, metrics in data['Time Series (5min)'].items():
			record = {
				'symbol': symbol,
				'date': date_str,
				'open': metrics['1. open'],
				'high': metrics['2. high'],
				'low': metrics['3. low'],
				'close': metrics['4. close']
			}

			records.append(record)

		return records
			