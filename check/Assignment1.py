log.basicConfig(
    filename='app.log'
    level=logging.INFO,
    format='%(asctime)s-%(levelname)s-%(messages)s'
)
def execution_status(status):
    print(f"Execution Started")
log.info("Application started")
print("Execution status:{status}")

try:
    log.info("Application Execution started")

    x=20
    y=30
    result=x/y
    log.info(f"Division Result:"{result})
    
except Exception as e:
    log.error(f"Error occured:"{str(e)})
    execution_status("Failed")
finally:
    log.info("Application Execution completed")



    ########################CODE 2##############
    import csv

def get_employee_names(file_path):
    try:
        
        with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
          
            reader = csv.DictReader(csvfile)
            
            
            employee_names = [row['name'] for row in reader]
            return employee_names

    
    except FileNotFoundError:
        return "Error: The specified CSV file was not found."
    except KeyError:
        return "Error: The column 'name' does not exist in the CSV file."


