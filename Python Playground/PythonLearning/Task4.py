def array(arr):
    for i in arr:
        name = i[0]
        four = i[1]
        sixes= i[2]
        twos = i[3]
        threes =i[4]
        singles=i[5]
        total = i[1]*4 + i[2]*6 + i[3]*2+ i[4]*3 + i[5]*1
        print(name,four,sixes,twos,threes,singles,total)

arr = [['sachin',10,6,2,3,5],['kohli',15,10,5,1,10],['ponting',8,10,2,1,4]]
array(arr)