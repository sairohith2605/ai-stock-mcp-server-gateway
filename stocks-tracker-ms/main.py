import os

import dotenv
from mcp.server import FastMCP
from urllib3 import HTTPResponse

from polygon_integration import PolygonIntegration

dotenv.load_dotenv()
mcp = FastMCP("stock-tracker")
polygon = PolygonIntegration()

if __name__ == "__main__":
    mcp.run(transport='stdio')


@mcp.tool()
def get_stock_overview(self, scrip: str):
    stock_overview = polygon.get_stock_information(ticker=scrip)
    if stock_overview is None or type(stock_overview) is HTTPResponse:
        if stock_overview.status == 404:
            return 'The stock with the supplied scrip could not be found.'
        return 'There was a problem fetching the details of the supplied scrip'
    else:
        return stock_overview
