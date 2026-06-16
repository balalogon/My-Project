import os
import json
from datetime import datetime
from dateutil import parser


root_path = os.path.dirname(os.path.abspath(__file__))
dates_arr = []

def sort_dates(dates):
    sorted_dates = sorted(dates, key=parser.parse)
    return sorted_dates

def timestamp_difference(input_timestamp):
    input_time = datetime.strptime(input_timestamp, "%Y-%m-%dT%H:%M:%S.%f%z")
    current_time = datetime.now(input_time.tzinfo)
    difference = input_time - current_time
    difference = abs(difference)
    days = difference.days
    seconds = difference.seconds
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    seconds = seconds % 60
    return days, hours, minutes, seconds

def get_json(file_name):
    f = open(file_name,encoding="utf8")
    data = json.load(f)
    f.close()
    return data

def println(arg1,arg2,arg3,arg4,arg5,arg6,arg7):
    return ('| {:13} | {:28} | {:28} | {:10} | {:13} | {:16} | {:13} |'.format(*[arg1, arg2, arg3,arg4,arg5,arg6,arg7]))

ticket_types = ["usps_cs_tickets","usps_cs_emerging_tickets","usps_bigdata_tickets"]
temp = {}
dt = ""

Week_num = ["N-1"]
for ticket_type in ticket_types:
    for w in Week_num:
        for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
            if file_name.endswith(".json"):
                json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
                for issue in json_content["issues"]:
                    temp1 = ""
                    for history in issue["changelog"]["histories"]:
                        for i in history["items"]:
                            if ticket_type == "usps_cs_tickets" and i["field"]=="status" and i["fieldtype"] == "jira" and issue["fields"]["status"]["name"] not in ["Dev Complete","Closed","Resolved"] and i["toString"] in ["In Progress","Code Review","Open"] :
                                temp1 = println(issue["key"],issue["fields"]["created"],history["created"],str(timestamp_difference(issue["fields"]["created"])[0])+" days",i["toString"],history["author"]["name"],issue["fields"]["priority"]["name"])
                                dates_arr.append(history["created"])
                    if temp1 != "":
                        temp.setdefault(ticket_type,[])
                        temp[ticket_type].append(temp1) 

date_range = sort_dates(dates_arr)
print("\n")
print(f"\033[1m ::::: The Below Details Displayed With Date Range of {date_range[0]} to {date_range[-1]} :::::\033[0m")
print("\n")
for ticket_type in temp:
    if ticket_type == "usps_cs_tickets":
        print("-----------------------------------------------------------------------------------------------------------------------------------------------")
        print("Ageing CS Tickets :")
        print("-----------------------------------------------------------------------------------------------------------------------------------------------")
        print(println("Ticket", "Created", "Last Updated","Ageing","Status","Assignee","Priority"))
        print("-----------------------------------------------------------------------------------------------------------------------------------------------")
        for ticket_details in temp[ticket_type]:
            print(ticket_details) 