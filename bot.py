import os, re, sys, requests
from requests_oauthlib import OAuth1

url, yazi = sys.argv[1], sys.argv[2]
tweet_id = re.search(r"status/(\d+)", url).group(1)

auth = OAuth1(
    os.environ["X_API_KEY"],
    os.environ["X_API_SECRET"],
    os.environ["X_ACCESS_TOKEN"],
    os.environ["X_ACCESS_TOKEN_SECRET"],
)

r = requests.post(
    "https://api.x.com/2/tweets",
    auth=auth,
    json={"text": yazi, "reply": {"in_reply_to_tweet_id": tweet_id}},
)
print(r.status_code, r.text)
