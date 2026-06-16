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

f = open("pd_weekly_report.txt","w+")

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



def shell_cmd(cmd):
    run_process = Popen(cmd, stdout=PIPE, stderr=PIPE, shell=True)

    std_out, std_err = run_process.communicate()
    return_code = run_process.returncode
    if return_code != 0:
        raise Exception('Error in running the shell command -> {cmd}\nError Message -> {std_err}'\
            .format(cmd=cmd, std_err=std_err.decode('utf-8')))
    return (return_code, std_out, std_err)




def pd_analyze(week_num,start_date,end_date,file_name):
    ack_time_arr = {}
    resolution_time_arr = {}
    ack_time_arr = []
    resolution_time_arr = []
    auto_resolved_list = []
    auto_resolved_count = 0
    missed_ack_dict = {}
    big_data_count = 0
    with open(file_name, encoding="utf8") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')

        distinct_usps_names = ['mirza nazia fathema','gowthamram', 'sriram mangaleswaran','sudharsan sugumar', 'rahul d', 'hariharan rajadurai','manipradhapan rajagopal','dilipganesh','rajkumar r','Rajkumar R','DilipGanesh','anush joel']
        distinct_names = []

        count_of_tickets = 0
        seconds_to_ack = 0
        seconds_to_resolve = 0 
        dev_escalation_tickets = 0
        total_num_of_tickets = 0 
        auto_escalation_count = 0 
        gpv2_count = 0
        missed_ack = []
        for cols in csv_reader:
            total_num_of_tickets += 1 
            if len(cols) > 19:
                time_to_ack = cols[9]
                if time_to_ack == '':
                    time_to_ack = 0 
                time_to_resolve = cols[10]
                if time_to_resolve == '':
                    time_to_resolve = 0
                #print(cols,time_to_ack,time_to_resolve)
                escalation_path = cols[19].lower()
                service_name = cols[4]
                #print(escalation_path);
                if escalation_path.find('mirza nazia fathema') != -1 or escalation_path.find('sivashankar') != -1 or escalation_path.find('sudharsan sugumar') != -1 or escalation_path.find('gowthamram') != -1 or escalation_path.find('hariharan r1') != -1 or escalation_path.find('hariharan rajadurai') != -1 or escalation_path.find('sriram mangaleswaran') != -1 or escalation_path.find('rahul d') != -1 or escalation_path.find('manipradhapan rajagopal') != -1 or escalation_path.find('dilipganesh') != -1 or escalation_path.find('rajkumar r') != -1 or escalation_path.find('sriram m') != -1 or escalation_path.find('anush joel') != -1 :
                    #print("ID: "+cols[1]+" -- Service Name: "+cols[4]+" -- User: "+cols[19])
                    #print(cols[1]+","+cols[4]+","+cols[19])
                    #print(cols[1]+"::"+str(time_to_ack))
                    if service_name.find('ACM-Team') != -1 or service_name.find('CDM-Team') != -1 or service_name.find('Data API V4') != -1 or service_name.find('Ecom C360 ETL') != -1 or service_name.find('Tableau-Dashboard-Monitoring') != -1 :
                        big_data_count += 1
                        #continue
                    else :
                        gpv2_count += 1
                    count_of_tickets += 1 
                    seconds_to_ack += int(time_to_ack)
                    seconds_to_resolve += int(time_to_resolve)
                    ack_time_arr.append(int(time_to_ack))
                    resolution_time_arr.append(int(time_to_resolve))
                    escalation_path_arr = escalation_path.split(";")

                    if int(cols[13]) > 0:
                        auto_escalation_count += 1
                        missed_ack.append(cols[0] + "_" + escalation_path_arr[0])
                        if escalation_path_arr[0] not in missed_ack_dict:
                            missed_ack_dict[escalation_path_arr[0]] = []
                        missed_ack_dict[escalation_path_arr[0]].append(cols[0])
                    if int(cols[11]) > 0:
                        auto_resolved_count += 1
                        auto_resolved_list.append(cols[0])

                    if escalation_path_arr[0] not in distinct_names:
                        distinct_names.append(escalation_path_arr[0])
                    if len(escalation_path_arr) > 1 :
                        if cols[21].lower() not in distinct_usps_names:
                            dev_escalation_tickets += 1 
                            #print("Resolved by: "+cols[21])
                            #print(escalation_path)
                    #print(cols[0],time_to_ack,time_to_resolve)

        #print(distinct_names)
        #print("Total tickets : " + str(total_num_of_tickets))
        #print("Total USPS PD Count: "+str(count_of_tickets))
        #print("GPV2 PD Count: "+str(gpv2_count))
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
        weeks[week_num]['missed_ack'] = auto_escalation_count
        weeks[week_num]['auto_resolved'] = auto_resolved_count
        weeks[week_num]['auto_resolved_list'] = auto_resolved_list
        weeks[week_num]['missed_ack_details'] = missed_ack_dict
    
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

    # (prem.kumar1, siva.sm, v.manole, chellakani.s, gowthamram.s, jeevanandham.r, hariharan.r1, santhosh.k1, sriram.m2, diwagar.j, "RAHUL DHANASEKAR")
def get_max(value_arr):
    max = 0
    for i in value_arr:
        if max < i:
            max = i
    #print(value_arr,max)
    return max

# def draw_graph(start_of_week,value_arr,XLabel,YLabel,img_name):
#     import numpy as np 
#     import matplotlib.pyplot as plt 
#     #print(value_arr)
#     X_axis = np.arange(len(start_of_week))
#     plt.bar(X_axis + 0.2, value_arr,0.2,color = 'b')
#     ax = plt.gca()
#     ax.set_ylim([0, get_max(value_arr) * 1.2])
#     plt.xticks(X_axis, start_of_week)
#     plt.xlabel(XLabel)
#     plt.ylabel(YLabel)
#     #plt.show()
#     #print("Generating Weekly Graph: " + img_name)
#     plt.savefig('graphs/Weekly_' + img_name)



weeks = {}
get_date_ranges()
for w in weeks:
    if (w == -1):
    #print(weeks[w]['start_of_week'],weeks[w]['end_of_week'])
        #LastWeek
        file_name = "pd_alerts_dump/temp_" + str(weeks[w]['start_of_week']) + "_" + weeks[w]['end_of_week'] +  ".csv"
        #YearToDate
        #file_name = "pd_alerts_dump/temp.csv"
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
missed_ack = []
auto_resolved = []

perc = 95
week_num_list = [0,-1,-2,-3,-4]
week_num_list = [-1]

for w in week_num_list:
    start_of_week.append(weeks[w]['start_of_week'])
    num_of_pds.append(weeks[w]['num_of_pds'])
    dev_escalated_tickets.append(weeks[w]['dev_escalated_tickets'])
    avg_time_to_ack.append(weeks[w]['percentile'][perc]['avg_time_to_ack_in_secs'])
    avg_time_to_resolution_in_mins.append(weeks[w]['percentile'][perc]['avg_time_to_resolution_in_mins'])
    missed_ack.append(weeks[w]['missed_ack'])
    auto_resolved.append(weeks[w]['auto_resolved'])
        


#draw_graph(start_of_week,dev_escalated_tickets,'Week Start Date','Dev Escalated','dev_escalated.jpg')
#draw_graph(start_of_week,avg_time_to_ack,'Week Start Date','Avg Time to Ack in Seconds (' + str(perc) + ')','avg_time_to_ack.jpg')
#draw_graph(start_of_week,avg_time_to_resolution_in_mins,'Week Start Date','Avg Time to Resolve in Mins (' + str(perc) + ')','avg_time_to_resolved.jpg')
#draw_graph(start_of_week,missed_ack,'Week Start Date','Missed Ack','missed_ack.jpg')
#draw_graph(start_of_week,auto_resolved,'Week Start Date','Auto Resolved','auto_resolved.jpg')
#draw_graph(start_of_week,num_of_pds,'Week Start Date','No. of PDs','num_of_pd.jpg')
perc = 95
#print("Week Start Date\tWeek End Date\tNum of PDs\tL1 Resolved\t% Handled by L1\tDev escalated\tMissed Ack\tAuto Resolved\tAck time in seconds (" + str(perc) + " Percentile)\t Response time in mins (" + str(perc) + " Percentile)")
print("Week Start Date\tWeek End Date\tNum of PDs\tL1 Resolved\t% Handled by L1\tDev escalated\tAck time in seconds (" + str(perc) + " Percentile)\t Resolution time in mins (" + str(perc) + " Percentile)")
f.write("Week Start Date\tWeek End Date\tNum of PDs\tL1 Resolved\tAck time in seconds (" + str(perc) + " Percentile)\t Resolution time in mins (" + str(perc) + " Percentile)\n")

for w in week_num_list:
    l1_pds = weeks[w]['num_of_pds'] -   weeks[w]['dev_escalated_tickets']
    l1_pds_percentage = l1_pds * 100 / (weeks[w]['num_of_pds'] ) 
    #print(str(weeks[w]['start_of_week']) + "\t" + str(weeks[w]['end_of_week'])  + "\t" + str(weeks[w]['num_of_pds']) + "\t" +  str(l1_pds) + "\t" + str(l1_pds_percentage)  + "\t" + str(weeks[w]['dev_escalated_tickets']) + "\t" + str(weeks[w]['missed_ack']) + "\t" + str(weeks[w]['auto_resolved']) + "\t" +  str(weeks[w]['percentile'][perc]['avg_time_to_ack_in_secs']) + "\t" + str(weeks[w]['percentile'][perc]['avg_time_to_resolution_in_mins']))
    #print(str(weeks[w]['start_of_week']) + "\t" + str(weeks[w]['end_of_week'])  + "\t" + str(weeks[w]['num_of_pds']) + "\t" +  str(l1_pds) + "\t" + str(l1_pds_percentage)  + "\t" + str(weeks[w]['dev_escalated_tickets']) +  "\t" +  str(weeks[w]['percentile'][perc]['avg_time_to_ack_in_secs']) + "\t" + str(weeks[w]['percentile'][perc]['avg_time_to_resolution_in_mins']))
    print(str(weeks[w]['start_of_week']) + "\t" + str(weeks[w]['end_of_week'])  + "\t" + str(weeks[w]['num_of_pds']) + "\t" +  str(l1_pds) +  "\t" +  str(weeks[w]['percentile'][perc]['avg_time_to_ack_in_secs']) + "\t" + str(weeks[w]['percentile'][perc]['avg_time_to_resolution_in_mins']))
    f.write(str(weeks[w]['start_of_week']) + "\t" + str(weeks[w]['end_of_week'])  + "\t" + str(weeks[w]['num_of_pds']) + "\t" +  str(l1_pds) +  "\t" +  str(weeks[w]['percentile'][perc]['avg_time_to_ack_in_secs']) + "\t" + str(weeks[w]['percentile'][perc]['avg_time_to_resolution_in_mins']) + "\n")
