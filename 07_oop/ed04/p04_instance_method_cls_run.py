# p04_instance_method_cls_run.py

class Member:

    company_name = "PCWK Academy"

    def __init__(self,member_id,name):
        self.member_id = member_id
        self.name = name

    def show_info(self):
        # print(f'회사명: {self.company_name}')  비추천
        print(f'회사명: {Member.company_name}') # 일반적으로 사용하는 방법
        print(f'회사명: {type(self).company_name}')

        print(f'회원 ID: {self.member_id}')
        print(f'이름: {self.name}')


def main():

    member  = Member("user01","이상무")

    member.show_info()


if __name__ == "__main__":
    main()