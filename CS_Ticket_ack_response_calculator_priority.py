import os
import json
from datetime import datetime
import re
import math
import traceback

priority_resolution_time_arr = {}
priority_ack_time_arr = {}
ticket_id = []
ticket_id_ack = []
root_path = os.path.dirname(os.path.abspath(__file__))

def minutes_to_dhm(minutes):
    days = round(minutes // (24 * 60),2)  # Calculate the number of days
    hours = round((minutes % (24 * 60)),2) // 60  # Calculate the remaining hours
    remaining_minutes = round(minutes % 60,2)  # Calculate the remaining 
    return f"{days} days,{hours} hours,and {remaining_minutes} minutes"

def _sum(arr):
    sum = 0
    for i in arr:
        if i == '':
            i  = 0 
        sum = sum + int(i)
    return(sum)

def average(data):
    if len(data) == 0 :
        return 0
    return sum(data)/len(data)

def percentile(data, perc=90):
    size = len(data)
    spliced_arr = sorted(data)[:int(math.ceil((size * perc) / 100)) - 1]
    spliced_arr_sum = _sum(spliced_arr)
    spliced_arr_count = len(spliced_arr)
    if spliced_arr_count == 0:
        spliced_arr_count = 1 
    return spliced_arr_sum/spliced_arr_count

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

ops_members = ['balaji.k','mirza.n1', 'siva.sm', 'v.manole', 'sudharsan.s','seshan.g','g.shankar1','gowthamram.s', 'rahul.d', 'hariharan.r1', 'harish.g1', 'sriram.m2', 'keerthivasan.m','anush.j','dilipganesh.p','manipradhapan.r','rajkumar.r','nirmalkumar.n','bigdata.support',"RAHUL DHANASEKAR"]
ticket_type = "usps_cs_tickets"
Week_num = ["N","N-1","N-2","N-3","N-4"]
Week_num = ["N-1","N-2","N-3","N-4"]
Week_num = ["N-1"]
week_id = 0
perc = 90
for w in Week_num:
    resolution_time_arr = []
    ack_time_arr = []
    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            count = 0
            for issue in json_content["issues"]:
                issueKey = issue["key"]
                reporter = issue["fields"]["reporter"]["displayName"]
                created_date = issue["fields"]["created"]
                status = issue["fields"]["status"]["name"]
                for history in issue["changelog"]["histories"][::-1]:
                        created_time_stamp = history["created"]
                        for i in history["items"]:
                            # print(i["field"],i["toString"])
                            if i["field"] == "First Acknowledgement Time" and status in ["Dev Complete","Closed","Resolved"] and issueKey not in ticket_id_ack:
                                print(issueKey)
                                ticket_id_ack.append(issueKey)
                                ack_time_arr = get_time_difference(created_date,created_time_stamp)
                                print(ack_time_arr)
                                priority_ack_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                                priority_ack_time_arr[issue["fields"]["priority"]["name"]].append(ack_time_arr)
                                print(ack_time_arr,issueKey)
                            if i["toString"] == "Dev Complete" and status in ["Dev Complete","Closed","Resolved"] and issueKey not in ticket_id :
                                print(issueKey)
                                ticket_id.append(issueKey)
                                resolution_time_arr  = get_time_difference(created_date,created_time_stamp)
                                priority_resolution_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                                priority_resolution_time_arr[issue["fields"]["priority"]["name"]].append(resolution_time_arr)
                                
    print(priority_ack_time_arr)
    print(priority_resolution_time_arr)
    print('----------------------------------------------------------------------------------------------------------------------------------------')
    print('| {:10} | {:5} | {:12} | {:12} | {:38}| {:40} |'.format(*["Ticket", "Week", "Priority", "Ticket count","Ack Time","Resolution Time"]))
    print('----------------------------------------------------------------------------------------------------------------------------------------')
    for p in priority_resolution_time_arr:
        for a in priority_ack_time_arr:
            if p == a:
                print('| {:10} | {:5} | {:12} | {:12} | {:38}| {:40} |'.format(*["CS(Avg)", w, p, len(priority_ack_time_arr[a]),minutes_to_dhm(percentile(priority_ack_time_arr[a])),minutes_to_dhm(percentile(priority_resolution_time_arr[p]))]))
                # print('| {:10} | {:5} | {:12} | {:12} | {:38}| {:40} |'.format(*["CS(Avg)", w, p, len(priority_resolution_time_arr[p]),average(priority_ack_time_arr[a]),average(priority_resolution_time_arr[p])]))
                # print(len(priority_resolution_time_arr[p]))
                # print(priority_resolution_time_arr[p])

