import os
import csv
import json
import math
from datetime import date, datetime
from pathlib import Path

def getweek():
    date_str = str(date.today())
    year, month, day = map(int, date_str.split("-"))
    # Get the weekday of the first day of the month
    first_day_weekday = (5+ (year - 1)+ ((year - 1) // 4)- ((year - 1) // 100)+ ((year - 1) // 400)+ ((31 * 13) // 5) % 7) % 7
    # Calculate the week of the month
    week_of_month = (day + first_day_weekday - 1) // 7 + 1
    return week_of_month

def file_name_change():
    root_path = os.path.dirname(os.path.abspath(__file__))
    dir_path = root_path + "/Data_Files"
    dirs = os.listdir(dir_path)
    if "export.csv" in dirs:
        os.rename(f"{dir_path}/N-1.csv",f"{dir_path}/{datetime.now().strftime('%B')}_Week{getweek()}.csv")
        os.rename(f"{dir_path}/N.csv", f"{dir_path}/N-1.csv")
        os.rename(f"{dir_path}/export.csv", f"{dir_path}/N.csv")
# file_name_change()

final_report = {}
escalation_policy_list = {}
leader_report = {}
ep_list = []

usps_managed_escalaton_policies = {}
usps_managed_escalaton_policies["Core A Dev US"] = 1 
usps_managed_escalaton_policies["Ecom C360 ETL-ep"] = 1
usps_managed_escalaton_policies["Ecom Data API"] = 1 
usps_managed_escalaton_policies["Ecom Data Pipeline"] = 1 
usps_managed_escalaton_policies["SEA_Order_Service"] = 1 
usps_managed_escalaton_policies["SEA_Payment_Service"] = 1 
usps_managed_escalaton_policies["Tableau-Dashboard-Monitoring"] = 1 
usps_managed_escalaton_policies["US Prod Support Escalation policy"] = 1
usps_managed_escalaton_policies["US-Subscription"] = 1 
usps_managed_escalaton_policies["US_Carrier_Services"] = 1
usps_managed_escalaton_policies["US_Catalog_Services"] = 1 
usps_managed_escalaton_policies["US_Configurator_Escalation"] = 1 
usps_managed_escalaton_policies["US_Fulfillment_Services"] = 1
usps_managed_escalaton_policies["US_IdentityStore_Service"] = 1 
usps_managed_escalaton_policies["US_Mailer_Service"] = 1 
usps_managed_escalaton_policies["US_Orders_Services"] = 1 
usps_managed_escalaton_policies["US_Orders_Submit_Cart"] = 1 
usps_managed_escalaton_policies["US_Pricing_Services"] = 1 
usps_managed_escalaton_policies["US_Rewards_Services"] = 1
usps_managed_escalaton_policies["US_ShoppingCart_Services"] = 1 
usps_managed_escalaton_policies["US_Upgrade_Service"] = 1 
usps_managed_escalaton_policies["USA Dev - Exchange"] = 1 
usps_managed_escalaton_policies["USPS-escalation"] = 1 
#extras
usps_managed_escalaton_policies["US Prod Support"] = 1 
usps_managed_escalaton_policies["Ecom C360 ETL"] = 1 


leader_list = {}
#BD
leader_list["ACM-Team-ep"] = "Lokesh Reddy"
leader_list["Bigdata-Platform-Primary"] = "Vibin Sagar"
leader_list["C360 Airflow escalation"] = "Uppili Sundaram"
leader_list["CDM-Team-ep"] = "Suraj Paramasivam"
leader_list["Ecom C360 ETL-ep"] = "Durga Rathinasamy"
leader_list["Ecom Data API"] = "Durga Rathinasamy"
leader_list["Ecom Data Pipeline"] = "Karthik"
leader_list["Tableau-Dashboard-Monitoring-ep"] = "Durga Rathinasamy"
#USPS
leader_list["Checkout_v4_escalation"] = "Swaminathan"
leader_list["Core A Dev US"] = "Partip"
leader_list["Ecom Devops"] = "Vibin Sagar"
leader_list["Ecom Mobile Client Prod"] = "Nirmalya"
leader_list["Ecom Mobile Client Prod Email"] = "Vibin Sagar"
leader_list["eCom Mobile DevOps"] = "Devops"
leader_list["Ecom Mobile Prod"] = "Harvey"
leader_list["Ecom Tools"] = "Vibin Sagar"
leader_list["eComm B2B Backend-ep"] = "Ashok"
leader_list["Omnichannel-ep"] = "Tyson"
leader_list["Samsung.Com - Dev OPS"] = "Vibin Sagar"
leader_list["SEA_Fulfillment_Service"] = "Mahesh Mohan"
leader_list["SEA_Order_Service"] = "Karthik"
leader_list["SEA_Payment_Service"] = "Sathyanarayanan"
leader_list["Search Alert Escalation Policy"] = "Mohan" 
leader_list["Search Team Escalation Policy"] = "Mohan Kumar"
leader_list["US Prod Support Escalation policy"] = "Balaji"
leader_list["US-Subscription"] = "Karthik"
leader_list["US_Carrier_Services"] = "Sathyanarayanan"
leader_list["US_Catalog_Services"] = "Kiran Kumar"
leader_list["US_Configurator_Escalation"] = "Lokesh"
leader_list["US_Fulfillment_Services"] = "Prabakaran TP"
leader_list["US_IdentityStore_Service"] = "Kiran Kumar"
leader_list["US_Mailer_Service"] = "Karthik"
leader_list["US_Orders_Services"] = "Karthik"
leader_list["US_Orders_Submit_Cart"] = "Karthik"
leader_list["US_Pricing_Services"] = "Partip"
leader_list["US_Rewards_Services"] = "Partip"
leader_list["US_Shopping_cart_500"] = "Partip"
leader_list["US_ShoppingCart_Services"] = "Partip"
leader_list["US_Upgrade_Service"] = "karthik"
leader_list["USA Dev - Exchange"] = "karthik"
leader_list["usa-bridge-service-ep"] = "Pradeep Singh"
leader_list["USPS-escalation"] = "Balaji"
leader_list["BBY BOPIS-ep"] = "Tyson"
#extras
leader_list["Bigdata-Frameworks"] = "None"
leader_list["C360 Data Escalation Policy"] = "None" # P2
leader_list["Ecom Mobile DevOps Int Email"] = "None"
leader_list["Ecom Mobile DevOps Prod Email"] = "None"
leader_list["Ecom Mobile Int Email"] = "None"
leader_list["Ecom Mobile Prod email"] = "None"
leader_list["C360 B2B Data Escalation Poliicy"] = "None" # P2
leader_list["Ecom Mobile Devops Dummy policy"] = "None"
leader_list["Dummy policy"] = "None"
leader_list["Samsung.com Nagios"] = "None"
leader_list['Search Content Ingestion'] = "None"
leader_list["eCom Mobile US Configurators Email"] = "Lokesh"
leader_list["Firebase Crashlytics Shop Android"] = "None"
leader_list["SEA ECom Lower Environment Stability - Escalation Policy"] = "None" 
leader_list["Core Engineering EP"] = "None"
leader_list["US_Pre_Purchase"] = "None"
leader_list["Live Commerce Prod"] = "None"

def _sum(arr):
    sum = 0
    for i in arr:
        sum = sum + i
    return(sum)

def percentile_avg(data, perc):
    size = len(data)
    spliced_arr = sorted(data)[:int(math.ceil((size * perc) / 100)) - 1]
    spliced_arr_sum = _sum(spliced_arr)
    spliced_arr_count = len(spliced_arr)
    if spliced_arr_count == 0:
        spliced_arr_count = 1
    return float("{:.2f}".format(spliced_arr_sum/spliced_arr_count))

def percentile(data, perc):
    size = len(data)
    spliced_arr = sorted(data)[:int(math.ceil((size * perc) / 100)) - 1]
    spliced_arr_sum = _sum(spliced_arr)
    spliced_arr_count = len(spliced_arr)
    if spliced_arr_count == 0:
        spliced_arr_count = 1
    if len(spliced_arr) == 0:
        return 0 
    return spliced_arr[len(spliced_arr)-1]

def convert_int(data):
    data = data.replace('"','')
    if data:
        ret_val = int(data)
    else:
        ret_val = 0 
    return ret_val

def get_files(file_name):
    with open(file_name,encoding="utf8") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        line_count = 0
        for row in csv_reader:
            if line_count > 0:
                #"Number","Incident ID","Status","Title","Urgency","Priority","Service","Team","Escalation Policy","Created At (PST)","Resolved At (PST)","Resolved By","Resolved By User ID","Auto Resolved","Responders","TTA (in seconds)","TTE (in seconds)","TTM (in seconds)","TTR (in seconds)","Response Effort (in seconds)","Escalations","Reassignments","Timeout Escalations","Manual Escalations","Notifications","Interruptions","Business Hour Interruptions","Off Hour Interruptions","Sleep Hour Interruptions","Total Snoozed Seconds","User Defined Effort (in seconds)"
                incident_id = row[1]
                escalation_policy = row[8]
                if row[13] == "No" or "False" or False:
                    auto_resolved = 0
                else:
                    auto_resolved = 1
                TTA = convert_int(row[15])
                TTE = convert_int(row[16].replace('"',''))
                TTM = convert_int(row[17].replace('"',''))
                TTR = convert_int(row[18].replace('"',''))
                Timeout_escalation = convert_int(row[22])
                TTE_adjusted = TTE 
                if escalation_policy in usps_managed_escalaton_policies.keys():
                    managed_by = "USPS_Managed"
                #    TTE_adjusted = TTE - 1800
                #    if TTE_adjusted < 0 :
                #        TTE_adjusted = 0 
                else:
                    managed_by = "Engineering_Managed"

                if escalation_policy not in leader_list :
                    leader_list[escalation_policy] = "None"

                if leader_list[escalation_policy] not in leader_report:
                    leader_report[leader_list[escalation_policy]] = {}
                    leader_report[leader_list[escalation_policy]]['incident_id'] = []
                    leader_report[leader_list[escalation_policy]]['TTA'] = []
                    leader_report[leader_list[escalation_policy]]['TTE'] = []
                    leader_report[leader_list[escalation_policy]]['TTE_adjusted'] = []
                    leader_report[leader_list[escalation_policy]]['TTM'] = []
                    leader_report[leader_list[escalation_policy]]['TTR'] = []
                    leader_report[leader_list[escalation_policy]]['Timeout_escalation'] = []
                    leader_report[leader_list[escalation_policy]]['auto_resolved'] = []
                    leader_report[leader_list[escalation_policy]]['number_of_incidents'] = 0

                if escalation_policy not in escalation_policy_list.keys():
                    escalation_policy_list[escalation_policy] = {}
                    escalation_policy_list[escalation_policy]['incident_id'] = []
                    escalation_policy_list[escalation_policy]['managed_by'] = ""
                    escalation_policy_list[escalation_policy]['TTA'] = []
                    escalation_policy_list[escalation_policy]['TTE'] = []
                    escalation_policy_list[escalation_policy]['TTE_adjusted'] = []
                    escalation_policy_list[escalation_policy]['TTM'] = []
                    escalation_policy_list[escalation_policy]['TTR'] = []
                    escalation_policy_list[escalation_policy]['Timeout_escalation'] = []
                    escalation_policy_list[escalation_policy]['auto_resolved'] = []
                    escalation_policy_list[escalation_policy]['number_of_incidents'] = 0
                    
                escalation_policy_list[escalation_policy]['incident_id'].append(incident_id)
                escalation_policy_list[escalation_policy]['managed_by'] = managed_by
                escalation_policy_list[escalation_policy]['TTA'].append(TTA)
                escalation_policy_list[escalation_policy]['TTE'].append(TTE)
                escalation_policy_list[escalation_policy]['TTE_adjusted'].append(TTE_adjusted)
                escalation_policy_list[escalation_policy]['TTM'].append(TTM)
                escalation_policy_list[escalation_policy]['TTR'].append(TTR)
                escalation_policy_list[escalation_policy]['Timeout_escalation'].append(Timeout_escalation)
                escalation_policy_list[escalation_policy]['auto_resolved'].append(auto_resolved)
                escalation_policy_list[escalation_policy]['number_of_incidents'] += 1

                leader_report[leader_list[escalation_policy]]['incident_id'].append(incident_id)
                leader_report[leader_list[escalation_policy]]['TTA'].append(TTA)
                leader_report[leader_list[escalation_policy]]['TTE'].append(TTE)
                leader_report[leader_list[escalation_policy]]['TTE_adjusted'].append(TTE_adjusted)
                leader_report[leader_list[escalation_policy]]['TTM'].append(TTM)
                leader_report[leader_list[escalation_policy]]['TTR'].append(TTR)
                leader_report[leader_list[escalation_policy]]['Timeout_escalation'].append(Timeout_escalation)
                leader_report[leader_list[escalation_policy]]['auto_resolved'].append(auto_resolved)
                leader_report[leader_list[escalation_policy]]['number_of_incidents'] += 1
            line_count += 1

data_folder = 'Data_Files'
report_types = ['YTD','N','N-1']
root_path = os.path.dirname(os.path.abspath(__file__))
for report_type in report_types:
    for root, dirs, files in os.walk(root_path+'/'+data_folder, topdown=False):
        for name in files:
            file_name = os.path.join(root, name)
            if report_type == "N":
                if  "N.csv" in file_name:
                    get_files(file_name)
            elif report_type == "N-1":
                if "N-1.csv" in file_name:
                    get_files(file_name)
            else:
                get_files(file_name)

    precentile_num = 85
    f = open(root_path+"/Escalation_policy_report.txt","w+")
    #f.write("Escalation Policy\tNumber of Incidents\tTTA\tTTA_Mins\tTTE\tTTE_Mins\tTTM\tTTM_Mins\tTTR\tTTR_min\tTTR_hrs\tTimeout\tauto_resolved\tManaged by")
    f.write("Escalation Policy	Number of Incidents	Dev Ack Time in seconds	Resolver Ack time in Mins	Resolution Time in hours 	Leader\n")
    for ep in escalation_policy_list:
        if leader_list[ep] != "None":
            if report_type not in final_report:
                final_report[report_type] = {}
            if ep not in final_report[report_type] :
                final_report[report_type][ep] = {}
            if ep not in ep_list:
                ep_list.append(ep)

                final_report[report_type][ep] = {}
                final_report[report_type][ep]['TTA'] = 0.00
                final_report[report_type][ep]['TTM'] = 0.00
                final_report[report_type][ep]['TTR'] = 0.00
                final_report[report_type][ep]['incident_count'] = 0
                final_report[report_type][ep]['Leader'] = ''
            final_report[report_type][ep]['incident_count'] = str(len(escalation_policy_list[ep]['incident_id']))
            final_report[report_type][ep]['TTA'] =  round(percentile(escalation_policy_list[ep]['TTA'],precentile_num),2)
            final_report[report_type][ep]['TTM'] =  round((percentile(escalation_policy_list[ep]['TTM'],precentile_num)/60),2)
            final_report[report_type][ep]['TTR'] =  round((percentile(escalation_policy_list[ep]['TTR'],precentile_num)/3600),2)
            final_report[report_type][ep]['Leader'] = leader_list[ep]

    escalation_policy_list = {}

# print(json.dumps(final_report))
# ---------------------------------------------------
def write_csv():
    out_csv__path = root_path+"/out.csv"
    my_file = Path(out_csv__path)
    if my_file.is_file():
        os.remove(out_csv__path)
    f = open(out_csv__path,"w+")
    # f.write("Escalation_Policy,Incident_Count,TTA,TTM,TTR,(N-1)Incident_Count,(N-1)TTA,(N-1)TTM,(N-1)TTR,(N)Incident_Count,(N)TTA,(N)TTM,(N)TTR,Leader"+ "\n")
    f.write("Escalation Policy,YTD Number of Incidents,YTD Dev Ack Time in seconds,YTD Resolver Ack time in Mins,YTD Resolution Time in hours,N - 1 Number of Incidents,N-1 Dev Ack Time in seconds,N-1 Resolver Ack time in Mins,N-1 Resolution Time in hours,N - Number of Incidents,N - Dev Ack Time in seconds,N - Resolver Ack time in Mins,N - Resolution Time in hours,Leader"+ "\n")
    # print(ep_list)
    for ep in ep_list:
        print(ep)
        if ep not in final_report['N-1']:
            final_report['N-1'][ep]= {}
            final_report['N-1'][ep]['incident_count'] = 0
            final_report['N-1'][ep]['TTA'] = 0
            final_report['N-1'][ep]['TTM']= 0
            final_report['N-1'][ep]['TTR']= 0
        if ep not in final_report['N']:
            final_report['N'][ep]= {}
            final_report['N'][ep]['incident_count'] = 0
            final_report['N'][ep]['TTA']= 0
            final_report['N'][ep]['TTM']= 0
            final_report['N'][ep]['TTR']= 0
        # print(ep +  "\t" +   str(final_report['YTD'][ep]['incident_count']) +  "\t" +   str(final_report['YTD'][ep]['TTA']) +  "\t" +   str(final_report['YTD'][ep]['TTM']) +  "\t" +   str(final_report['YTD'][ep]['TTR']) +  "\t" +   str(final_report['N-1'][ep]['incident_count']) +  "\t" +  str( final_report['N-1'][ep]['TTA']) +  "\t" +   str(final_report['N-1'][ep]['TTM']) +  "\t" +   str(final_report['N-1'][ep]['TTR']) +  "\t" +   str(final_report['N'][ep]['incident_count']) +  "\t" +   str(final_report['N'][ep]['TTA']) +  "\t" +   str(final_report['N'][ep]['TTM']) +  "\t" +   str(final_report['N'][ep]['TTR']) +  "\t" +   str(final_report['YTD'][ep]['Leader']))
        f.write(ep +  "," +   str(final_report['YTD'][ep]['incident_count']) +  "," +   str(final_report['YTD'][ep]['TTA']) +  "," +   str(final_report['YTD'][ep]['TTM']) +  "," +   str(final_report['YTD'][ep]['TTR']) +  "," +   str(final_report['N-1'][ep]['incident_count']) +  "," + str( final_report['N-1'][ep]['TTA']) +  "," +   str(final_report['N-1'][ep]['TTM']) +  "," +   str(final_report['N-1'][ep]['TTR']) +  "," +   str(final_report['N'][ep]['incident_count']) +  "," +   str(final_report['N'][ep]['TTA']) +  "," +   str(final_report['N'][ep]['TTM']) +  "," +   str(final_report['N'][ep]['TTR']) +  "," +   str(final_report['YTD'][ep]['Leader']) + "\n")
write_csv()
# ---------------------------------------------------

#--------Leader Report---------------------
#f1 = open("Leader_report.txt","w+")

#f1.write("Leader	Number of Incidents	Dev Ack Time in seconds	Resolver Ack time in Mins	Resolution Time in hours\n")
#for l in leader_report:
#    if l != "None":
#        f1.write (l 
#    + "	"+ str(len(leader_report[l]['incident_id']))
#    #+ "	"+ str(percentile(leader_report[l]['TTA'],precentile_num)) 
#    + "	"+ str(percentile(leader_report[l]['TTA'],precentile_num)/60) 
#    #+ "	"+ str(percentile(leader_report[l]['TTE_adjusted'],precentile_num))
#    #+ "	"+ str(percentile(leader_report[l]['TTE_adjusted'],precentile_num)/60)
#    #+ "	"+ str(percentile(leader_report[l]['TTM'],precentile_num))
#    + "	"+ str(percentile(leader_report[l]['TTM'],precentile_num)/60)
#    #+ "	"+ str(percentile(leader_report[l]['TTR'],precentile_num))
#    #+ "	"+ str(percentile(leader_report[l]['TTR'],precentile_num)/60)
#        + "	"+ str(percentile(leader_report[l]['TTR'],precentile_num)/3600)
#    #+ "	"+ str(percentile(leader_report[l]['Timeout_escalation'],precentile_num))
#    #+ "\t" + str(percentile(leader_report[l]['auto_resolved'],precentile_num))
#    + "\n"
#    )

#print(json.dumps(escalation_policy_list,indent=4))