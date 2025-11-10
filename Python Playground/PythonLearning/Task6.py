class list:
    def odd_even(self, l,l1,l2):
        for i in l:
            if i% 2 == 0:
                l1+=[i]
            else:
                l2+=[i]
        print("Even" ,l1,"\n","odd",l2)
l1=list()
l1.odd_even([1,2,3,4,5,6,7,8],[],[])






#