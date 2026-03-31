#这是我写的第一个有关学生管理系统的小项目
from pathlib import Path
import json

#第二步：确定 JSON 文件路径
BASE_DIR = Path(__file__).parent
FILE_PATH = BASE_DIR / "students.json"
"""解释一下：
__file__ 表示当前 Python 文件
Path(__file__).parent 表示当前文件所在的文件夹
FILE_PATH 就是 students.json 的完整路径"""

#第三步：写“读取数据”的函数
def load_students():
    if not FILE_PATH.exists():
        return []

    with open("FILE_PATH","r",encoding = "utf-8") as f:
        return json.load(f)

#第四步：写“保存数据”的函数
def save_student(student):#总的一次进行学生信息的保存
    with open("FILE_PATH","w",encoding = "utf-8") as f:
        return json.dump(student,f,indent = 4,ensure_ascii = False)

#六、先写一个菜单函数
def show_menu():
    print("\n===== 学生信息管理系统 =====")
    print("1. 查看所有学生")
    print("2. 添加学生")
    print("3. 按学号查找学生")
    print("4. 修改学生信息")
    print("5. 删除学生信息")
    print("0. 退出系统")
"""这个函数的作用就是：
每次循环开始时，把菜单打印出来。"""


#七、开始写功能函数

#1. 查看所有学生
def show_all_students(students):
    if not students:
        print("当前没有学生信息。")
        return

    print("\n----- 所有学生信息 -----")
    for stu in students:#这里的stu就是列表里面每一个元素(本质上是字典)
        print(f"学号：{stu['id']}")   #这一种数据的格式要多加理解
        print(f"姓名：{stu['name']}")
        print(f"年龄：{stu['age']}")
        print(f"性别：{stu['gender']}")
        print(f"手机号：{stu['phone']}")
        print("-" * 25)
#2. 添加学生
def add_student(students):
    student_id = input("请输入学号：").strip()

    for stu in students:
        if stu["id"] == student_id:
            print("该学号已存在，不能重复添加。")
            return
    name = input("请输入姓名：").strip()
    age = input("请输入年龄：").strip()
    gender = input("请输入性别：").strip()
    phone = input("请输入手机号：").strip()

    student = {
        "id": student_id,
        "name": name,
        "age": int(age),
        "gender": gender,
        "phone": phone
    }

    students.append(student)
    save_student(students)
    print("学生信息添加成功。")

#3. 按学号查找学生
def find_student_by_id(students):
    student_id = input("请输入要查找的学号：").strip()

    for stu in students:
        if stu["id"] == student_id:
            print("\n找到该学生：")
            print(f"学号：{stu['id']}")
            print(f"姓名：{stu['name']}")
            print(f"年龄：{stu['age']}")
            print(f"性别：{stu['gender']}")
            print(f"手机号：{stu['phone']}")
            return

    print("没有找到该学号对应的学生。")

#4. 修改学生信息
def update_student(students):
    student_id = input("请输入要修改的学号：").strip()

    for stu in students:
        if stu["id"] == student_id:
            print("已找到该学生，请输入新的信息。")
            stu["name"] = input(f"姓名（原来是 {stu['name']}）：").strip()
            stu["age"] = int(input(f"年龄（原来是 {stu['age']}）：").strip())
            stu["gender"] = input(f"性别（原来是 {stu['gender']}）：").strip()
            stu["phone"] = input(f"手机号（原来是 {stu['phone']}）：").strip()

            save_student(students)
            print("学生信息修改成功。")
            return

    print("没有找到该学号对应的学生。")

#5. 删除学生
def delete_student(students):
    student_id = input("请输入要删除的学号：").strip()

    for stu in students:
        if stu["id"] == student_id:
            students.remove(stu)    #直接暴力删除  remove
            save_student(students)
            print("学生信息删除成功。")
            return

    print("没有找到该学号对应的学生。")


#八、最后写主程序入口
def main():
    students = load_students()  #这里需要让students这一个变量读取到相关的文件数据

    while True:
        show_menu()
        choice = input("请输入你的选择：").strip()

        if choice == "1":
            show_all_students(students)#这里就开始进入每一个详细的功能区域
        elif choice == "2":
            add_student(students)#这里就开始进入每一个详细的功能区域
        elif choice == "3":
            find_student_by_id(students)#这里就开始进入每一个详细的功能区域
        elif choice == "4":
            update_student(students)#这里就开始进入每一个详细的功能区域
        elif choice == "5":
            delete_student(students)#这里就开始进入每一个详细的功能区域
        elif choice == "0":
            print("感谢使用，再见！")#退出
            break
        else:
            print("输入有误，请重新输入。")


if __name__ == "__main__":
    main()
#这一步是把前面的所有功能串起来。
#然后你可以返回之前的文件看一下
#那一个json文件里面多出来了你需要的学生数据
