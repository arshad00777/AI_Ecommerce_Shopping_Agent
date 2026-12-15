from mcp.server.fastmcp import FastMCP
from backend.routes.products import products, compare, reviews
mcp=FastMCP('ShopAgent')
@mcp.tool()
def search_products(query:str)->dict:
 from ai_agents.advanced import graph_chat
 return graph_chat(query,products())
@mcp.tool()
def compare_prices(product_id:str)->list:return compare(product_id)
@mcp.tool()
def analyze_reviews(product_id:str)->dict:return reviews(product_id)
