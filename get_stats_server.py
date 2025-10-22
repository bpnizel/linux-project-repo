import time
import json
import subprocess

def getStatsServerSide():
    severity_list = ["INFO", "WARN", "ERROR"]
    meta_data = {"timestamp": int(time.time())}
   
    for sev in severity_list:
        command = "grep -i " + sev + " /var/log/syslog | wc -l"
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        meta_data[sev] = result.stdout.strip()  

    print(json.dumps(meta_data))

if __name__ ==  "__main__":
    getStatsServerSide()







    
        
        



