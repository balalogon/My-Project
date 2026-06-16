
import os
import json
from datetime import datetime
import re
import math
import traceback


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

# def get_time_difference(start_time,end_time):
#     print(start_time,end_time)
#     start_time = re.sub(".000.*","",start_time)
#     end_time = re.sub(".000.*","",end_time)
#     print(start_time,end_time)
#     t1 = datetime.strptime(start_time[:19], "%Y-%m-%dT%H:%M:%S.%f")
#     t2 = datetime.strptime(end_time[:19], "%Y-%m-%dT%H:%M:%S.%f")
#     delta = t2 - t1
#     return int(delta.total_seconds()/60)

def get_time_difference(start_time, end_time):
    # Slice the first 19 characters to handle both long and short formats
    t1 = datetime.strptime(start_time[:19], "%Y-%m-%dT%H:%M:%S")
    t2 = datetime.strptime(end_time[:19], "%Y-%m-%dT%H:%M:%S")
    
    delta = t2 - t1
    return int(delta.total_seconds() / 60)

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
    # for file_name in os.listdir("./" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            # Prints only text file present in My Folder
            # json_content = get_json("./" + ticket_type + "/" + w + "/"  + file_name)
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
                if (ack_time_delta_in_mins != ''):
                    ack_time_arr.append(ack_time_delta_in_mins)
                if resolution_time_in_hrs != -1:
                    resolution_time_arr.append(resolution_time_in_hrs)
    
    print("CS_Tickets\t" + w + "\t"  + str(percentile(ack_time_arr, 100)) + "\t" + str(percentile(resolution_time_arr,perc)/60))
