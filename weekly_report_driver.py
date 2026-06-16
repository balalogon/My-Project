import sys
import os
from subprocess import PIPE, Popen, STDOUT
import json

def clean(input_str):
    input_str =  input_str.replace("\t"," | ")
    return " | " + input_str.replace("\n"," | \n")
def shell_cmd(cmd):
    run_process = Popen(cmd, stdout=PIPE, stderr=PIPE, shell=True)

    std_out, std_err = run_process.communicate()
    return_code = run_process.returncode
    if return_code != 0:
        raise Exception('Error in running the shell command -> {cmd}\nError Message -> {std_err}'\
            .format(cmd=cmd, std_err=std_err.decode('utf-8')))
    return (return_code, std_out, std_err)

### GET all the data 
#shell_cmd("python get_CS_Tickets_for_last_5_weeks.py")
#shell_cmd("python get_CS_Emerging_Tickets_for_last_5_weeks.py")
#shell_cmd("python get_Bigdata_Tickets_for_last_5_weeks.py")

#rc,big_data,err = shell_cmd("python Bigdata_Tickets_ack_response_calculator.py")
#rc,cs_emerging,err = shell_cmd("python CS_Emerging_Tickets_ack_response_calculator.py")
#rc,cs_tickets,err = shell_cmd("python CS_Tickets_ack_response_calculator.py")
rc,pd_related,err = shell_cmd("python weekly_pd_analyze.py")
#print(clean(big_data) + clean(cs_emerging)+ clean(cs_tickets))
#print(clean(big_data)  + clean(cs_emerging) + clean(cs_tickets))
print(pd_related)