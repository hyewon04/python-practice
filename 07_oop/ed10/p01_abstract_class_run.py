# p01_abstract_class_run.py

import math
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):

    def __init__(self, radius:float)->None:

        self.radius = radius

    def area(self)->float:
        return math.pi*self.radius**2

class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self)->float:
        return self.width*self.height

class Triangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self)->float:
        return (self.width*self.height)/2
        
    

def main():

    # 추상 클래스는 스스로 인스턴스 생성 불가
    # shape = Shape()

    # circle = Circle(3)
    # print(f"원 넓이: {circle.area():.2f}")

    shapes:list[Shape] = [Circle(3), Rectangle(10,5), Triangle(10,5)]

    for shape in shapes:
        print(f"{type(shape).__name__}:{shape.area():.2f}")

if __name__ == "__main__":
    main()

