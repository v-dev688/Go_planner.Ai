import asyncio
# from mcp_client_test import get_all_tools, tavily_mcp_search
from mcp_client_test import tavily_mcp_search



if __name__ == "__main__":
    result=asyncio.run(tavily_mcp_search("Who is Quinton Dekock?"))
    print(result)
    