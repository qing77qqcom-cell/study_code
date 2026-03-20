class UserSystem:
    def __init__(self):
        # 用列表模拟“数据库”，存所有用户
        self.users = []

    # 注册：判断用户名是否已存在
    def register(self, username, password):
        # 1. 检查用户名是否重复
        for user in self.users:
            if user["username"] == username:
                return False, "用户名已存在"

        # 2. 不重复就添加
        self.users.append({
            "username": username,
            "password": password
        })
        return True, "注册成功"

    # 登录：校验用户名和密码
    def login(self, username, password):
        for user in self.users:
            if user["username"] == username and user["password"] == password:
                return True, "登录成功"
        return False, "用户名或密码错误"

    # 查看所有用户（测试用）
    def show_all_users(self):
        return self.users


# -------------- 测试 --------------
if __name__ == "__main__":
    # 创建系统对象
    system = UserSystem()

    # 注册
    print(system.register("zhangsan", "123456"))
    print(system.register("lisi", "654321"))
    print(system.register("zhangsan", "111111"))  # 重复，失败

    print("所有用户：", system.show_all_users())

    # 登录
    print(system.login("zhangsan", "123456"))   # 成功
    print(system.login("zhangsan", "wrong"))   # 失败