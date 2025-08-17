

def system_control(action):
    """
    Function to control system actions like shutdown, restart, or log off.
    :param action: str - 'shutdown', 'restart', or 'logoff'
    """
    if action == 'shutdown':
        print("Shuting down the system")  
    elif action == 'restart':
        print("restarting the system")    
   
             
    else:
        print("Invalid action. Please choose 'shutdown', 'restart', ")

choise = str(input("Do you want to shutdown or restart ? :"))
system_control(choise)
