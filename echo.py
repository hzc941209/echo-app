import sys  # 导入系统模块，用于获取命令行参数

def echo():
    # 检查命令行参数中是否有 "-s"
    shout = "-s" in sys.argv  
    message = input("please enter something: ")  # 提示用户输入内容
    # 如果有 "-s"，就输出大写内容；否则正常输出
    print(message.upper() if shout else message)  

if __name__ == "__main__":
    echo()  # 当直接运行脚本时，执行 echo 函数git commit -am "refactor: tweak prompt on main"