import io
import json
import unittest
from wsgiref.util import setup_testing_defaults
from wsgiref.validate import validator
from api import application

def request(path, failure=False):
    env = {}
    setup_testing_defaults(env)
    env.update(REQUEST_METHOD="GET", PATH_INFO=path, QUERY_STRING="", **{"wsgi.input":io.BytesIO(b""),"wsgi.errors":io.StringIO()})
    if failure:
        env["HTTP_X_SYNTHETIC_FAILURE"]="1"
    result={}
    def start(status, headers, exc_info=None):
        result["status"]=int(status.split()[0])
        result["headers"]=dict(headers)
        return lambda data: None
    response=validator(application)(env,start)
    try:
        body=b"".join(response)
    finally:
        response.close()
    return result["status"],result["headers"],json.loads(body),len(body)

class FunctionalTests(unittest.TestCase):
    def test_T01_valid(self):
        status, _, data, _=request("/items/1")
        self.assertEqual(status,200)
        self.assertEqual(data,{"id":1,"name":"Synthetic widget","active":True})
    def test_T02_invalid(self):
        status, _, data, _=request("/items/bad")
        self.assertEqual((status,data),(400,{"error":"invalid_id"}))
    def test_T03_missing(self):
        status, _, data, _=request("/items/2")
        self.assertEqual((status,data),(404,{"error":"not_found"}))
    def test_T04_dependency_failure(self):
        status, _, data, _=request("/items/1",True)
        self.assertEqual((status,data),(503,{"error":"dependency_unavailable"}))
    def test_T05_contract(self):
        status, headers, data, size=request("/items/1")
        self.assertEqual(status,200)
        self.assertEqual(headers["Content-Type"],"application/json")
        self.assertEqual(int(headers["Content-Length"]),size)
        self.assertEqual(set(data),{"id","name","active"})
        self.assertIs(type(data["id"]),int)
        self.assertIs(type(data["name"]),str)
        self.assertIs(type(data["active"]),bool)

if __name__=="__main__":
    unittest.main(verbosity=2)
