import os
import json
from datetime import datetime
import re
import math
import traceback

ack_time_arr = {}
resolution_time_arr = {}
root_path = os.path.dirname(os.path.abspath(__file__))

def get_json(file_name):
    f = open(file_name,encoding="utf8")
    data = json.load(f)
    f.close()
    return data

def println(arg1,arg2):
    print('| {:20} | {:8} |'.format(*[arg1, arg2]))


ops_members = ['j.prasanna', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'rahul.d', 'hariharan.r1', 'harrysingh.m1', 'harish.g1',  'senthil.kumar1','sriram.m2', 'keerthivasan.m','anush.j','dilipganesh.p','manipradhapan.r','rajkumar.r','nirmalkumar.n','thanga.k1','bigdata.support',"RAHUL DHANASEKAR",'bigdata.support']
ticket_type = "usps_bigdata_tickets"
Week_num = ["N-1"]
week_id = 0
perc = 90 
individual_ticket_status = {}
issues = {"resolved_by_usps":[],"escalated_by_usps":[],"resolved":[]}
for w in Week_num:
    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            for issue in json_content["issues"]:
                individual_ticket_status.setdefault(issue["fields"]["status"]["name"],0)
                individual_ticket_status[issue["fields"]["status"]["name"]] += 1
                for history in issue["changelog"]["histories"]:
                    author_name = history["author"]["name"]
                    for i in history["items"]:
                        if i["toString"] == "DONE" and issue["fields"]["status"]["name"] == i["toString"]:
                            issues["resolved"].append(i["toString"] + issue["key"])
                        if i["toString"] == "DONE" and author_name in ops_members and issue["fields"]["status"]["name"] == i["toString"]:
                            issues["resolved_by_usps"].append(i["toString"] + issue["key"])
            print("---------------------------")
            print("Grouped BigData-Ticket Status :")
            print("---------------------------")
            println("Ticket Status","Count")
            println("Total Tickets",json_content['total'])
            println("Unresolved Total",json_content['total'] - len(list(set(issues['resolved']))))
            println("Resolved Total",len(list(set(issues['resolved']))))
            println("Resolved By USPS",len(list(set(issues['resolved_by_usps']))))
            println("Escalated By USPS",len(list(set(issues['resolved']))) - len(list(set(issues['resolved_by_usps']))))
            print("---------------------------")
            print("Individual BigData-Ticket Status :")
            print("---------------------------")
            for i in individual_ticket_status : 
                println(i,individual_ticket_status[i])
            print("---------------------------")
            
                