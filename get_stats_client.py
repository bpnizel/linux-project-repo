from SshToServer import SshToServer
from append_to_csv import appendToCsv
import json

my_Ssh = SshToServer(r"C:\Users\pnize\Desktop\nadav_plans\linux\linux_project\my-key-pair (1).pem", "54.242.139.19", "ubuntu")

command = "python3 /home/ubuntu/get_stats_server.py"
stdout, stderr = my_Ssh.runRemoteCommand(command)

if stderr:
    print("Error, " + str(stderr))
else:
    meta_data = json.loads(stdout.strip())

    for key in meta_data:
        print(key + ": " + str(meta_data[key]))

    csv_path = r"C:\Users\pnize\Desktop\nadav_plans\linux\linux_project\stats_file"
    if not csv_path.endswith(".csv"):
        csv_path += ".csv"

    appendToCsv(csv_path, meta_data)
    print("data saved " + str(csv_path))