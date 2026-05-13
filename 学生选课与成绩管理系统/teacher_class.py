from tkinter import *
import tets

class Teacher:
    def __init__(self,window_name):
        self.window_name=window_name
        self.root = Tk()  #使用函数tk创建窗口
        self.root.title(window_name)  #窗口的标题是window_name
        self.root.geometry("900x400")  #使用geometry函数创建窗口大小

        self.course_label = Label(self.root, text="请选择课程名：")#Label=显示文字的组件 self.root = 放在主窗口里 text="请选择课程名：" = 显示的文字 作用：提示用户
        self.student_label = Label(self.root, text="已选修此课程的学生：")

        self.student_text = Text(self.root, width=20, height=10)#创建一个存学生姓名的文本框 宽20长10 需要往里面添加学生姓名
        self.lb = Listbox(self.root, width=20, height=10)#Listbox 是选项列表（点选课程）是空的需要往里面添加课程名称数据

        Label(self.root,text="学号：").grid(row=3,column=3)#grid( ) = 布局方式（像表格一样摆放） 把学号放在第三行第三列
        Label(self.root, text="成绩：").grid(row=5, column=3)#把成绩放在第五行第三列
        self.student_id_entry = Entry(self.root, text="学号",width=5)#entry是输入框 文本默认是学号 宽度是5
        self.student_score_entry = Entry(self.root, text="成绩",width=5)
        self.student_button = Button(self.root, text="查询", command=self.find_score)#botton按钮 command=self.find_score点一下这个按钮，就会执行 find_score 这个函数
        self.score_button =Button(self.root, text="输入成绩", command=self.change_score)#command= 后面写的是：你点按钮要干什么


    def first_window(self):#摆界面 这是一个初始化函数 作用：把界面上的所有文字、框、按钮，一次性摆放到窗口里
        self.course_label.grid(row=1, column=0)#把"请选择课程名"放在第一行
        self.student_label.grid(row=1, column=1)
        self.student_text.grid(row=2, column=1)
        var = StringVar()#这个是 Tkinter 专用的变量 比如：存选中的课程名、学生名等


        for item in tets.find_teacher_course(self.window_name):#查老师教的课 把老师教的课都添加进去
            self.lb.insert(END, item)#添加科目
        self.lb.grid(row=2, column=0)
        self.student_id_entry.grid(row=4, column=3)#学号输入框
        self.student_score_entry.grid(row=6, column=3)#成绩输入框
        # 查询
        self.student_button.grid(row=4, column=0)#查成绩按钮
        # 输入成绩
        self.score_button.grid(row=4, column=1)#输入成绩按钮
#**********
    # 查询选了该老师该课的学生成绩
    def find_score(self):
        cname = self.lb.get(self.lb.curselection())#self.lb.curselection()拿到你鼠标点的那一行 get得到你选的课程名赋值给cname
        self.student_text.delete(1.0, END)#把右边显示学生的大文本框全部清空 为了放新的查询结果 1.0是文本框的最开头一直删到最后
        tets.find_student_score(self.student_text, cname, self.window_name)#根据cname找选了这门课的学生


    #修改成绩
    def change_score(self):
        sno = self.student_id_entry.get()#得到学号
        grade = self.student_score_entry.get()#得到新成绩

        selected = self.lb.curselection()
        if not selected:
            Tk.messagebox.showwarning("提示", "请先选择一门课程！")
            return
        cname = self.lb.get(selected[0])#得到课程名
        tets.change_score(sno, grade, cname)#把这些信息传给数据库
        self.find_score()#在类里面调用自己的函数要加self

    def start(self):
        self.first_window()
        self.root.mainloop()#主循环 让窗口存在保持运行

if __name__=='__main__':
    c=Teacher('刘红')
    c.start()