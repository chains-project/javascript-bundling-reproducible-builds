import json
import analyse_utils
fp = "data/github_projects/280_FreeTube.json"


data = analyse_utils.read_json(fp)

print(data["build1"].keys())
print(data["build1"]["build_log_out"])
# print(data["build1"]["build_log_err"])

# print(data["build2"]["build_log_out"])
