
import os
import json
from datetime import datetime
import re
import math

ack_time_arr = {}
resolution_time_arr = {}
root_path = os.path.dirname(os.path.abspath(__file__))

def minutes_to_dhm(minutes):
    days = minutes // (24 * 60)  # Calculate the number of days
    hours = (minutes % (24 * 60)) // 60  # Calculate the remaining hours
    remaining_minutes = minutes % 60  # Calculate the remaining 
    return f"{days} days, {hours} hours, and {remaining_minutes} minutes."


def _sum(arr):
    sum = 0
    for i in arr:
        if i == '':
            i  = 0 
        sum = sum + int(i)
    return(sum)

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
    return int(delta.total_seconds()/60)


ops_members = ['prem.kumar1', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'jeevanandham.r', 'hariharan.r1', 'santhosh.k1', 'sriram.m2', 'diwagar.j', 'RAHUL DHANASEKAR','k.raghavan'];

#print('IssueId,Priority_Name,Reporter,Ops_Resource,Status,EscalationLevel,CreatedDate,Ready_for_USPS,USPS_Pick_Up_Time,Resolution_time,Ack_time_in_mins,Resolution_time_in_hrs');
ticket_type = "usps_cs_emerging_tickets"
#Week_num = ["N","N-1","N-2","N-3","N-4"]
Week_num = ["N-1","N-2","N-3","N-4"]
Week_num = ["N-1"]
week_id = 0
perc = 100

for w in Week_num:
    resolution_time_arr = []
    ack_time_arr = []
    priority_hash = {}

    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            # Prints only text file present in My Folder
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            for issue in json_content["issues"]:
                #print(issue["fields"]["priority"]["name"])
                issueKey = issue["key"]
                reporter = issue["fields"]["reporter"]["displayName"]
                created_date = issue["fields"]["created"]
                status = issue["fields"]["status"]["name"]
                priority = issue["fields"]["priority"]["name"] 
                priority = priority if  priority !=  "Assign Priority" else  "P2 - High"
                if priority not in priority_hash:
                    priority_hash[priority] = []

                ready_for_usps_time_stamp = ""
                prev_time_stamp = ""
                ack_time_delta_in_mins = ""
                usps_touch_time = ""
                resolution_timestamp = ""
                Ops_person = ""
                created_time_stamp = ""
                for history in issue["changelog"]["histories"]:
                    if 1 == 1 :
                        author_name = history["author"]["name"]
                        created_time_stamp = history["created"]
                        for i in history["items"]:
                            if i["toString"] == "Done":
                                resolution_timestamp = created_time_stamp
                if resolution_timestamp != "":
                    resolution_time_arr.append(get_time_difference(created_date,resolution_timestamp))
                    priority_hash[priority] .append(get_time_difference(created_date,resolution_timestamp))
                #print(issueKey+','+priority_Name+','+ reporter+','+Ops_person+','+status+','+escalation_level+','+created_date+','+ready_for_usps_time_stamp+','+usps_touch_time+','+resolution_timestamp+','+str(ack_time_delta_in_mins)+','+str(resolution_time_in_hrs))
                #print(resolution_time_arr)
    # print('| {:10} | {:5} | {:12} | {:12} | {:38}| {:40} |'.format(*["Ticket", "Week", "Priority", "Count","Ack Time(Avg)","Resolution Time(Avg)"]))
    for p in priority_hash:
        # print(p,priority_hash[p])
        print('| {:10} | {:5} | {:12} | {:12} | {:38}| {:40} |'.format(*["CS EMRG", w, p, len(priority_hash[p]),"-",minutes_to_dhm(average(priority_hash[p]))]))


#for esc in ack_time_arr.keys():
#    for pri in ack_time_arr[esc].keys(): 
        #print(esc,pri,ack_time_arr[esc][pri])
#        print("Ack Time :" , esc,pri,percentile(ack_time_arr[esc][pri], perc))
#for esc in resolution_time_arr.keys():
#    for pri in resolution_time_arr[esc].keys(): 
#        print("Resolution Time : " , esc,pri,percentile(resolution_time_arr[esc][pri],perc))