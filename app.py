import json
import requests

#Api key for snyk org
api_key = "PxkZwk9G42tkJoj6oN5ryG3B7hrm4YllYOOiiWZ8mC8"



response = requests.post(
    "https://api.snyk.io/v1/org",
    headers={"Content-Type":"application/json"},
    data=json.dumps({
      "name": "new-org",
      "groupId": "4a18d42f-0706-4ad0-b127-24078731fbed",
      "sourceOrgId": "6b4a3261-b68f-43a0-9218-1f082e77f879"
    })
)

data = response.json()