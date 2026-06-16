import os
import json
from datetime import datetime
import re
import math
import traceback

priority_resolution_time_arr = {}
root_path = os.path.dirname(os.path.abspath(__file__))

def println(arg1,arg2,arg3,arg4,arg5):
    print('| {:13} | {:13} | {:13} | {:20} | {:35} |'.format(*[arg1, arg2, arg3,arg4,arg5]))

def minutes_to_dhm(minutes):
    days = minutes // (24 * 60)  # Calculate the number of days
    hours = (minutes % (24 * 60)) // 60  # Calculate the remaining hours
    remaining_minutes = minutes % 60  # Calculate the remaining 
    return f"{days} days, {hours} hours, and {remaining_minutes} minutes."

def format_seconds(total_seconds):
    if total_seconds < 0:
        return "Invalid input: time cannot be negative."
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = int(total_seconds % 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"  # Including milliseconds

def average(data):
    if len(data) == 0 :
        return 0
    return sum(data)/len(data)

def get_json(file_name):
    f = open(file_name,encoding="utf8")
    data = json.load(f)
    f.close()
    return data

def get_time_difference(start_time,end_time):
    start_time = re.sub(".000.*","",start_time)
    end_time = re.sub(".000.*","",end_time)
    t1 = datetime.strptime(start_time, "%Y-%m-%dT%H:%M:%S")
    t2 = datetime.strptime(end_time, "%Y-%m-%dT%H:%M:%S")
    delta = t2 - t1
    return int(delta.total_seconds()/60)

ticket_type = "usps_cs_tickets"
Week_num = ["N-1"]
for w in Week_num:
    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            for issue in json_content["issues"]:
                issueKey = issue["key"]
                created_date = issue["fields"]["created"]
                status = issue["fields"]["status"]["name"]
                resolution_timestamp = ""
                for history in issue["changelog"]["histories"]:
                        author_name = history["author"]["name"]
                        created_time_stamp = history["created"]
                        for i in history["items"]:
                            if i["toString"] == "Dev Complete":
                                resolution_timestamp = created_time_stamp
                if resolution_timestamp == "":
                    resolution_time_in_hrs = -1
                else: 
                    try:
                        resolution_time_in_hrs  = get_time_difference(created_date,resolution_timestamp)
                    except:
                        print("Issue in "+issueKey)
                if resolution_time_in_hrs != -1:
                    priority_resolution_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                    priority_resolution_time_arr[issue["fields"]["priority"]["name"]].append(f'{issueKey}:{resolution_time_in_hrs}:{status}')
                    

    print("Time limit : P0 - Critical(4 Hours/240 Mins),P1 - High(1 Day/1440 Mins),P2 - Medium(4 Days/5760 Mins),P3 - Low(10 Days/14400 Mins)")
    print("--------------------------------------------------------------------------------------------------------------")
    println("Ticket","Priority","Ticket Status","SLA Breached Status","Breached Duration")
    print("--------------------------------------------------------------------------------------------------------------")
    for p in priority_resolution_time_arr:
        for p1 in priority_resolution_time_arr[p]:
            if p == "Critical" or p == "P0 - Critical" and int(p1.split(':')[1]) >= 240:
                println(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-240))
            if p == "P1 - High" and int(p1.split(':')[1]) >= 1440:
                println(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-1440))
            if p == "P2 - Medium" and int(p1.split(':')[1]) >= 5760:
                println(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-5760))
            if p == "P3 - Low" and int(p1.split(':')[1]) >= 14400:
                println(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-14400))
    print("--------------------------------------------------------------------------------------------------------------")