import os
from typing import Dict

from mcp.server.fastmcp import FastMCP
from typing import List , Dict , Optional
from hrms.schemas import EmployeeCreate, TicketCreate
from hrms.meeting_manager import MeetingManager
from hrms.ticket_manager import TicketManager
from hrms.employee_manager import EmployeeManager
from hrms.leave_manager import LeaveManager
from dotenv import load_dotenv
from hrms import *
from utils import seed_services
from emails import EmailSender

_ = load_dotenv()

email_sender = EmailSender(
    smtp_server="smtp.gmail.com",
    port=587,
    username = os.getenv("CB_EMAIL"),
    password = os.getenv("CB_EMAIL_PWD"),
    use_tls=True
)
mcp = FastMCP("atliq-hr-assist")

employee_manager = EmployeeManager()
leave_manager = LeaveManager()
ticket_manager = TicketManager()
meeting_manager = MeetingManager()

seed_services(employee_manager , leave_manager , meeting_manager , ticket_manager)
@mcp.tool()
def add_employees(emp_name : str , manager_id : str , email : str)->str:
    """
    Add a new employee to the HRMS system.
    :param emp_name:
    :param manager_id:
    :param email:
    :return:
    """
    emp = EmployeeCreate(
        emp_id = employee_manager.get_next_emp_id(),
        name = emp_name,
        manager_id = manager_id,
        email = email
    )
    employee_manager.add_employee(emp)
    return f"Employee {emp_name} added Successfully"

@mcp.tool()
def get_employee_details(name : str)-> Dict[str,str]:
    """
    Get employee details by name
    :param name:
    :return:
    """
    matches = employee_manager.search_employee_by_name(name)
    if len(matches) == 0:
        raise ValueError(f"Employee {name} not found")

    emp_id = matches[0]
    return employee_manager.get_employee_details(emp_id)

@mcp.tool()
def send_email(subject:str, body:str, to_emails : List[str]):
    email_sender.send_email(
        subject = subject,
        body = body,
        to_emails = to_emails,
        from_email = email_sender.username
    )
    return "Email sent successfully"

@mcp.tool()
def create_tickets(emp_id : str , item : str , reason : str) -> str:
    ticket_req = TicketCreate(
        emp_id = emp_id,
        item = item,
        reason = reason
    )
    return  ticket_manager.create_ticket(ticket_req)

@mcp.prompt("onboard_new_employee")
def onboard_new_employee(employee_name : str , manager_name:str):
    return f"""
    Onboard a new employee with the following details:
    - Name : {employee_name}
    - Manager Name : {manager_name}
    Steps to follow:
    - Add the employee to the HRMS system
    - Send a welcome email to the employee with their login credentials
    - Send email to the manager notifying him about the onboarding of new employee
    - Raise tickets for new laptop , id card and other necessary equipments
    """


if __name__ == "__main__":
    # This keeps the server running and listening for Claude
    mcp.run(transport='stdio')