from fastmcp import FastMCP
from data import employees

mcp = FastMCP("employee-mcp-server")

@mcp.tool
def list_employees() -> list:
    """This function is usedto returns all employees in a list"""
    return employees

@mcp.tool
def get_employee(id: int)->dict:
    """this function is used to return a single employee details by id or an error if it is invalid id"""
    for employee in employees:
        if employee["id"] == id :
            return employee


## Search by department
## Get average salary by department
## Test cases screenshot on desktop

    

if __name__ == "__main__":
    mcp.run()