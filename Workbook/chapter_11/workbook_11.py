## WORKED EXAMPLE 1: Parts of a URL
from urllib.parse import urlparse, parse_qs
url = urlparse("http://localhost:8000/posts?limit=2")
print(url.scheme, url.hostname, url.port)
print(url.path)
print(parse_qs(url.query))

# WORKED EXAMPLE 2: Methods and intent
operations = {"GET": "read", "POST": "create",
    "PUT": "replace/update", "DELETE": "remove"}
for method, intent in operations.items():
    print(method, intent)

# WORKED EXAMPLE 3: Status and body
import json
status = 201
body = '{"id": "p1", "title": "Hello"}'
if 200 <= status < 300:
    post = json.loads(body)
    print(post["title"])
    print(status == 204)

# WORKED EXAMPLE 4: Headers and origin
headers = {"Content-Type": "application/json"}
origin = "http://localhost:5173"
api_origin = "http://localhost:8000"
print(headers["Content-Type"])
print(origin == api_origin)

# EXERCISE 1: Response classifier
def classify_status(status):
    if 200 <= status < 300:
        return "success"
    elif 400 <= status < 500:
        return "client error"
    elif 500 <= status < 600:
        return "server error"
    else:
        return "unknown"
print(classify_status(200))
print(classify_status(404))
print(classify_status(500))
print(classify_status(600))

# EXERCISE 2: API contract
status : 204
body : None
get_response = [
    {"id": "p1", "title": "Hello"},
    {"id": "p2", "title": "Welcome"}
]
delete_response = None

print(get_response)
print(delete_response)
