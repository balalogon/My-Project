import os
import json

root_path = os.path.dirname(os.path.abspath(__file__))

def get_json(file_name):
    f = open(file_name,encoding="utf8")
    data = json.load(f)
    f.close()
    return data

def println(arg1,arg2):
    print('| {:15} | {:8} |'.format(*[arg1, arg2]))


ops_members = ['j.prasanna', 'siva.sm', 'v.manole', 'chellakani.s', 'gowthamram.s', 'rahul.d', 'hariharan.r1', 'harrysingh.m1', 'harish.g1',  'senthil.kumar1','sriram.m2', 'keerthivasan.m','anush.j','dilipganesh.p','manipradhapan.r','rajkumar.r','nirmalkumar.n','thanga.k1','bigdata.support',"RAHUL DHANASEKAR",'bigdata.support']
ticket_type = "usps_cs_tickets"
Week_num = ["N-1"]
week_id = 0
perc = 90 
issues = {}
total = 0
for w in Week_num:
    for file_name in os.listdir(root_path+"/" + ticket_type + "/" + w):
        if file_name.endswith(".json"):
            json_content = get_json(root_path+"/" + ticket_type + "/" + w + "/"  + file_name)
            for issue in json_content["issues"]:
                for history in issue["changelog"]["histories"]:
                    author_name = history["author"]["name"]
                    for i in history["items"]:
                        if i["field"] == "Ecom-Dev-Factory":
                            issues.setdefault(i["toString"],0)
                            issues[i["toString"]] += 1
print("+----------------------------+")
print("|    CS Ticket Services      |")
print("+----------------------------+")
println("Services","Count")
for i in issues :
    total += issues[i]
    println(i,issues[i])
print("+----------------------------+")
println("Total",total)
print("+----------------------------+")