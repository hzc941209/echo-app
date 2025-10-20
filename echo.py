import sys 

def echo():
    shout = "-s" in sys.argv  
    message = input("please enter something: ")  

    print(message.upper() if shout else message)  

if __name__ == "__main__":
    echo()  #  用法：运行 python echo.py 时正常输出；运行 python echo.py -s 时以大写形式输出