def tub_sonlar(list1):
    list2 = []
    for son in list1:
        if son > 1:
            for i in range(2, son):
                if son % i == 0:
                    break
            else:
                list2.append(son)
    return list2

royxat = [12, 13, 14, 15, 16, 17, 18, 19, 20]
print(tub_sonlar(royxat))

n=int(input("Istalgan son kiriting: "))
print("bu tub sonlar ro'yxati:", tub_sonlar(list(range(2, n+1))))
  