# p06_ex01.py

# 1) Book 클래스 만들고 제목, 저자, 가격을 인스턴스 변수로 정의하세요. 
#    show_info()메서드로 도서 정보를 출력하세요.

# 2) Book 클래스 publisher = “PCWK 출판사” 클래스 변수를 추가하고, 
#    get_publisher() 클래스 메서드를 작성하세요.

# 3) change_publisher(new_name) 클래스 메서드를 작성하고, 
#    모든 도서 객체가 변경된 출판사명을 참조하는지 확인하세요.

class Book:

    publisher = "PCWK 출판사"

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def show_info(self):
        print(f'제목: {self.title} / 저자: {self.author} / 가격: {self.price}')

    @classmethod
    def get_publisher(cls):
        return cls.publisher

    @classmethod
    def change_publisher(cls, new_name):

        if not new_name.strip():
            raise ValueError("회사명은 필수 입니다.")

        cls.publisher = new_name


def main():

    book1 = Book("파이썬","PCWK",20_000)

    book1.show_info()
    print("변경 전:",Book.get_publisher())

    # 출판사명 변경
    Book.change_publisher("PCWK IT 출판사")

    print("변경 후:", Book.get_publisher())
    
if __name__ == "__main__":
    main()

