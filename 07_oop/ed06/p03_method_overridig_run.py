# p03_method_overridig_run.py

class Member:
    def show_info(self):
        print("일반 회원")


class AdminMember(Member):
    def show_info(self):
        print("관리자 회원 회원")


def main():
    member = Member()
    admin = AdminMember()

    member.show_info()
    admin.show_info()


if __name__ == "__main__":
    main()    