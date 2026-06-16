import os
import json
from datetime import datetime
import re
import math
import traceback

priority_resolution_time_arr = {}
priority_ack_time_arr = {}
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

def minutes_to_dhm(minutes):
    days = round(minutes // (24 * 60),2)  # Calculate the number of days
    hours = round((minutes % (24 * 60)),2) // 60  # Calculate the remaining hours
    remaining_minutes = round(minutes % 60,2)  # Calculate the remaining 
    return f"{days} days,{hours} hours,and {remaining_minutes} minutes"

def format_seconds(total_seconds):
    if total_seconds < 0:
        return "Invalid input: time cannot be negative."
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = int(total_seconds % 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"

def average(data):
    if len(data) == 0 :
        return 0
    # print(data)
    return round(sum(data)/len(data),2)

def percentile(data, perc):
    size = len(data)
    # print(sorted(data))
    spliced_arr = sorted(data)[:int(math.ceil((size * perc) / 100)) - 1]
    # print(spliced_arr)
    spliced_arr_sum = _sum(spliced_arr)
    spliced_arr_count = len(spliced_arr)
    if spliced_arr_count == 0:
        spliced_arr_count = 1 
    # print(spliced_arr_sum,spliced_arr_count)
    return round(spliced_arr_sum/spliced_arr_count,2)

def percentile_new(data,perc):
    if len(data) == 0:
        return 0
    sorted_arr =  sorted(data)
    index = math.ceil(len(data) *(perc / 100))
    # print(index,sorted_arr[index])
    return sorted_arr[index]



def get_json(file_name):
    f = open(file_name,encoding="utf8")
    data = json.load(f)
    f.close()
    return data

def get_time_difference(start_time,end_time):
    # print(start_time,end_time)
    start_time = re.sub(".000.*","",start_time)
    end_time = re.sub(".000.*","",end_time)
    t1 = datetime.strptime(start_time, "%Y-%m-%dT%H:%M:%S")
    t2 = datetime.strptime(end_time, "%Y-%m-%dT%H:%M:%S")
    delta = t2 - t1
    # print(int(delta.total_seconds()/60))
    return int(delta.total_seconds()/60)

ops_members = ['j.prasanna', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'rahul.d', 'hariharan.r1', 'harrysingh.m1', 'harish.g1',  'senthil.kumar1','sriram.m2', 'keerthivasan.m','anush.j','dilipganesh.p','manipradhapan.r','rajkumar.r','nirmalkumar.n','thanga.k1','bigdata.support',"RAHUL DHANASEKAR",'bigdata.support']
#print('IssueId,Priority_Name,Reporter,Ops_Resource,Status,EscalationLevel,CreatedDate,Ready_for_USPS,USPS_Pick_Up_Time,Resolution_time,Ack_time_in_mins,Resolution_time_in_hrs');
ticket_type = "usps_cs_tickets"
Week_num = ["N","N-1","N-2","N-3","N-4"]
Week_num = ["N-1","N-2","N-3","N-4"]
Week_num = ["N-1"]
week_id = 0
perc = 90
tot= 0
#print("Week_Num\tAck_time\tResponseTime")
#print("Ticket,USPS Person, Ack Time in Min, Resolution Time in Min")
for w in Week_num:
    resolution_time_arr = []
    resolution_time_arr_temp = []
    ack_time_arr = []
    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            # Prints only text file present in My Folder
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            for issue in json_content["issues"]:
                tot += 1
                issueKey = issue["key"]
                # print("issueKey: "+issueKey)
                reporter = issue["fields"]["reporter"]["displayName"]
                created_date = issue["fields"]["created"]
                status = issue["fields"]["status"]["name"]
                ready_for_usps_time_stamp = ""
                prev_time_stamp = ""
                ack_time_delta_in_mins = ""
                usps_touch_time = ""
                resolution_timestamp = ""
                Ops_person = ""
                for history in issue["changelog"]["histories"]:
                    if 1 == 1 :
                        author_name = history["author"]["name"]
                        #print("author_name: "+author_name)
                        created_time_stamp = history["created"]
                        if prev_time_stamp == "":
                            prev_time_stamp = created_time_stamp
                        if author_name in ops_members:
                            #print(author_name + "  OP Author" , prev_time_stamp, created_time_stamp)
                            if ack_time_delta_in_mins == "":
                                ack_time_delta_in_mins = get_time_difference(prev_time_stamp,created_time_stamp)
                                #print("issueKey: "+issueKey+" -- ack_time_delta_in_mins: "+str(ack_time_delta_in_mins))
                                ready_for_usps_time_stamp = prev_time_stamp
                                usps_touch_time = created_time_stamp
                                Ops_person = author_name
                        for i in history["items"]:
                            #print("Prasanna: "+str(i["toString"]))
                            if i["toString"] == "Dev Complete":
                                resolution_timestamp = created_time_stamp
                        prev_time_stamp = created_time_stamp
                if resolution_timestamp == "":
                    resolution_time_in_hrs = -1
                else: 
                    try:
                        resolution_time_in_hrs  = get_time_difference(usps_touch_time,resolution_timestamp)
                    except:
                        print("Issue in "+issueKey)
                        #print("Start Time: "+usps_touch_time)
                        #print("End Time: "+resolution_timestamp)
                        #print(traceback.format_exc())
                #print(issueKey+','+Ops_person+','+str(ack_time_delta_in_mins)+','+str(resolution_time_in_hrs))
                #print(issueKey+','+priority_Name+','+ reporter+','+Ops_person+','+status+','+escalation_level+','+created_date+','+ready_for_usps_time_stamp+','+usps_touch_time+','+resolution_timestamp+','+str(ack_time_delta_in_mins)+','+str(resolution_time_in_hrs))
                if (ack_time_delta_in_mins != ''):
                    ack_time_arr.append(ack_time_delta_in_mins)
                    priority_ack_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                    priority_ack_time_arr[issue["fields"]["priority"]["name"]].append(ack_time_delta_in_mins)
                if resolution_time_in_hrs != -1:
                    resolution_time_arr.append(resolution_time_in_hrs)
                    priority_resolution_time_arr.setdefault(issue["fields"]["priority"]["name"],[])
                    priority_resolution_time_arr[issue["fields"]["priority"]["name"]].append(resolution_time_in_hrs)

                    # print(f'{issueKey}:{resolution_time_in_hrs}')

    # print(len(ack_time_arr))
    # print(len(resolution_time_arr))
    # print(tot)
    # print('| {:23} | {:^8} | {:>8} | {:<12} |'.format(*["CS_Tickets_Percentile", w, minutes_to_dhm(percentile_new(ack_time_arr, perc)), minutes_to_dhm(percentile_new(resolution_time_arr,perc))]))
    # print('| {:23} | {:^8} | {:>8} | {:<12} |'.format(*["CS_Tickets_Percentile", w, minutes_to_dhm(percentile(ack_time_arr, perc)), minutes_to_dhm(percentile(resolution_time_arr,perc))]))
    # print('| {:23} | {:^8} | {:>12} | {:<12} |'.format(*["CS_Tickets_Average", w, minutes_to_dhm(average(ack_time_arr)), minutes_to_dhm(average(resolution_time_arr))]))
    print("Total CS Tickets :")
    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
    print('| {:32} | {:8} | {:8} | {:43} | {:45} |'.format(*["Tickets", "Week","Count","MTTA(mins)", "MTTR(hrs)"]))
    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
    print('| {:32} | {:8} | {:8} | {:43} | {:45} |'.format(*["CS_Tickets_Percentile(90th)", w,len(resolution_time_arr),f"{percentile_new(ack_time_arr, perc)}({minutes_to_dhm(percentile_new(ack_time_arr, perc))})", f"{round(percentile_new(resolution_time_arr,perc)/60,2)}({minutes_to_dhm(percentile_new(resolution_time_arr,perc))})"]))
    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
    print('| {:32} | {:8} | {:8} | {:43} | {:45} |'.format(*["CS_Tickets_Percentile(90th Mean)", w,len(resolution_time_arr), f"{percentile(ack_time_arr, perc)}({minutes_to_dhm(percentile(ack_time_arr, perc))})", f"{round(percentile(resolution_time_arr,perc)/60,2)}({minutes_to_dhm(percentile(resolution_time_arr,perc))})"]))
    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
    print('| {:32} | {:8} | {:8} | {:43} | {:45} |'.format(*["CS_Tickets_Average", w,len(resolution_time_arr), f"{average(ack_time_arr)}({minutes_to_dhm(average(ack_time_arr))})", f"{round(average(resolution_time_arr)/60,2)}({minutes_to_dhm(average(resolution_time_arr))})"]))
    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
    # print(resolution_time_arr)
    # print(len(resolution_time_arr))
    print("Priority Wise CS Tickets:")
    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
    print('| {:32} | {:12} | {:6} | {:43} | {:43} |'.format(*["Tickets", "Priority","Count","MTTA(mins)", "MTTR(hrs)"]))
    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
    for p in priority_resolution_time_arr:
        for a in priority_ack_time_arr:
            if p == a:
                    print('| {:32} | {:12} | {:6} | {:43} | {:43} |'.format(*["CS_Tickets_Average", p,len(priority_resolution_time_arr[p]), f"{average(priority_ack_time_arr[a])}({minutes_to_dhm(average(priority_ack_time_arr[a]))})", f"{round(average(priority_resolution_time_arr[p])/60,2)}({minutes_to_dhm(average(priority_resolution_time_arr[p]))})"]))
                    print("--------------------------------------------------------------------------------------------------------------------------------------------------------")
                    # print(priority_resolution_time_arr[p],len(priority_resolution_time_arr[p]))

#for esc in ack_time_arr.keys():
#    for pri in ack_time_arr[esc].keys(): 
        #print(esc,pri,ack_time_arr[esc][pri])
#        print("Ack Time :" , esc,pri,percentile(ack_time_arr[esc][pri], perc))
#for esc in resolution_time_arr.keys():
#    for pri in resolution_time_arr[esc].keys(): 
#        print("Resolution Time : " , esc,pri,percentile(resolution_time_arr[esc][pri],perc))