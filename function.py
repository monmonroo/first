#함수
# def say_hello(name): #name==매개변수
#     print("hello "+name)


# say_hello("Wonie")



fruits = ['사과', '사과', '바나나', '바나나', '딸기', '딸기', '키위', '수박', '수박', '구아바', '사과', '사과']

# def is_number_of_apples_more_than_2(fruits):
#     num_fruits={}
#     for fruit in fruits:
#         if fruit in num_fruits:
#             num_fruits[fruit]+=1
#         else:
#             num_fruits[fruit]=1

#     return num_fruits['사과']>2 #사과가 2개 초과인지 true/false로 return


def is_number_of_fruit_more_than_num(fruits, fruit, num):
    num_fruits={}
    for fruit in fruits:
        if fruit in num_fruits:
            num_fruits[fruit]+=1
        else:
            num_fruits[fruit]=1
        
    return num_fruits[fruit]>num


print(is_number_of_fruit_more_than_num(fruits, '사과', 5))