# print("hello")

x=10 #데이터 타입: 정수형
y="10" #데이터 타입: 문자형

#캐스팅: 데이터 타입을 바꿔주는 과정
print(x+int(y))



#자료 구조
#리스트, 딕셔너리, 집합(set), 튜플

#리스트
y=[] #리스트는 [] 괄호를 사용해서 만든다
z=[1,2,3]
a=['a','b','c']
b=['a',1,'b',2]

#이미 만들어진 리스트에 뭐를 더 추가하는 방법 = append
b.append('c')
print(b)


#리스트 맨 끝 요소 빼는 방법 = pop
b.pop()
print(b)


fruits = ['apple', 'banana', 'cherry']
print(fruits[1])


#====================================================


#딕셔너리
x={'name':'Wonie', 'age':20, 0:'hello'} # {key:value} 구조로 저장
print(x['name']) #딕셔너리는 key로 접근할 수 있음
print(x[0])

#딕셔너리에 새로운 키:밸류 넣는 방법
x['height']=100
print(x)


#기존값을 바꿀 수도 있음
x['name']='Jenny'
print(x)


#아예 키 밸류를 지우는 방법
del x['name']
print(x)



#======================================================================

#반복문

# for i in range(10):
#     print("hello world")


#while문
i=0
while(i<5):
    print("hello!!!!!")
    i=i+1




#======================================================================

#조건문

name = "Wonie"
age=50

if name == "Wonie":
    print("Wonie입니다")
elif name == "Jenny":
    print("Jenny입니다")
else:
    print("아무개입니다")


if name =="Wonie" and age==20:
    print("Wonie입니다")
elif name=="Wonie" and age!=20:
    print("다른 Wonie입니다")
elif name=="Wonie" or name=="Jenny":
    print("Wonie나 Jenny 둘 중 한 명입니다")
else:
    "아무개입니다"