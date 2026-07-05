#클래스

#클래스: 빵틀(설계도)
#오브젝트, 객체, 인스턴스: 빵


class Person: #부모 클래스
    def __init__(self, name, age): #constructor 클래스로 어떤 객체를 만들지 먼저 정의하는 함수
        self.name=name
        self.age=age

    def say_hello(self): #Person 클래스로 만든 객체는 say_hello함수를 사용할 수 있음
        print(f"안녕하세요, 저는 {self.name}이고, {self.age}입니다.")


wonie = Person("워니", 20) #객체를 만드는 방법
jenny = Person("제니", 30)

# wonie.say_hello()
# jenny.say_hello()



#상속
class Police(Person): #자식 클래스 -> 부모 클래스에서 정의한 함수를 사용할 수 있음
    # def say_hello(self):
    #     print(f"안녕하세요, 저는 {self.name}입니다. 그리고 제 직업은 경찰이에요.")
    

    def freeze(self):
        print("가만 있으세요!")


person = Person("워니", 20)
police = Police("마이클", 40)

person.say_hello()
police.say_hello() #자식 클래스에 say_hello 함수가 없어도 부모 클래스에 say_hello함수가 있으므로 '안녕하세요, 저는 마이클이고, 40입니다.'가 출력됨

# person.freeze() => 부모 클래스에는 freeze 함수가 없으므로 에러가 뜸






