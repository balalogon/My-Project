import os
import re
import math
import json
from dateutil import parser
from datetime import datetime

dates_arr = []
ticket_id = []
ticket_id_ack = []
ticket_id_engg = []
ticket_id_full_engg = []
priority_ack_time_arr = {}
engg_resolution_time_arr = {}
priority_resolution_time_arr = {}
engg_resolution_full_time_arr = {}
root_path = os.path.dirname(os.path.abspath(__file__))

def sort_dates(dates):
    sorted_dates = sorted(dates, key=parser.parse)
    print("\n")
    print(f"\033[1m ::::: The Below Details Displayed With Date Range of {sorted_dates[0]} to {sorted_dates[-1]} :::::\033[0m")
    print("\n")

def minutes_to_dhm(minutes):
    days = round(minutes // (24 * 60),2)  # Calculate the number of days
    hours = round((minutes % (24 * 60)),2) // 60  # Calculate the remaining hours
    remaining_minutes = round(minutes % 60,2)  # Calculate the remaining 
    return f"{days} days,{hours} hours,and {remaining_minutes} minutes"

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

def println_breached(arg1,arg2,arg3,arg4,arg5,arg6):
    print('| {:13} | {:13} | {:13} | {:20} | {:35} | {:20} |'.format(*[arg1, arg2, arg3,arg4,arg5,arg6]))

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

def println(arg1,arg2,arg3,arg4,arg5,arg6,arg7):
    return ('| {:13} | {:28} | {:28} | {:10} | {:13} | {:16} | {:13} |'.format(*[arg1, arg2, arg3,arg4,arg5,arg6,arg7]))

def basic_details():
    ops_members = ['bigdata.support','anush.j','swami.n1','manipradhapan.r','dilipganesh.p','rajkumar.r']
    ticket_type = "usps_bigdata_tickets"
    flc = 0
    esc = 0
    resolution_time_arr = []
    json_content = get_json(root_path+"/" + ticket_type + "/" + "N-1" + "/"  + "0.json")            
    for issue in json_content["issues"]:
        issueKey = issue["key"]
        created_date = issue["fields"]["created"]
        status = issue["fields"]["status"]["name"]
        for history in issue["changelog"]["histories"][::-1]:
                created_time_stamp = history["created"]
                author_name = history["author"]["name"]
                dates_arr.append(created_time_stamp)
                for i in history["items"]:
                    if i["toString"] in ["DONE"] and status in ["DONE"] and issueKey not in ticket_id and author_name in ops_members:
                        ticket_id.append(issueKey)
                        resolution_time_arr  = get_time_difference(created_date,created_time_stamp)
                        priority_resolution_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                        priority_resolution_time_arr[issue["fields"]["priority"]["name"]].append(resolution_time_arr)
                    if i["toString"] in ["DONE"] and status in ["DONE"] and issueKey not in ticket_id_full_engg and author_name not in ops_members:
                        # print(f"{i['toString']}--{issueKey}--{author_name}")
                        ticket_id_full_engg.append(issueKey)
                        engg_full_res  = get_time_difference(created_date,created_time_stamp)
                        engg_resolution_full_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                        engg_resolution_full_time_arr[issue["fields"]["priority"]["name"]].append(engg_full_res)

    # print(priority_resolution_time_arr)
    # print(engg_resolution_time_arr)
    # print(engg_resolution_full_time_arr)

    sort_dates(dates_arr)
    print('-' * 29)
    print("| USPS Resolution Time      |")
    print('-' * 89)
    print('| {:10} | {:12} | {:14} | {:40} |'.format(*["Ticket", "Priority", "count(FLC)","Resolution Time(Avg)"]))
    print('-' * 89)
    for p in priority_resolution_time_arr:
        flc += len(priority_resolution_time_arr[p])
        print('| {:10} | {:12} | {:14} | {:40} |'.format(*["BD", p, len(priority_resolution_time_arr[p]),minutes_to_dhm(average(priority_resolution_time_arr[p]))]))
    print('-' * 89)
    print(f"TOTAL FLC TICKET COUNT: {flc}")
    print('-' * 89)
    print('\n')
    print('-' * 29)
    print("| Escalated Resolution Time |")
    print('-' * 89)
    print('| {:10} | {:12} | {:14} | {:40} |'.format(*["Ticket","Priority", "count(ESC)","Resolution Time(Avg)"]))
    print('-' * 89)
    for e in engg_resolution_full_time_arr:
        esc += len(engg_resolution_full_time_arr[e])
        print('| {:10} | {:12} | {:14} | {:40} |'.format(*["BD", e, len(engg_resolution_full_time_arr[e]),minutes_to_dhm(average(engg_resolution_full_time_arr[e]))]))
    print('-' * 89)
    print(f"TOTAL ESC TICKET COUNT: {esc}")
    print('-' * 89)
    print('\n')

def breached_details():
    priority_resolution_time_arr = {}
    ticket_type = "usps_bigdata_tickets"
    json_content = get_json(root_path+"/" + ticket_type + "/" + "N-1" + "/"  + "0.json")
    for issue in json_content["issues"]:
        issueKey = issue["key"]
        created_date = issue["fields"]["created"]
        status = issue["fields"]["status"]["name"]
        resolution_timestamp = ""
        for history in issue["changelog"]["histories"]:
                created_time_stamp = history["created"]
                for i in history["items"]:
                    if i["toString"] == "DONE":
                        resolution_timestamp = created_time_stamp
                        author_name = history["author"]["name"]
        if resolution_timestamp == "":
            resolution_time_in_hrs = -1
        else: 
            try:
                resolution_time_in_hrs  = get_time_difference(created_date,resolution_timestamp)
            except:
                print("Issue in "+issueKey)
        if resolution_time_in_hrs != -1:
            priority_resolution_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
            priority_resolution_time_arr[issue["fields"]["priority"]["name"]].append(f'{issueKey}:{resolution_time_in_hrs}:{status}:{author_name}')
        
    print('-' * 25)
    print("BD Breached Tickets :   |")
    print('-' * 133)          
    print("Time limit : P0 - Critical(4 Hours/240 Mins),P1 - High(1 Day/1440 Mins),P2 - Medium(4 Days/5760 Mins),P3 - Low(10 Days/14400 Mins)  |")
    print('-' * 133)    
    println_breached("Ticket","Priority","Ticket Status","SLA Breached Status","Breached Duration","Assignee")
    print('-' * 133)    
    for p in priority_resolution_time_arr:
        for p1 in priority_resolution_time_arr[p]:
            if p == "Critical" or p == "P0 - Critical" and int(p1.split(':')[1]) >= 240:
                println_breached(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-240),p1.split(':')[3])
            if p == "P1 - High" and int(p1.split(':')[1]) >= 1440:
                println_breached(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-1440),p1.split(':')[3])
            if p == "P2 - Medium" and int(p1.split(':')[1]) >= 5760:
                println_breached(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-5760),p1.split(':')[3])
            if p == "P3 - Low" and int(p1.split(':')[1]) >= 14400:
                println_breached(p1.split(':')[0],p,p1.split(':')[2],"Yes",minutes_to_dhm(int(p1.split(':')[1])-14400),p1.split(':')[3])
    print('-' * 133)
    print('\n')

def ageing_details():
    ticket_type = "usps_bigdata_tickets"
    temp = {}
    json_content = get_json(root_path+"/" + ticket_type + "/" + "N-1" + "/"  + '0.json')
    for issue in json_content["issues"]:
        temp1 = ""
        for history in issue["changelog"]["histories"]:
            for i in history["items"]:
                if ticket_type == "usps_bigdata_tickets" and i["field"]=="status" and i["fieldtype"] == "jira"and i["toString"] in ["Prioritized","In Progress","Blocked","Open","UAT"] and issue["fields"]["status"]["name"] not in ["DONE"] :
                    temp1 = println(issue["key"],issue["fields"]["created"],history["created"],str(timestamp_difference(issue["fields"]["created"])[0])+" days",i["toString"],history["author"]["name"],issue["fields"]["priority"]["name"])
        if temp1 != "":
            temp.setdefault(ticket_type,[])
            temp[ticket_type].append(temp1) 

    print('-' * 22)
    print("BD Ageing Tickets :  |")
    print('-' * 143)
    print(println("Ticket", "Created", "Last Updated","Ageing","Status","Assignee","Priority"))
    print('-' * 143)
    for ticket_details in temp["usps_bigdata_tickets"]:
        print(ticket_details) 
    print('-' * 143)

basic_details()
breached_details()
ageing_details()