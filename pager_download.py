import requests
import sys
import json
import csv
import datetime
from datetime import date
from datetime import timedelta

url = 'https://s-gin.pagerduty.com/incidents'
yesterday = date.today() - timedelta(days=1)

def get_incidents(api_key, since=yesterday, until=date.today()):
    headers = {
        'Accept': 'application/vnd.pagerduty+json;version=2',
        'Authorization': 'Token token=' + api_key,
        'origin':'https://s-gin.pagerduty.com'
    }
    if isinstance(since, datetime.date):
        since = since.isoformat()
    if isinstance(until, datetime.date):
        until = until.isoformat()
    payload = {
        'since': since,
        'until': until
    }
    r = requests.get(url, headers=headers, params=payload)
    print(r.reason)
    exit()
    incidents = r.json()['incidents']
    print(incidents)
    csvfile = open('test.csv', 'w')
    fieldnames = ['incident_id','incident_summary','incident_urgency','incident_status','created_at','incident_type','service_id','service_summary','escalation_policy_id','escalation_policy_summary']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for i in incidents:
        row = {
            'incident_id': i['id'],
            'incident_summary': i['summary'],
            'incident_urgency': i['urgency'],
            'incident_status': i['status'],
            'created_at': i['created_at'],
            'incident_type': i['type'],
            'service_id': i['service']['id'],
            'service_summary': i['service']['summary'],
            'escalation_policy_id': i['escalation_policy']['id'],
            'escalation_policy_summary': i['escalation_policy']['summary']
        }
        writer.writerow(row)
    csvfile.close()
get_incidents('FNVX8mJr5XOhm3eDlo59v0MeXIzmQC5C')
# if __name__ == '__main__':
    # if len(sys.argv) == 1:
    #     print("Error: You did not enter any parameters.\nUsage: ./get_incidents_csv api_key [since] [until]\n\tapi_key: PagerDuty API access token\n\tsince: Start date of incidents you want to pull in YYYY-MM-DD format\n\tuntil: End date of incidents you want to pull in YYYY-MM-DD format")
    # elif len(sys.argv) == 2:
    #     get_incidents(sys.argv[1])
    # elif len(sys.argv) == 3:
    #     get_incidents(sys.argv[1], sys.argv[2])
    # else:
    #     get_incidents(sys.argv[1], sys.argv[2], sys.argv[3])