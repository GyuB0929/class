class User:
    
    def __init__(self, name, email, password): # 2. __init__() 메소드 호출
        self.name = name
        self.email = email
        self.password = password
    
    def say_hello(self):
        print(f'안녕하세요! 저는 {self.name}입니다!')
        
    def login(self, email, password):
        if self.email == email and self.password == password:
            print(f'{self.name}님 환영합니다!')
            self.say_hello()
        else:

            print('이메일 또는 비밀번호가 틀렸습니다.')
            
    def __str__(self):
        return f'사용자: {self.name}, 이메일: {self.email}'
            
user1 = User('홍길동', 'hong@gmail.com', '123456') # 1. User 인스턴스 생성

user2 = User('김철수', 'kim@gmail.com', '654321')

print(user1)
print(user2)
user1.login(user1)
