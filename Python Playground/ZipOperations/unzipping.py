from zipfile import ZipFile

with ZipFile("/home/bandaru/Desktop/ZipOperations/unzipping/ZipoF.zip", 'r') as zObject:

    zObject.extractall(path = "/home/bandaru/Desktop/ZipOperations/unzipping")
print("Extraction Completed")


# el=driver.find_element(By.TAG_NAME,"table")
# table_html =el.get_attribute('outerHTML')
# soup = BeautifulSoup(table_html, 'html.parser')
# rows = soup.find_all('tr')
# headings=[th.get_text() for th in rows[0].find_all('td')]
# print(headings)
# data=[]
# for row in rows[1:]:
#     value1=[th.get_text() for th in row.find_all('td')]
#     cells={headings[i]:value1[i] for i in range(len(headings))}
#     data.append(cells)
# print(data)
#
# l=2
# for d in data:
#     ws["H" + str(l)] = d["STATUS"].strip()
#     ws["G" + str(l)] = d["PAN NUMBER"].strip()
#     l+=1
#
# k=2
# for z in list1:
#     txt = open(f"/home/bandaru/Downloads/ABHAY/{z['AccountNumber']}.txt")
#     t1=txt.read()
#     # print(t1)
#     f=t1.split("\n")
#     # print(f)
#     list2=[]
#     for i in f:
#         if i!='':
#             t=i.split(":")
#             # print(t)
#             val=t[1].strip()
#             list2.append(val)
#     ws["B"+str(k)]=list2[1]
#     ws["C"+str(k)]=list2[2]
#     ws["D"+str(k)]=list2[3]
#     ws["E"+str(k)]=list2[4]
#     ws["F"+str(k)]=list2[5]
#     k+=1
#     print(list2)