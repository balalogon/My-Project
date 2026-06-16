import os 
import sys
import csv
from subprocess import PIPE, Popen, STDOUT
import json
from datetime import datetime
import re
import math
import time
from datetime import date,timedelta
from pathlib import Path

root_path = os.path.dirname(os.path.abspath(__file__))

def _sum(arr):
    sum = 0
    for i in arr:
        sum = sum + i
    return(sum)

def percentile(data, perc):
    size = len(data)
    spliced_arr = sorted(data)[:int(math.ceil((size * perc) / 100)) - 1]
    spliced_arr_sum = _sum(spliced_arr)
    spliced_arr_count = len(spliced_arr)
    if spliced_arr_count == 0:
        spliced_arr_count = 1 
    return spliced_arr_sum/spliced_arr_count

def pd_analyze(week_num,start_date,end_date,file_name):
    ack_time_arr = {}
    resolution_time_arr = {}
    ack_time_arr = []
    resolution_time_arr = [] 
    big_data_count = 0
    with open(root_path+'/'+file_name, encoding="utf8") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        next(csv_reader)

        #distinct_usps_names = ['GowthamRam', 'Sriram Mangaleswaran', 'Rahul D', 'Hariharan Rajadurai','Manipradhapan Rajagopal','Rajkumar R','DilipGanesh','Anush Joel','Keerthivasan.M','Nirmalkumar N']
        distinct_usps_names = ['Mirza Nazia Fathema','mirza nazia fathema','gowthamram', 'sriram mangaleswaran','sudharsan sugumar', 'rahul d', 'hariharan rajadurai','manipradhapan rajagopal','dilipganesh','rajkumar r','Rajkumar R','DilipGanesh','anush joel','GowthamRam', 'Sriram Mangaleswaran', 'Rahul D', 'Hariharan Rajadurai','Manipradhapan Rajagopal','Rajkumar R','DilipGanesh','Anush Joel','Keerthivasan.M','Nirmalkumar N','Sudharsan Sugumar']
        distinct_names = []

        count_of_tickets = 0
        seconds_to_ack = 0
        seconds_to_resolve = 0 
        dev_escalation_tickets = 0
        auto_escalation_count = 0 
        gpv2_count = 0
        missed_ack = []
        for cols in csv_reader:
            if cols[0] == '#':
                continue

            time_to_ack = cols[7]
            if time_to_ack == '':
                time_to_ack = 0 
            time_to_resolve = cols[8]
            if time_to_resolve == '':
                time_to_resolve = 0
            #print(cols[1],service_name,time_to_ack,time_to_resolve)
                
            service_name = cols[3]
            print(service_name)
            if service_name.find('ACM-Team') != -1 or service_name.find('CDM-Team') != -1 or service_name.find('Data API V4') != -1 or service_name.find('Ecom C360 ETL') != -1 or service_name.find('Tableau-Dashboard-Monitoring') != -1 :
                big_data_count += 1
            else :
                gpv2_count += 1
            count_of_tickets += 1 
            seconds_to_ack += int(time_to_ack)
            seconds_to_resolve += int(time_to_resolve)
            ack_time_arr.append(int(time_to_ack))
            resolution_time_arr.append(int(time_to_resolve))
                 
            if cols[6] not in distinct_usps_names:
                dev_escalation_tickets += 1 

        print("Total PD Count: "+str(count_of_tickets))
        print("GPV2 PD Count: "+str(gpv2_count))
        print("Big Data PD Count: "+str(big_data_count))
        perc = 95 
        weeks[week_num]["num_of_pds"] = count_of_tickets
        weeks[week_num]['avg_time_to_ack_in_mins'] = seconds_to_ack / (count_of_tickets * 60)
        weeks[week_num]['avg_time_to_resolution_in_mins'] = seconds_to_resolve / (count_of_tickets * 60)
        weeks[week_num]['dev_escalated_tickets'] = dev_escalation_tickets
        weeks[week_num]['percentile'] = {}
        weeks[week_num]['percentile'][100] = {}
        weeks[week_num]['percentile'][95] = {}
        weeks[week_num]['percentile'][90] = {}
        weeks[week_num]['percentile'][75] = {}
        weeks[week_num]['percentile'][100]['avg_time_to_ack_in_secs'] = percentile(ack_time_arr,100 )
        weeks[week_num]['percentile'][95]['avg_time_to_ack_in_secs'] = percentile(ack_time_arr,95 )
        weeks[week_num]['percentile'][90]['avg_time_to_ack_in_secs'] = percentile(ack_time_arr,90 )
        weeks[week_num]['percentile'][75]['avg_time_to_ack_in_secs'] = percentile(ack_time_arr,75 )
        weeks[week_num]['percentile'][100]['avg_time_to_resolution_in_mins'] = percentile(resolution_time_arr,100)/60
        weeks[week_num]['percentile'][95]['avg_time_to_resolution_in_mins'] = percentile(resolution_time_arr,95)/60
        weeks[week_num]['percentile'][90]['avg_time_to_resolution_in_mins'] = percentile(resolution_time_arr,90)/60
        weeks[week_num]['percentile'][75]['avg_time_to_resolution_in_mins'] = percentile(resolution_time_arr,75)/60
    
def get_date_ranges():
    incr = 0
    dt = datetime.now()
    #print('Datetime is:', dt)
    #print('Weekday is:', dt.isoweekday())
    start_of_week = dt  + timedelta(days= -(dt.isoweekday()) - 2 )
    end_of_week = start_of_week + timedelta(days=6)
    #print(start_of_week)
    #print(end_of_week)
    if incr not in weeks:
        weeks[incr] = {}
    weeks[incr]['start_of_week']  = start_of_week.strftime("%Y-%m-%d")
    weeks[incr]['end_of_week']  = end_of_week.strftime("%Y-%m-%d")

    while incr > -4:
        incr -= 1
        start_of_week = start_of_week  + timedelta(days= -(7))
        end_of_week = start_of_week + timedelta(days=6)
        if incr not in weeks:
            weeks[incr] = {}
        weeks[incr]['start_of_week']  = start_of_week.strftime("%Y-%m-%d")
        weeks[incr]['end_of_week']  = end_of_week.strftime("%Y-%m-%d")

def get_max(value_arr):
    max = 0
    for i in value_arr:
        if max < i:
            max = i
    #print(value_arr,max)
    return max

weeks = {}
get_date_ranges()
arg1 = ''
if len(sys.argv) > 1:
    arg1 = sys.argv[1]
for w in weeks:
    if (w == -1):
        #print(weeks[w]['start_of_week'],weeks[w]['end_of_week'])
        if arg1 == '':
            #LastWeek
            file_name = "pd_alerts_dump/temp_" + str(weeks[w]['start_of_week']) + "_" + weeks[w]['end_of_week'] +  ".csv"
        elif arg1 == 'YTD':
            #YearToDate
            weeks[w]['start_of_week']  = "2024-01-01"
            file_name = "pd_alerts_dump/temp.csv"
        else :
            #get filename from argument
            file_name = arg1
            arg1 = Path(arg1).stem
            filearr = arg1.split("_")
            weeks[w]['start_of_week']  = filearr[1]
            weeks[w]['end_of_week'] = filearr[2]
            #print("Start: " +weeks[-1]['start_of_week'])
            #print("End: " +weeks[-1]['end_of_week'] )
        #print(file_name)
    #if not os.path.exists(file_name):
        #download_file(weeks[w]['start_of_week'],weeks[w]['end_of_week'],file_name)
    #else:
    #    print("Reusing File : " + file_name)
        pd_analyze(w,weeks[w]['start_of_week'],weeks[w]['end_of_week'],file_name)

num_of_pds = []
avg_time_to_ack = []
dev_escalated_tickets = []
start_of_week = []
avg_time_to_resolution_in_mins = []

perc = 95
week_num_list = [0,-1,-2,-3,-4]
week_num_list = [-1]

for w in week_num_list:
    start_of_week.append(weeks[w]['start_of_week'])
    num_of_pds.append(weeks[w]['num_of_pds'])
    dev_escalated_tickets.append(weeks[w]['dev_escalated_tickets'])
    avg_time_to_ack.append(weeks[w]['percentile'][perc]['avg_time_to_ack_in_secs'])
    avg_time_to_resolution_in_mins.append(weeks[w]['percentile'][perc]['avg_time_to_resolution_in_mins'])
        
perc = 95
print("Week Start Date\tWeek End Date\tNum of PDs\tL1 Resolved\tAck time in seconds (" + str(perc) + " Percentile)\tResolution time in mins (" + str(perc) + " Percentile)")

for w in week_num_list:
    l1_pds = weeks[w]['num_of_pds'] -   weeks[w]['dev_escalated_tickets']
    l1_pds_percentage = l1_pds * 100 / (weeks[w]['num_of_pds'] ) 
    print(str(weeks[w]['start_of_week']) + "\t" + str(weeks[w]['end_of_week'])  + "\t" + str(weeks[w]['num_of_pds']) + "\t\t" +  str(l1_pds) +  "\t\t" +  str(weeks[w]['percentile'][perc]['avg_time_to_ack_in_secs']) + "\t\t\t" + str(weeks[w]['percentile'][perc]['avg_time_to_resolution_in_mins']))
