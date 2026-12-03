class Learner:
    def __init__(self, learner_id, name, programme, quiz_mark, learner_type, registered_on):
        self.learner_id = learner_id
        self.name = name
        self.programme = programme
        self.quiz_mark = quiz_mark
        self.learner_type = learner_type
        self.registered_on = registered_on
        
    def valid_mark(mark):
        mark = int(mark)
        if 0 <= mark <= 100:
            return True
        else:
            return False

    def get_status(mark):
        if mark >= 60:
            return "PASS"
        else:
            return "AT RISK"
        
    def calculate_fee(learner_type):
        if learner_type == "Standard":
            return 500

        elif learner_type == "Funded":
            return 250

        return 0 
    
    def calculate_followup_date(registered_on):
        date_object = datetime.strptime(
        registered_on,
        "%Y-%m-%d"
    ) 

import csv

valid_records = []
rejected_records = []

pass_count = 0
risk_count = 0
total_fees = 0

programmes = set()

with open("learners.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        if validate_mark(row["quiz_mark"]):

            mark = int(row["quiz_mark"])

            status = get_status(mark)

            fee = calculate_fee(
                row["learner_type"]
            )

            follow_up = calculate_followup_date(
                row["registered_on"]
            )

            row["status"] = status
            row["fee"] = fee
            row["follow_up"] = follow_up

            valid_records.append(row)

            total_fees += fee

            programmes.add(
                row["programme"]
            )

            if status == "PASS":
                pass_count += 1
            else:
                risk_count += 1

        else:
            rejected_records.append(row)
            
#2.2
APP_RULES = (
    "PASS_MARK = 60",
    "FOLLOW_UP_DAYS = 14"
)
print("Application Rules:")
for rule in APP_RULES:
    print(rule)
    
accepted_learners = [] 

programmes = set()
programmes.add(row["programme"])

from array import array

marks_array = array('i')

print("Total Marks:", sum(marks_array))
print("Number of Marks:", len(marks_array))

name = row["name"]           # String

mark = int(row["quiz_mark"]) # Integer

fee = calculate_fee(
    row["learner_type"]      # Float 
)                            

is_valid = validate_mark(
    row["quiz_mark"]         # Boolean      
)                           

accepted_learners.sort(
    key=lambda learner: learner["mark"],
    reverse=True
)

             
def calculate_status(mark):
    if mark >= 60:
        return "PASS"
    return "AT RISK"

def calculate_fee(learner_type):
    if learner_type == "Standard":
        return 500
    return 250        