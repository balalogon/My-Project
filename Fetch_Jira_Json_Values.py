# # if facing any ssl cert issue,install this package : python -m pip install pip-system-certs
import requests
import json
import os
import sys
import glob
import shutil

proxies = {
        'https': 'socks5://localhost:9050',
    }

root_path = os.path.dirname(os.path.abspath(__file__))
CONFIG = json.load(open(root_path + "/ack_config.json"))

def clear_folder():
    folder = '/home/gshankar1/ecom-prod-support/USPS_SLA_Calculator 2/usps_cs_tickets/N-1'
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            print('Failed to delete %s. Reason: %s' % (file_path, e))

def write_json(data, path_to_save):
    json_string = json.dumps(data)
    dir_path = root_path + path_to_save
    # if os.path.isfile(dir_path):
    #     os.remove(dir_path)
    with open(dir_path, "a") as file:
        file.write(json_string)
        file.close()

def cs_emerging_tickets(url):
    response = requests.request("GET", url, headers=CONFIG["jira_headers"], data={})
    write_json(response.json(), "/usps_cs_emerging_tickets/N-1/0.json")
    # import CS_Emerging_Tickets_ack_response_calculator

def cs_tickets(url,value):
    # response = requests.request("GET", url,headers=CONFIG["jira_headers"], data={}, proxies=proxies)
    response = requests.request("GET", url,headers=CONFIG["jira_headers"], data={},verify=False)
    write_json(response.json(), f'/usps_cs_tickets/N-1/{value}.json')
    # import CS_Tickets_ack_response_calculator

def big_data_tickets(url):
    response = requests.request("GET", url, headers=CONFIG["jira_headers"], data={})
    write_json(response.json(), "/usps_bigdata_tickets/N-1/0.json")
    # import Bigdata_Tickets_ack_response_calculator

# if len(sys.argv) > 1 and sys.argv[1] == "YTD":
#     cs_emerging_tickets(CONFIG["cs_emerging_ytd_url"])
#     cs_tickets(CONFIG["cs_tickets_ytd_url"])
#     big_data_tickets(CONFIG["big_data_tickets_ytd_url"])
# else:
#     cs_emerging_tickets(CONFIG["cs_emerging_url"])
#     cs_tickets(CONFIG["cs_tickets_url"])
#     big_data_tickets(CONFIG["big_data_tickets_url"])

def generate_ranges(start, end, step):

    ranges = []
    for i in range(start, end + 1, step):
        if i != end:
            lower_bound = i
            upper_bound = i + step - 1
            ranges.append(f"https://jira-na.secext.samsung.net/rest/api/2/search?jql=filter=52613&startAt={lower_bound}&maxResults=1000&fields=key,reporter,created,priority,status,customfield_15735,histories&expand=changelog")
    return ranges


start_value = 0
end_value = 2000
step_value = 1000
clear_folder()
result = generate_ranges(start_value, end_value, step_value)
i = 0
for r in result:
    print(r)
    cs_tickets(r,i)
    i = i+1
    print(i)