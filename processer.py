import os

logs_dir = os.path.join(os.path.dirname(__file__), "logs")

def analyize_log(log_name):
    log_path = os.path.join(logs_dir, log_name)
    #Checks if the log file exists
    if not os.path.exists(log_path):
        return 404
    
    LogCount = 0
    ErrorCount = 0
    users = {}
    log_occurence = {}

    content = open(log_path).read()
    lines = content.split("\n")

    for line in lines:
        parsed_line = line.split(" ")
        LogCount += 1
        if parsed_line[2] == "ERROR":
            ErrorCount += 1

        #Checks to find log type and count occurence
        log_type = parsed_line[2]+" "+parsed_line[3]+" "+parsed_line[4]
        if log_type in log_occurence:
            log_occurence[log_type] += 1
        else:
            log_occurence[log_type] = 1

        #Checks to find unique users
        for part in parsed_line:
            if part.startswith("userId="):
                user = part.split("=")[1]
                if user in users:
                    users[user] += 1
                else:
                    users[user] = 1
    userlist = list(users.keys())

    most_common_log = ("", 0)                
    for log_type, count in log_occurence.items():
        if count > most_common_log[1]:
            most_common_log = (log_type, count)

    return {
        "total_logs": LogCount,
        "error_logs": ErrorCount,
        "unique_users": userlist,
        "most_common_log": most_common_log[0],
    }