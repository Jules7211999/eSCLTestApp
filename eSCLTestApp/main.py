
from scanner_service import ScannerService
import time

scanner_path = ["/eSCL/ScannerCapabilities",
                "/eSCL/ScannerStatus",
                "/eSCL/ScanJobs",
                "/NextDocument",
                "/ScanImageInfo"]

scanner_service = ScannerService()

scanner_service.protocol = "https://"
scanner_service.host = "10.191.20.37"
scanner_service.port = ":9096"

scanner_service.path = scanner_path[0]
scanner_service.set_end_point()
response = scanner_service.send_get_request()
print("\n" + response.text + "\n")
print("\n Response Status  Code ----------------------------" + str(response.status_code))


scanner_service.path = scanner_path[2]
scanner_service.set_end_point()

headers  = {"Content-Type":"text/xml"}

xml_data = """
<?xml version="1.0" encoding="UTF-8"?>
<scan:ScanSettings
xmlns:scan="http://schemas.hp.com/imaging/escl/2011/05/03"
xmlns:pwg="http://www.pwg.org/schemas/2010/12/sm">
    <pwg:Version>2.6</pwg:Version>
    <scan:Intent>Photo</scan:Intent>
    <pwg:ScanRegions>
        <pwg:ScanRegion>
            <pwg:Height>1200</pwg:Height>
            <pwg:ContentRegionUnits>escl:ThreeHundredthsOfInches</pwg:ContentRegionUnits>
            <pwg:Width>1800</pwg:Width>
            <pwg:XOffset>0</pwg:XOffset>
            <pwg:YOffset>0</pwg:YOffset>
        </pwg:ScanRegion>
    </pwg:ScanRegions>
    <pwg:InputSource>adf</pwg:InputSource>
    <pwg:DocumentFormat>image/jpeg</pwg:DocumentFormat>
    <scan:BlankPageDetectionAndRemoval>true</scan:BlankPageDetectionAndRemoval>
    <scan:ColorMode>Grayscale8</scan:ColorMode>
</scan:ScanSettings>
"""
response = scanner_service.send_post_request(headers=headers,data=xml_data)
print("\n Response Status  Code ----------------------------" + str(response.status_code))

joburi = response.headers["Location"]
print("Job URI ----------------------------" + joburi)

scanner_service.path = joburi + scanner_path[3]
scanner_service.set_end_point(append=False)
response = scanner_service.send_get_request()
print("\n Response Status  Code ----------------------------" + str(response.status_code))

response_status_code = response.status_code
x = 1

while(response_status_code == 200):
    with open("image" + str(x) + ".jpeg", "wb") as f:
        f.write(response.content)
    response = scanner_service.send_get_request()
    response_status_code = response.status_code
    print("\n Response Status  Code ----------------------------" + str(response.status_code))
    x+= 1
 
































