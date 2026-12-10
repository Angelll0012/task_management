from datetime import datetime

# check whether the task title is valid
def validate_task_title(title):
  
    if len(title.strip()) == 0:
        return False
    else:
        return True


# check whether the task description is valid
def validate_task_description(description):
    
    if len(description.strip()) == 0:
        return False
    else:
        return True


# Check whether the due date is valid
def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True

    except ValueError:
        return False
