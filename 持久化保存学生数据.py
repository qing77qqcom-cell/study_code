import json
#json是一种数据格式，python中有json模块来处理它。像字典、列表，用来存数据、跨语言传数据，比如前后端、程序之间
#1.python对象到JSON字符串 json_str = json.dumps({"name": "小明", "age": 20})
#2. JSON 字符串 → Python 对象 data = json.loads('{"name":"小明","age":20}')

# 文件名：用来持久化保存学生数据。约定大写为常量
STUDENT_FILE = "students.json"

def load_students():
    """从 JSON 文件加载学生列表，异常处理文件不存在等情况"""
    try:
        with open(STUDENT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        # 文件不存在就返回空列表
        return []
    except Exception as e:
        print("加载数据出错:", e)
        return []

def save_students(students):
    """保存学生列表到 JSON 文件"""
    try:
        with open(STUDENT_FILE, "w", encoding="utf-8") as f:
            json.dump(students, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("保存失败:", e)

def add_student(students):
    """添加学生：学号、姓名、年龄"""
    sid = input("请输入学生学号：").strip()
    name = input("请输入学生姓名：").strip()

    # 异常处理：年龄必须是数字
    try:
        age = int(input("请输入学生年龄：").strip())
    except ValueError:
        print("年龄必须是数字！添加失败")
        return

    # 学号不能重复
    for s in students:
        if s["sid"] == sid:
            print("该学号已存在！")
            return

    student = {
        "sid": sid,
        "name": name,
        "age": age
    }
    students.append(student)
    save_students(students)
    print("添加成功！")

def show_students(students):
    """展示所有学生"""
    if not students:
        print("暂无学生信息")
        return

    print("\n===== 学生列表 =====")
    for i, s in enumerate(students, 1):
        print(f"{i}. 学号：{s['sid']} | 姓名：{s['name']} | 年龄：{s['age']}")
    print()

def search_student(students):
    """按学号查询学生"""
    sid = input("请输入要查询的学号：").strip()
    for s in students:
        if s["sid"] == sid:
            print(f"找到学生：{s}")
            return
    print("未找到该学生")

def update_student(students):
    """修改学生信息"""
    sid = input("请输入要修改的学号：").strip()
    for s in students:
        if s["sid"] == sid:
            new_name = input("新姓名（回车不修改）：").strip()
            new_age = input("新年龄（回车不修改）：").strip()

            if new_name:
                s["name"] = new_name

            if new_age:
                try:
                    s["age"] = int(new_age)
                except ValueError:
                    print("年龄格式错误，未修改年龄")

            save_students(students)
            print("修改成功！")
            return
    print("未找到该学生")

def delete_student(students):
    """删除学生"""
    sid = input("请输入要删除的学号：").strip()
    for i, s in enumerate(students):
        if s["sid"] == sid:
            del students[i]
            save_students(students)
            print("删除成功！")
            return
    print("未找到该学生")

def main():
    students = load_students()
    while True:
        print("\n===== 学生信息管理系统 =====")
        print("1. 添加学生")
        print("2. 查看所有学生")
        print("3. 查询学生")
        print("4. 修改学生")
        print("5. 删除学生")
        print("0. 退出系统")

        choice = input("请输入功能编号：").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "0":
            print("退出系统，再见！")
            break
        else:
            print("输入无效，请重新选择")
#__name__是python的内置变量。别人可以导入此文件的函数用，但不会执行main函数
if __name__ == "__main__":
    main()