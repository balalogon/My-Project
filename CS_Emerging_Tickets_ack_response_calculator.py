import os
import json
from datetime import datetime
import re
import math

ack_time_arr = {}
resolution_time_arr = {}
root_path = os.path.dirname(os.path.abspath(__file__))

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

#ops_members = ['prem.kumar1', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'jeevanandham.r', 'hariharan.r1', 'santhosh.k1', 'sriram.m2', 'diwagar.j', 'RAHUL DHANASEKAR','k.raghavan'];
#ops_members = ['j.prasanna', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'rahul.d', 'hariharan.r1', 'harrysingh.m1', 'harish.g1',  'senthil.kumar1','sriram.m2', 'diwagar.j', 'RAHUL DHANASEKAR','ram.prakash1','anush.j','dilipganesh.p','manipradhapan.r','rajkumar.r','swami.n1','bigdata.support'];
ops_members = ['j.prasanna', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'rahul.d', 'hariharan.r1', 'harrysingh.m1', 'harish.g1',  'senthil.kumar1','sriram.m2', 'keerthivasan.m','anush.j','dilipganesh.p','manipradhapan.r','rajkumar.r','nirmalkumar.n','thanga.k1','bigdata.support',"RAHUL DHANASEKAR",'bigdata.support']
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
    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            # Prints only text file present in My Folder
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            for issue in json_content["issues"]:
                issueKey = issue["key"]
                reporter = issue["fields"]["reporter"]["displayName"]
                created_date = issue["fields"]["created"]
                status = issue["fields"]["status"]["name"]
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
                #print(issueKey+','+ Ops_person+', '+str(resolution_time_arr))
                #print(resolution_time_arr)
    #print("Type\tWeek_Num\tAck_time\tResponseTime")
    #print("CS Emerging tickets|\t" + w + "|\t"  +'0'+ "|\t" + str(percentile(resolution_time_arr,perc)/60))
    print('| {:30} | {:^8} | {:>8} | {:<12} |'.format(*["Type", "Week_Num", "Ack_time", "ResponseTime"]))
    print('| {:30} | {:^8} | {:>8} | {:<12} |'.format(*["CS Emerging tickets Average", w, 0, format_seconds(average(resolution_time_arr))]))
    print('| {:30} | {:^8} | {:>8} | {:<12} |'.format(*["CS Emerging tickets Percentile", w, 0, format_seconds(percentile(resolution_time_arr,perc))]))
#for esc in ack_time_arr.keys():
#    for pri in ack_time_arr[esc].keys(): 
        #print(esc,pri,ack_time_arr[esc][pri])
#        print("Ack Time :" , esc,pri,percentile(ack_time_arr[esc][pri], perc))
#for esc in resolution_time_arr.keys():
#    for pri in resolution_time_arr[esc].keys(): 
#        print("Resolution Time : " , esc,pri,percentile(resolution_time_arr[esc][pri],perc))