class Bank:
    def __init__(self,name,location,code):
        self.name=name
        self.location=location
        self.code=code

class Person:
    def __init__(self,fname,lname,age,mob_number,net_income,month_salary,address,unique_id):
        self.fname=fname
        self.lname=lname
        self.age=age
        self.mob_number=mob_number
        self.net_income=net_income
        self.month_salary=month_salary
        self.address=address
        self.unique_id=unique_id

class Detail(Bank,Person):
    def __init__(self,name,location,code,fname,lname,age,mob_number,net_income,month_salary,address,unique_id):
      Bank.__init__(self,name,location,code)
      Person.__init__(self,fname,lname,age,mob_number,net_income,month_salary,address,unique_id)

    def Loan(self):
        i = int(input("'-----Personal Details----' ,\nSelect the type of loan : \n1.Personal_loan \n2.Home_loan\n3.Education_loan\n"))
        if i==1:
            if self.age>=20 and self.age<=45 and self.net_income>=300000 and self.net_income<=500000 and self.month_salary>=25000 and self.month_salary<=40000:
                print("Personal Loan amount sanctioned 5L")
            elif self.age>=20 and self.age<=45 and self.net_income>=500000 and self.net_income<=700000 and self.month_salary>=35000 and self.month_salary<=55000:
                print("Personal Loan amount sanctioned 7L")
            elif self.age>=20 and self.age<=45 and self.net_income>=700000 and self.net_income<=1000000 and self.month_salary>=55000 :
                print("Personal Loan amount sanctioned 10L")
            else:
                print("Not eligible for loan")

        if i==2:
            if self.age>=20 and self.age<=50 and self.net_income>=700000 :
                print("Home Loan amount sanctioned 10L")
            elif self.age>=20 and self.age<=50 and self.net_income>=900000:
                print("Home Loan amount sanctioned 15L")
            elif self.age>=20 and self.age<=50 and self.net_income>=1000000 :
                print("Home Loan amount sanctioned 20L")
            else:
                print("Not eligible for loan")

        if i==3:
            if self.age>=20 and self.age<=30 and self.net_income>=300000 and self.net_income<=500000 :
                print("Educational Loan amount sanctioned 3L")
            elif self.age>=20 and self.age<=30 and self.net_income>=500000 and self.net_income<=700000:
                print("Educational Loan amount sanctioned 5L")
            elif self.age>=20 and self.age<=30 and self.net_income>=700000 and self.net_income<=900000:
                print("Educational Loan amount sanctioned 7L")
            elif self.age>=20 and self.age<=30 and self.net_income>=900000:
                print("Educational Loan amount sanctioned 9L")
            else:
                print("Not eligible for loan")

d1=Detail('HDFC','Hyderabad','1231','Abhay','Badwaik',22,8421416383,470000,26000,'Nagpur',31)
print('-----Bank Details------','\nBank: ',d1.name,'\nLocation:',d1.location,'\nCode:',d1.code,'\n')
print('-----Personal Details----','\nFirst Name:',d1.fname,'\nLast Name:',d1.lname,'\nAge:',d1.age,'\nMobile Number:',d1.mob_number,'\nNet Income:',d1.net_income,'\nMonth Salary:',d1.month_salary,'\nAddress:',d1.address,'\nUnique Code:',d1.unique_id)
d1.Loan()
