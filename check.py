import json

def names(path, key=None):
    data = json.load(open(path, encoding="utf-8"))
    if key:
        data = data[key]
    return {item["string_list_data"][0]["value"] for item in data}

followers = names("followers_1.json")
following = names("following.json", "relationships_following")

for user in sorted(following - followers):
    print(user)
