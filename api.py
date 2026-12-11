"""Synthetic REST API: no external services or real data."""
import json

def application(environ, start_response):
    def respond(status, payload):
        data = json.dumps(payload, sort_keys=True).encode("utf-8")
        start_response(status, [("Content-Type","application/json"),("Content-Length",str(len(data)))])
        return [data]
    if environ.get("REQUEST_METHOD") != "GET":
        return respond("405 Method Not Allowed", {"error":"method_not_allowed"})
    path = environ.get("PATH_INFO","")
    if not path.startswith("/items/"):
        return respond("404 Not Found", {"error":"not_found"})
    item = path.removeprefix("/items/")
    if not item.isascii() or not item.isdecimal() or len(item)>6 or int(item)<1:
        return respond("400 Bad Request", {"error":"invalid_id"})
    item_id = int(item)
    if environ.get("HTTP_X_SYNTHETIC_FAILURE") == "1":
        return respond("503 Service Unavailable", {"error":"dependency_unavailable"})
    if item_id != 1:
        return respond("404 Not Found", {"error":"not_found"})
    return respond("200 OK", {"id":1,"name":"Synthetic widget","active":True})
