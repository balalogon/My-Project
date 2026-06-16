import os
import json
from datetime import datetime
import re
import math

priority_resolution_time_arr = {}
root_path = os.path.dirname(os.path.abspath(__file__))

def _sum(arr):
    sum = 0
    for i in arr:
        if i == '':
            i  = 0 
        sum = sum + int(i)
    return(sum)

def minutes_to_dhm(minutes):
    days = round(minutes // (24 * 60),2)  # Calculate the number of days
    hours = round((minutes % (24 * 60)),2) // 60  # Calculate the remaining hours
    remaining_minutes = round(minutes % 60,2)  # Calculate the remaining 
    return f"{days} days,{hours} hours,and {remaining_minutes} minutes"

def average(data):
    if len(data) == 0 :
        return 0
    return sum(data)/len(data)

def percentile(data, perc):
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
    return int(delta.total_seconds()/60) #returning minutes


ops_members = ['j.prasanna', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'rahul.d', 'hariharan.r1', 'harrysingh.m1', 'harish.g1',  'senthil.kumar1','sriram.m2', 'keerthivasan.m','anush.j','dilipganesh.p','manipradhapan.r','rajkumar.r','nirmalkumar.n','thanga.k1','bigdata.support',"RAHUL DHANASEKAR",'bigdata.support']
ticket_type = "usps_bigdata_tickets"
Week_num = ["N-1"]
perc = 90
for w in Week_num:
    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            for issue in json_content["issues"]:
                created_date = issue["fields"]["created"]
                status = issue["fields"]["status"]["name"]
                resolution_timestamp = ""
                for history in issue["changelog"]["histories"]:
                    created_time_stamp = history["created"]
                    for i in history["items"]:
                        if i["toString"] == "DONE" or i["toString"] == "Done":
                            resolution_time_in_hrs  = get_time_difference(created_date,created_time_stamp)

                if resolution_time_in_hrs != -1:
                    priority_resolution_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                    priority_resolution_time_arr[issue["fields"]["priority"]["name"]].append(resolution_time_in_hrs)

    for p in priority_resolution_time_arr:
         print('| {:10} | {:5} | {:12} | {:12} | {:38}| {:40} |'.format(*["Bigdata", w, p,len(priority_resolution_time_arr[p]),"-",minutes_to_dhm(average(priority_resolution_time_arr[p]))]))
