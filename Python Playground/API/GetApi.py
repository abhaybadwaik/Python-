import requests
from openpyxl.reader.excel import load_workbook

def get_posts():
    # Define the API endpoint URL
    url = 'https://jsonplaceholder.typicode.com/comments?postId=1'

    # Make a GET request to the API endpoint using requests.get()
    response = requests.get(url)

    # Check if the request was successful (status code 200)
    if response.status_code == 200:
        posts = response.json()  # This will be a Python list of dictionaries
        return posts
    else:
        print('Error:', response.status_code)
        return None
    
# Fetch the data
res = get_posts()

# Check if the result is not None
if res:
    print(type(res))  # Should print <class 'list'>
    print(res)  # Prints the list of dictionaries
else:
    print("Failed to fetch data.")

wb = load_workbook('/home/bandaru/Desktop/APIConnect/ApiGet.xlsx')
print(wb)
sheet = wb['Sheet1']
print(sheet)
headers = [cell.value for cell in sheet[1]]
print(headers)

# Write data to the Excel sheet
k = 2
for i in res:
    sheet['A' + str(k)] = i['postId']
    sheet['B' + str(k)] = i['id']
    sheet['C' + str(k)] = i['name']
    sheet['D' + str(k)] = i['email']
    sheet['E' + str(k)] = i['body']
    k += 1

# Save and close the workbook
wb.save('/home/bandaru/Desktop/APIConnect/ApiGet.xlsx')
wb.close()
