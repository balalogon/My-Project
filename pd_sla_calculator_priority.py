import os
import csv
import math
from datetime import datetime
from dateutil import parser

root_path = os.path.dirname(os.path.abspath(__file__))
file_name = root_path+'/N.csv'
res_by_usps = 0
dates_arr = []
breached_arr = []
final_priority = []
header_column = []
priority = {}
service_priority= {}
individual_details = {}

def index_finder(arr,word):
  return arr.index(word)

def sort_dates(dates):
    sorted_dates = sorted(dates, key=parser.parse)
    return sorted_dates

def calculate_percentage(part, whole):
    if whole == 0:
        return 0.0  # or you could raise an exception, depending on your needs
    return round((part / whole) * 100,2)
    
def convert_int(data):
    data = data.replace('"','')
    if data:
        ret_val = int(data)
    else:
        ret_val = 0 
    return ret_val

def percentile(data, perc=95):
    size = len(data)
    if size == 1 : return data[0]
    spliced_arr = sorted(data)[:int(math.ceil((size * perc) / 100)) - 1]
    spliced_arr_count = len(spliced_arr)
    if spliced_arr_count == 0:
        spliced_arr_count = 1
    if len(spliced_arr) == 0:
        return 0 
    return spliced_arr[len(spliced_arr)-1]

# def get_incident_details(time,type):
#     # with open(file_name,'r+') as csv_file:  #replace with below line for windows decoding issue
#     with open(file_name,encoding='cp437',errors='replace') as csv_file:
#         csv_reader = csv.reader(csv_file, delimiter=',')
#         for row in csv_reader:
#             if str(time) == row[15] and type == "TTA":
#                 breached_arr.append([row[0],row[5],str(round(int(time)/60,2))+"("+type+")",row[8],row[11]])
#             if str(time) == row[18] and type == "TTR" :
#                 breached_arr.append([row[0],row[5],str(round(int(time)/60,2))+"("+type+")",row[8],row[11]])

def get_incident_details(time,type):
    header_column_length = 0
    # with open(file_name,'r+') as csv_file:  #replace with below line for windows decoding issue

    # with open(file_name,encoding='cp437',errors='replace') as csv_file:
    with open(file_name,encoding='utf-8-sig') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        for row in csv_reader:
            if header_column_length == 0:
                header_column = row
                header_column_length += 1
            if str(time) == row[index_finder(header_column,'TTA (in seconds)')] and type == "TTA":
                breached_arr.append([row[index_finder(header_column,'#')],row[index_finder(header_column,'Priority')],str(round(int(time)/60,2))+"("+type+")",row[index_finder(header_column,'Escalation Policy')],row[index_finder(header_column,'Resolved By')]])
            if str(time) == row[index_finder(header_column,'TTR (in seconds)')] and type == "TTR" :
                breached_arr.append([row[index_finder(header_column,'#')],row[index_finder(header_column,'Priority')],str(round(int(time)/60,2))+"("+type+")",row[index_finder(header_column,'Escalation Policy')],row[index_finder(header_column,'Resolved By')]])
        # print(breached_arr)

def get_files(file_name):
    usps_names = ['GowthamRam','Mirza Nazia Fathema', 'Sriram Mangaleswaran', 'Sudharsan Sugumar', 'Rahul D', 'Hariharan Rajadurai','Manipradhapan Rajagopal','Rajkumar R','DilipGanesh','Anush Joel','Keerthivasan.M','Nirmalkumar N']
    global res_by_usps
    # with open(file_name,encoding='cp437',errors='replace') as csv_file:
    with open(file_name,encoding='utf-8-sig') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        line_count = 0
        for row in csv_reader:
            if line_count > 0:
                # print(row)
                res_by_usps += 1 if row[index_finder(header_column,'#')] != "" and row[index_finder(header_column,'Resolved By')] in usps_names else 0
                priority.setdefault(row[index_finder(header_column,'Priority')],0)
                priority[row[index_finder(header_column,'Priority')]]+=1
                if row[index_finder(header_column,'Created At (IST)')] : dates_arr.append(row[index_finder(header_column,'Created At (IST)')])
                individual_details.setdefault(row[index_finder(header_column,'Resolved By')],0)
                individual_details[row[index_finder(header_column,'Resolved By')]] += 1
                service_priority.setdefault(row[index_finder(header_column,'Escalation Policy')],{}).setdefault(row[index_finder(header_column,'Priority')],{}).setdefault("tta",[])
                service_priority[row[index_finder(header_column,'Escalation Policy')]][row[index_finder(header_column,'Priority')]]["tta"].append(convert_int(row[index_finder(header_column,'TTA (in seconds)')]))
                service_priority.setdefault(row[index_finder(header_column,'Escalation Policy')],{}).setdefault(row[index_finder(header_column,'Priority')],{}).setdefault("ttr",[])
                service_priority[row[index_finder(header_column,'Escalation Policy')]][row[index_finder(header_column,'Priority')]]["ttr"].append(convert_int(row[index_finder(header_column,'TTR (in seconds)')].replace('"','')))
            else :
               header_column = row
               line_count += 1
               print(header_column[0])
                
    date_range = sort_dates(dates_arr)
    print("\n")
    print(f"\033[1m ::::: The Below Details Displayed With Date Range of {date_range[0]} to {date_range[-1]} :::::\033[0m")

def service_based_priority(service_priority):
    # print(service_priority)
    # exit()
    tta =0
    ttr = 0
    print("\n")
    print('─' * 126)
    print("TTA & TTR as per Priority :")
    print('─' * 126)
    for sKey,sValue in service_priority.items():
        for pKey,pValue in sValue.items():
            for Key,Value in pValue.items():
                if Key == "tta" : tta = percentile(Value)
                if Key == "ttr" : ttr = percentile(Value)
                if pKey == "P0" and tta >= 180 : get_incident_details(tta,"TTA")
                if pKey == "P0" and ttr >= 7200: get_incident_details(ttr,"TTR")
                if pKey == "P1" and tta >= 300 : get_incident_details(tta,"TTA")
                if pKey == "P1" and ttr >= 14400: get_incident_details(ttr,"TTR")
                if pKey == "P2" and tta >= 300 : get_incident_details(tta,"TTA")
                if pKey == "P2" and ttr >= 28800: get_incident_details(ttr,"TTR")
                if pKey == "P3" and tta >= 300 : get_incident_details(tta,"TTA")
                if pKey == "P3" and ttr >= 172800: get_incident_details(ttr,"TTR")
            final_priority.append({"s_name":sKey,"p_name":pKey,"ticket_count":len(Value),"tta":tta,"ttr":ttr})
            tta = 0
            ttr = 0
    print("Defined SLA :\nP0 - Critical(TTA : 3 Mins,TTR : 120 Mins),\nP1 - High(TTA : 5 Mins,TTR : 240 Mins),\nP2 - Medium(TTA : 5 Mins,TTR : 480 Mins),\nP3 - Low(TTA : 5 Mins,TTR : 2880 Mins)")
    print('─' * 126)
    print('| {:30} | {:10} | {:10} | {:30} | {:30} |'.format(*["Escalation Policy", "Priority","Count","TTA(in Mins,95th percentile)", "TTR(in Mins,95th percentile)"]))
    print('─' * 126)
    for value in final_priority:
        print('| {:30} | {:10} | {:10} | {:30} | {:30} |'.format(*[value["s_name"],value["p_name"],value["ticket_count"],round(value["tta"]/60,2), round(value["ttr"]/60,2)]))
        print('─' * 126)

def overall_priority(priority,resolved_by_usps):
    print("\n")
    print('─' * 27)
    print("|Overall Count by Priority|")
    print('─' * 53)
    print('| {:23} | {:23} |'.format(*[ "Priority", "Count"]))
    print('─' * 53)
    total_count = 0
    for key, value in priority.items():
        if key == "P0": key = "P0 - Blocker"
        if key == "P1": key = "P1 - High"
        if key == "P2": key = "P2 - Medium"
        if key == "P3": key = "P3 - Low"
        print('| {:23} | {:23} |'.format(*[ key, value]))
        total_count += value
    print('─' * 53)
    print(f"Total number of PD’s reported(FLC + Escalated): {total_count}")
    print('─' * 53)
    print(f"Total number of PD’s reported(FLC): {resolved_by_usps} ({calculate_percentage(resolved_by_usps,total_count)})%")
    print('─' * 53)
    print(f"Total number of PD’s Escalated: {total_count - resolved_by_usps} ({calculate_percentage(total_count - resolved_by_usps,total_count)})%")
    print('─' * 53)

def print_unique_breached_details(master_array):
    # print(master_array)
    # exit()
    seen = set()
    print("\n")
    print('─' * 141)    
    print("Breached Incident Details:")
    print('─' * 141)
    print('| {:20} | {:20} | {:20} | {:35} | {:30} |'.format(*["Breached Incident Id","Priority","Breached Time","Escalation Policy","Resolved By"]))
    print('─' * 141)
    for sub_array in master_array:
        tuple_sub_array = tuple(sub_array)
        if tuple_sub_array not in seen:
            seen.add(tuple_sub_array)
            print('| {:20} | {:20} | {:20} | {:35} | {:30} |'.format(*sub_array))
    print('─' * 141)

def print_individual_details(individual_details):
    print("\n")
    print('─' * 27)
    print("|Individual Ticket Count  |")
    print('─' * 53)
    print('| {:35} | {:10}  |'.format(*["Names", "Count"]))
    print('─' * 53)
    for Key,Value in individual_details.items():
        print('| {:35} | {:10}  |'.format(*[ Key, Value]))
        print('─' * 53)

get_files(file_name)
overall_priority(priority,res_by_usps)
print_individual_details(individual_details)
service_based_priority(service_priority)
print_unique_breached_details(breached_arr)