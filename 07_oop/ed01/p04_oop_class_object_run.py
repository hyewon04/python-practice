# p04_oop_class_object_run.py

class Car:

    # 생성자
    def __init__(self, color, model):
        self.color = color
        self.model = model
        self.speed = 0     # 처음은 무조건 0이기 때문에 따로 집어넣음

    # 가속
    def accelerate(self,value):
        self.speed += value

    # 자동차 정보
    def show_info(self):
        print(f'모델명: {self.model}')
        print(f'색상명: {self.color}')
        print(f'속도: {self.speed}km/h')

def main():

    # 객체 생성
    car1 = Car("흰색", "그랜저")
    car2 = Car("빨간색", "테슬라")

    # 메서드 호출
    car1.accelerate(30)
    car2.accelerate(50)

    print("=== 첫 번째 자동차 ===")
    car1.show_info()

    print("\n=== 두 번째 자동차 ===")
    car2.show_info()

    print(type(car1))
    print(isinstance(car1, Car))

if __name__ == "__main__":
    main()