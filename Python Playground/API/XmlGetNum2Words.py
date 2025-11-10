import requests

# URL for the SOAP request
url = "https://www.dataaccess.com/webservicesserver/NumberConversion.wso"

# SOAP envelope (XML structure) with the ID parameter
soap_request = """<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <NumberToWords xmlns="http://www.dataaccess.com/webservicesserver/">
      <ubiNum>786
      </ubiNum>
    </NumberToWords>
  </soap:Body>
</soap:Envelope>"""

# Add the Content-Type header for SOAP XML request
headers = {
    'Content-Type': 'text/xml; charset=utf-8'
}

# Send the POST request
response = requests.post(url, data=soap_request, headers=headers, verify=False)

# Check if the request was successful
if response.status_code == 200:
    print("Request was successful.")
    print("Response:", response.text)
else:
    print("Request failed with status code", response.status_code)
    print("Error:", response.text)