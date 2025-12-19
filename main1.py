from fastmcp import FastMCP
import random
import json 

# Creating the FastMcp Server

mcp = FastMCP("Simple Calculator Server")
#Tool Add two numbers 

@mcp.tool
def add(a: int, b:int)-> int:
    """Add two numbers together
     Args:
       a: First number
       b: Second number

     Returns:
      The sum of  a and b
    
    
       """
    return a + b
@mcp.tool
def random_number(min_val: int=1, max_val: int= 100)->int:
    """ Generate a random number between a range 
    Args:
        min_value: Minimum value (default:1)
        max_value: Maximum value (default:100)
    Returns:
        A random integer between min_value and max_value
    
    """
    return random.randint(min_val,max_val)
@mcp.resource("info://server")
def server_info()->str:
    """ Get information about this server. """
    info = {
        'name':"Simple Calculator Server",
        'version':"1.0.0",
        'description':"A simple Remote Mcp Server with maths tool",
        'tools':['add','random_number'],
        'author':'Kishor Kunal'

    }
    return json.dumps(info,indent=2)

# this below code is the only code which is different from the 
# remote code and responsible for starting the remote server

if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
    # mcp.run # when you run this it means that your transport is set to stdio(which is local)
