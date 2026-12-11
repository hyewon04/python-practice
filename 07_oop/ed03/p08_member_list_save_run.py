# p08_member_list_save_run.py

class Member:
    # 소스 정리: shift + alt + f
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email

    def show_info(self):
        print(f"{self.member_id} / {self.name} / {self.email}")


def main():

    members = []

    print("회원 추가")
    members.append(Member("user11","상순11","jame11@naver.com"))
    members.append(Member("user12","상순12","jame12@naver.com"))
    members.append(Member("user13","상순13","jame13@naver.com"))


    print("===== 전체 회원 목록 =====")
    for member in members:
        member.show_info()

    print("전체 회원 수:", len(members))


if __name__ == "__main__":
    main()