class User:
    
    def say_hello(self):
        print(f'안녕하세요! 저는 {self.name}입니다!')
        
    def login(self, email, password):
        if self.email == email and self.password == password:
            print(f'{self.name}님 환영합니다!')
            self.say_hello()
        else:

            print('이메일 또는 비밀번호가 틀렸습니다.')
            
user1 = User()

user1.name = '홍길동'
user1.email = 'hong@gmail.com'
user1.password = '123456'

user1.login('hong@gmail.com', '123456')