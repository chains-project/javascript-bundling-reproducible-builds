
import analyse_utils
import os

fp ="data/github_projects/5_30-seconds-of-code.json"

data = analyse_utils.read_json(fp)

diff = data["diff"]

print(len(diff))

x = analyse_utils.diff_recurse(diff)



D="diff-30-seconds-of-code"
os.makedirs(D,exist_ok=True)

for i, elem in enumerate(x):
    p = elem["joined_path"]
    diff = elem["unified_diff"]
    print(p)
    diff_fp = os.path.join(D,f"{i}.diff")
    s = p +"\n" + diff 
    with open(diff_fp,"w") as f:
        f.write(s)
    # print(elem.keys())
    # sprint(elem["unified_diff"])