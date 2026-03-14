from collections import defaultdict

from slack_sdk import WebClient

# ここにtoken入れると動く
token = "XXX"
user = "XXXX"

client = WebClient(token=token)


def get_reactions_list(cursor):
    response = client.reactions_list(user=user, limit=1000, cursor=cursor)
    return response.data


def sort(emojis):
    return sorted(emojis.items(), key=lambda x: x[1], reverse=True)


def save_file(emojis):
    with open("result.txt", "w") as f:
        for i, (k, v) in enumerate(emojis):
            f.write(f"{i + 1}位 : :{k}: {v}回\n")


if __name__ == "__main__":
    emojis = defaultdict(int)
    has_next = True
    cursor = ""
    while has_next:
        reactions_list = get_reactions_list(cursor)
        for items in reactions_list["items"]:
            reactions_key = "message" if items["type"] == "message" else "file"
            for reaction in items[reactions_key]["reactions"]:
                if user not in reaction["users"]:
                    continue
                emojis[reaction["name"]] += 1
        cursor = reactions_list["response_metadata"]["next_cursor"]
        has_next = cursor != ""
    emojis_sorted = sort(emojis)
    save_file(emojis_sorted)
