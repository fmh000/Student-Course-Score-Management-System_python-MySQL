from tkinter import *
import course_class
import teacher_class
import pymysql
from tkinter import messagebox


def judge():

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    login_name=user_entry.get()
    login_pwd=password_entry.get()
    # 非空判断
    if not login_name or not login_pwd:
        messagebox.showwarning("提示", "账号或密码不能为空！")
        return None

    try:
        db = pymysql.connect(host=host,
            user=user,
            password=password,
            database=database,
            charset=charset)
        cursor = db.cursor()
        #先查学生表
        sql = "select s.sno from s where s.logn = %s and s.pswd = %s"
        cursor.execute(sql, (login_name, login_pwd))
        student_result = cursor.fetchall()
        if student_result:
            db.close()
            return ("student", student_result[0][0])  # 返回学生身份+学号
        #再查老师表
        sql = "select t.tname from t where t.logn=%s and t.pswd=%s"
        cursor.execute(sql, (login_name, login_pwd))
        teacher_result = cursor.fetchall()
        if teacher_result:
            db.close()
            return ("teacher", teacher_result[0][0])  # 返回老师身份+姓名

        # 都不对
        cursor.close()
        db.close()
        messagebox.showerror("错误", "账号或密码错误！")
        return None

    except Exception as e:
        messagebox.showerror("数据库错误", str(e))
        return None

def start():
    # 学生登录成功
    #return ("student", "s1")
    # 老师登录成功
    #return ("teacher", "王老师")
    result = judge()
    # judge() 现在返回的是：成功=(身份, 名字)，失败=None
    if result is not None:
        root.destroy()  # 关闭登录窗口
        # 解包正确的返回值
        identity, name = result

        # 判断账号是学生还是老师
        if identity =="student":
            c=course_class.course(name)
            c.start()
        #如果不是就进入老师
        else:
            t=teacher_class.Teacher(name)
            t.start()
    else:#如果输错了就提示
        Label(root, text="用户名或密码错误，请重新输入").grid(row=3, column=1)

root = Tk()#用tk函数创建窗口
root.title("用户登录界面")
root.geometry("300x200")

Label(root,text="用户名").grid(row=0,column=0)
user_entry = Entry(root,width=15)#创建一个输入框起名叫做user_entry
user_entry.grid(row=0,column=1)
Label(root,text="密码").grid(row=1,column=0)
password_entry = Entry(root,width=15)#密码输入框
password_entry.grid(row=1,column=1)

star_button = Button(root,text="登陆",command=start) #开始按钮写着登录 接着开始
star_button.grid(row=2,column=1)
root.mainloop()#保持窗口运行