import ccxt

api_key = rmU90eK1LlJNssBy7r416OMn4awqKzf7yNVPJupFLudSDcXi7jEmMXRaz09uYHOh
api_secret = wZzTD6b1RxTtaNOiA1bD5DA2be3ALdXwzW2yOF2PLfYmfgcUDMHYRPjCqHTxsPnu
exchange = ccxt.binance({
    'apiKey': api_key,
    'secret': api_secret,
    'enableRateLimit': True,
    'options': {'defaultType': 'spot'},
    'urls': {
        'api': {
            'public': 'https://testnet.binance.vision/api',
            'private': 'https://testnet.binance.vision/api',
        }
    }
})

balance = exchange.fetch_balance()
print("Solde total :", balance['total'])

symbol = 'BTC/USDT'
ohlcv = exchange.fetch_ohlcv(symbol, timeframe='1h', limit=20)
closes = [x[4] for x in ohlcv]
ma20 = sum(closes)/len(closes)

last_price = closes[-1]
if last_price < ma20:
    print("Signal : ACHAT")
else:
    print("Signal : VENTE")
