import requests

class ScannerService:
    protocol = ""
    host = ""
    port = ""
    path = ""

    post_response = ""
    

    def set_end_point(self, append = True):
        if append:
            self.end_point = self.protocol + self.host + self.port + self.path
        else:
            self.end_point = self.path
    
    def send_get_request(self, headers = ""):
        if headers == "":
            response = requests.get(self.end_point, verify=False)
        else:
            response = requests.get(self.end_point,headers=headers,verify=False)

        return response
    
    def send_post_request(self,headers,data):
        response =  requests.post(self.end_point, headers=headers, data=data, verify=False)
        return response
      
    def print_response(response):
        print("\nResponse --------------------" + response + "\n")

    def print_scanner_end_point(self):
        print("Scanner End Point ----------" + self.end_point + "\n")
        

