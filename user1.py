class User:
    
    def __init__(self, name, email, password):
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
            
user1 = User('홍길동', 'hong@gmail.com', '123456')

user2 = User('김철수', 'kim@gmail.com', '654321')


print(user1.name, user1.email, user1.password)
print(user2.name, user2.email, user2.password)