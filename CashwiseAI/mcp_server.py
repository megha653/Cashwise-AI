from mcp.server.fastmcp import FastMCP
from engine import forecast
from ai import retrieve
mcp=FastMCP('Cashwise')
@mcp.tool()
def cash_forecast(business:str,balance:float,salary:float,gst:float,vendor:float,rent:float)->dict:
    if business not in ['Cafe','Retail','Studio'] or min(balance,salary,gst,vendor,rent)<0: raise ValueError('Invalid inputs')
    return forecast(business,balance,salary,gst,vendor,rent)[1]
@mcp.tool()
def policy_search(question:str)->list[str]: return retrieve(question)
if __name__=='__main__': mcp.run()
