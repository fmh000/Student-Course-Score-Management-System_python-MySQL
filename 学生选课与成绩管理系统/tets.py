import pymysql
import numpy as np
from tkinter import *

#选课
def insert_choose_course(sno,cno,grade):#接受三个参数

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)#把数据库连接对象存到变量 db 里
    cursor = db.cursor()#创建一个游标用来执行sql语句
    sql = "insert ignore SC (sno,cno,grade) values ('%s','%s',%d)" % (sno,cno,grade)
    cursor.execute(sql)#执行sql
    db.commit()#保存
    db.close()#关闭
#退课
def delete_choose_course(cno):#只需要课程号

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)
    cursor = db.cursor()
    sql = "delete from sc where cno = '%s'" %cno#从选课表里删数据 删除输入进去的课程号对应的数据 %cno就是把变量cno的值填进占位符里
    cursor.execute(sql)
    db.commit()
    db.close()

#打印学生信息
def display_student(text,logn):#在文本框text里 显示登录号为logn的这个学生的信息

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)
    cursor = db.cursor()
    sql = "select * from s where s.logn='%s'"%logn #将输入进去的logn登录号替换占位符 从student表里面挑选登录号为%s的学生信息
    cursor.execute(sql)

    stu_infomation=[]
    for i in list(np.array(cursor.description)):#cursor.description：数据库游标自带的表头信息  np.array()：把表头变成数组格式
        stu_infomation.append(i[0])#遍历所有的表头放进空列表里 因为返回的i都是元组所以只取下标为零的元素
    text.insert(END,'%s %4s %4s %4s %4s'%tuple(stu_infomation[0:5]))#在文本最末尾加入数据 %s = 放一个数据 %4s = 放一个数据，占4个字符宽度，对齐用一共5个占位符，对应5列数据
    #end是放到最末尾插入 把表头列表里的前5个字段名，按照5列整齐对齐的格式，拼成一行文字。
    text.insert(END,'\n')#在最末尾加入换行符
    result = cursor.fetchall() #把得到的结果全部抓取出来

    for row in result:#row 代表数据库里的一整行数据，它本身就是一个元组：
        text.insert(END,'%s %4s %4s %4s %4s'%tuple(row[0:5]))#在文本里加入元组的前五个数据
        text.insert(END,'\n')
    db.close()

#显示可选课程
def display_course(text,sno):#在文本框text里 sno的这个学生的信息

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)
    cursor = db.cursor()
    sql = "select * from c where cno not in (select c.cno from sc where sc.sno = %s)"
    cursor.execute(sql, (sno,))

    col=[]
    for i in list(np.array(cursor.description)):#遍历表头 只插入一次
        col.append(i[0])
    text.insert(END,col)
    text.insert(END,'\n')

    result = cursor.fetchall()#从数据库拿所有行数据
    for row in result:
        text.insert(END,row)# 在最后一行一行插入数据
        text.insert(END,'\n')
    db.close()

#显示已选课程
def display_choose_course(text,sno):#在文本框text里 显示sno的这个学生的信息

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)
    cursor = db.cursor()
    sql = "select c.cno,c.cname,c.credi,c.cdept,c.tname from s,sc,c where s.sno=sc.sno and c.cno=sc.cno and s.sno=%s"

    cursor.execute(sql, (sno,))

    col=[]
    for i in list(np.array(cursor.description)):#遍历表头
        col.append(i[0])
    text.insert(END,col)
    text.insert(END,'\n')

    result = cursor.fetchall()
    for row in result:#插入数据
        text.insert(END,row)
        text.insert(END,'\n')
    db.close()

#显示学生成绩
def display_score(text,sno):

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)
    cursor = db.cursor()
    sql = "select c.cno,c.cname,grade from s,sc,c where s.sno=sc.sno and c.cno=sc.cno and s.sno='%s'"%sno
    cursor.execute(sql)

    col=[]
    for i in list(np.array(cursor.description)):
        col.append(i[0])
    text.insert(END,col)
    text.insert(END,'\n')

    result = cursor.fetchall()
    for row in result:
        text.insert(END,row)
        text.insert(END,'\n')
    db.close()


#老师所上的课程
def find_teacher_course(name):

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)
    cursor = db.cursor()
    sql = "select cname from c where tname='%s'" % name
    cursor.execute(sql)
    result = cursor.fetchall()
    db.close()

    course_list = []
    for row in result:
        course_list.append(row[0])  # 只拿 '高数' 不要 ('高数',)

    return course_list  # 返回干净的列表

#查询选了该老师该课的学生
def find_student_score(text,cname,tname):

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'

    db = pymysql.connect(host=host,
        user=user,
        password=password,
        database=database,
        charset=charset)
    cursor = db.cursor()
    sql = "select s.sno,s.sname,sc.grade from s,sc,c where s.sno=sc.sno and c.cno=sc.cno and c.cname='%s' and c.tname='%s'"%(cname,tname)
    cursor.execute(sql)

    col=[]
    for i in list(np.array(cursor.description)):
        col.append(i[0])

    text.insert(END, "  ".join(col))
    text.insert(END,'\n')

    result = cursor.fetchall()
    for row in result:
        text.insert(END, "  ".join(str(x) for x in row) + "\n")
    db.close()

#老师修改成绩
def change_score(sno,grade,cname):

    host: str = 'localhost'
    user: str = 'root'
    password: str = 'fan061019'
    database: str = 'studysdb'
    charset: str = 'utf8'
    try:
        db = pymysql.connect(host=host,
            user=user,
            password=password,
            database=database,
            charset=charset)
        cursor = db.cursor()

        sql = "select cno from c where cname='%s'" % (cname)
        cursor.execute(sql)
        result = cursor.fetchall()
        if not result:
            print(f"❌ 错误：没有找到课程【{cname}】")
            return False
        cno = result[0][0]
        #replace into有就更新 ，没有就插入  result[0][0]从result这个元组里面 里面找到真正的课程号
        sql = "replace into sc (sno,cno,grade) values ('%s','%s',%d)" % (sno, result[0][0], int(grade))#%d是给数字用的占位符 %s是给字符用的
        cursor.execute(sql)
        db.commit()
        print("✅ 成绩修改成功！")
        return True


    except Exception as e:
        print("❌ 修改失败：", e)
        db.rollback()
        return False

    finally:
        #最后统一关闭
        cursor.close()
        db.close()


