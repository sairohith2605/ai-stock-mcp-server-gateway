import os

from polygon import RESTClient
from polygon.rest.models import TickerDetails
from urllib3 import HTTPResponse


class PolygonIntegration:

    def __init__(self):
        self.polygon = RESTClient(api_key=os.getenv('POLYGON_API_KEY'))

    def get_stock_information(self, ticker: str) -> TickerDetails | HTTPResponse:
        return self.polygon.get_ticker_details(ticker=ticker)
