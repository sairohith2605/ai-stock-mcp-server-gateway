from urllib3 import HTTPResponse

from main import mcp

from polygon_integration import PolygonIntegration


class StockTools:

    def __init__(self):
        self.polygon = PolygonIntegration()

    @mcp.tool()
    def get_stock_overview(self, scrip: str):
        stock_overview = self.polygon.get_stock_information(ticker=scrip)
        if stock_overview is None or type(stock_overview) is HTTPResponse:
            if stock_overview.status == 404:
                return 'The stock with the supplied scrip could not be found.'
            return 'There was a problem fetching the details of the supplied scrip'
        else:
            return stock_overview
