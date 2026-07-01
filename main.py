from datetime import datetime
import heapq
# 哈希表存储图书信息
books = {
  "0": {
    "isbn": 0,
    "title": "《三体》",
    "author": "刘慈欣",
    "available": True,
    "book_reservation_queue": [],
    "borrow_count": 0,
  },
  "1": {
    "isbn": 1,
    "title": "《红楼梦》",
    "author": "曹雪芹",
    "available": True,
    "book_reservation_queue": [],
    "borrow_count": 0,
  },
  "2": {
    "isbn": 2,
    "title": "《西游记》",
    "author": "吴承恩",
    "available": True,
    "book_reservation_queue": [],
    "borrow_count": 0,
  },
  "3": {
    "isbn": 3,
    "title": "《水浒传》",
    "author": "施耐庵",
    "available": True,
    "book_reservation_queue": [],
    "borrow_count": 0,
  },
  "4": {
    "isbn": 4,
    "title": "《西游记》",
    "author": "吴承恩",
    "available": True,
    "book_reservation_queue": [],
    "borrow_count": 0,
  }
}
# 哈希表存储用户信息
users = {
  "0": {
    "user_id": 1234,
    "name": "张三",
    "borrowed_books": [],
    "borrowed_book_count": 0,
    "max_borrowed_limit": 3,
    "users_reservation_queue": [],
    "reservation_count": 0,
    "reservation_limit": 2,
  },
  "1": {
    "user_id": 5678,
    "name": "李四",
    "borrowed_books": [],
    "borrowed_book_count": 0,
    "max_borrowed_limit": 3,
    "users_reservation_queue": [],
    "reservation_count": 0,
    "reservation_limit": 2,
  },
  "2": {
    "user_id": 9876,
    "name": "王五",
    "borrowed_books": [],
    "borrowed_book_count": 0,
    "max_borrowed_limit": 3,
    "users_reservation_queue": [],
    "reservation_count": 0,
    "reservation_limit": 2,
  }
}

# 查询书籍功能
class CheckBooks:
  def __init__(self,books):
    self.books = books
    
  def check_book_ISBN(self):
    isbn = int(input("请输入要查看的书籍的ISBN："))
    for i in self.books:
      if self.books[i]["isbn"] == isbn:
        print("\n"+"该书籍存在")
        print("以下是该图书的信息")
        print(self.books[i])
        print("查询成功!")
        print("1. 继续查询 2. 借阅该书 3.预约该书 4. 返回主界面 5. 退出程序") 
        return
    print("该书籍不存在")
  # 按书名检索书籍
  def check_book_title(self):
    title = input("请输入要查看的书籍的书名：")
    for i in self.books:
      if self.books[i]["title"] == title: 
        print("\n"+"该书籍存在")
        print("以下是该图书的信息")
        print(self.books[i])
        return
    print("该书籍不存在")
  # 按作者检索书籍
  def check_book_author(self):
    author = input("请输入要查看的书籍的作者：")
    for i in self.books:
      if self.books[i]["author"] == author:
        print("\n"+"该书籍存在")
        print("以下是该图书的信息")
        print(self.books[i]) 
        return
    print("该书籍不存在")
  def choice(self):
    print("1.按ISBN查看")
    print("2.按书名查看")
    print("3.按作者查看")
    choice = int(input("请输入你的选择："))
   
    match(choice):
      case 1:
        self.check_book_ISBN()
      case 2:
        self.check_book_title()
      case 3:
        self.check_book_author()
      case _:
        print("输入错误")

# 借书功能
class BorrowBook:
  def __init__(self,books,users,record_list):
    self.books = books
    self.users = users
    self.record_list = record_list
  def borrow_book_isbn(self):
    user_id = int(input("请输入用户ID："))
    for j in self.users:
      if self.users[j]["user_id"] == user_id:
        print("已查到该用户")  
        isbn = int(input("请输入要借阅的书籍的ISBN："))
        book_found = False
        for i in self.books:
          if self.books[i]["isbn"] == isbn:
            print("\n"+"该书籍存在,以下是该图书的信息")
            print(self.books[i])
            self.user_borrow(j,i,user_id)
            book_found = True
            break
        if not book_found:
          print("该书籍不存在")
        return
    print("\n"+"用户不存在,无法借阅书籍")


  # 按书名借阅书籍
  def borrow_book_title(self):
    user_id = int(input("请输入用户ID："))
    for j in self.users:
      if self.users[j]["user_id"] == user_id:
        print("已查到该用户")
        title = input("请输入要借阅的书籍的书名：")
        for i in self.books:
          if self.books[i]["title"] == title:
            print("\n"+"该书籍存在,以下是该图书的信息")
            print(self.books[i])
            self.user_borrow(j,i,user_id)
            return
    print("该书籍不存在")
    
  # 按作者借阅书籍
  def borrow_book_author(self):
    user_id = int(input("请输入用户ID："))
    for j in self.users:
      if self.users[j]["user_id"] == user_id:
        print("已查到该用户")
        author = input("请输入要借阅的书籍的作者：")
        for i in self.books:
          if self.books[i]["author"] == author:
            print("\n"+"该书籍存在,以下是该图书的信息")
            print(self.books[i])
            self.user_borrow(j,i,user_id)
            return
          else:
            print("该书籍不存在")
            return
    print("\n"+"用户不存在,无法借阅书籍")
    
  def choice(self):
    print("1.按ISBN借阅")
    print("2.按书名借阅")
    print("3.按作者借阅")
    choice = int(input("请输入你的选择："))
   
    match(choice):
      case 1:
        self.borrow_book_isbn()
      case 2:
        self.borrow_book_title()    
      case 3:
        self.borrow_book_author()
      case _:
        print("输入错误")

   # 记录用户借阅书籍 
  def user_borrow(self,j,i,user_id):
     if self.users[j]["borrowed_book_count"] >= self.users[j]["max_borrowed_limit"]:   
        print("\n"+"用户已借阅最大数量书籍，无法借阅更多书籍")
     elif self.books[i]["available"] == True:
        self.users[j]["borrowed_books"].append(self.books[i])
        self.users[j]["borrowed_book_count"] += 1
        # 增加借阅记录 便于后续查看每本书的被借阅记录
        self.record_list.add_record(user_id,self.books[i]["isbn"],datetime.now())
        #record_list.display_records()
        print("\n"+f"借阅成功,已借阅{self.users[j]['borrowed_book_count']}本书籍")
        # 增加书籍借阅次数 用于后续统计借阅数据报告
        self.books[i]["borrow_count"] += 1 
        self.books[i]["available"] = False
        print("以下是用户的借阅记录")
        print(self.users[j]["borrowed_books"])  
        return
     else:
       print("\n"+"该书籍已被借阅，无法借阅")
       return
# 还书功能
class ReturnBook:
  def __init__(self,books,users):
    self.books = books
    self.users = users
  def Check_User(self):
    print("身份验证环节")
    user_id=int(input("请输入你的ID:"))
    for i in self.users:
      if self.users[i]["user_id"] == user_id:
        print("身份验证成功，以下是你当前借阅记录")
        print(self.users[i]["borrowed_books"])
        isbn = int(input("请输入你要归还的书籍ISBN："))
        self.Return_Book(i,isbn)
        return
    print("身份验证失败")
  def Return_Book(self,i,isbn):
    for j in self.users[i]["borrowed_books"]:
      if j["isbn"] == isbn:
        self.users[i]["borrowed_books"].remove(j)
        self.users[i]["borrowed_book_count"] -= 1
        print("\n"+"归还成功")
        for k in self.books:
          if self.books[k]["isbn"] == isbn:
            self.books[k]["available"] = True
        print("以下是你的借阅记录")
        print(self.users[i]["borrowed_books"])
        return
    print("\n"+"你未借阅这本书")
# 借阅记录节点
class BorrowRecordNode:
  def __init__(self,user_id,book_isbn,borrow_date):
    self.user_id = user_id
    self.book_isbn = book_isbn
    self.borrow_date = borrow_date
    self.next = None
class BorrowRecordList:
  def __init__(self):
    self.head = None
  def add_record(self,user_id,book_isbn,borrow_date):
    new_node = BorrowRecordNode(user_id,book_isbn,borrow_date)
    if self.head is None:
      self.head = new_node
    else:
      current = self.head
      while current.next is not None:
        current = current.next
      current.next = new_node
  def display_records(self):
    current = self.head
    while current is not None:
      print(f"用户ID: {current.user_id}, 书籍ISBN: {current.book_isbn}, 借阅日期: {current.borrow_date}")
      current = current.next

# 预约功能
class Reservation:
  def __init__(self,books,users):
    self.books = books
    self.users = users
  def add_reservation(self):
    print("身份验证")
    user_id=int(input("请输入你的ID:"))
    for i in self.users:
      if self.users[i]["user_id"] == user_id:
        print("已查到该用户")
        if self.users[i]["reservation_count"] >= self.users[i]["reservation_limit"]:
          print("\n"+"用户已预约最大数量书籍，无法预约更多书籍")
          return
        isbn = int(input("请输入你要预约的书籍ISBN："))
        for j in self.books:
          if self.books[j]["isbn"] == isbn:
            print("\n"+"该书籍存在,以下是该图书的信息")
            print(self.books[j])
            self.users[i]["users_reservation_queue"].append(f"{self.users[i]['user_id']} | {self.users[i]['name']} | {self.books[j]['title']} | {datetime.now()}")
            self.users[i]["reservation_count"] += 1
            timestamp = datetime.now()
            heapq.heappush(self.books[j]["book_reservation_queue"],(timestamp,user_id,isbn))
            print("\n"+"预约成功")
            print(f"用户ID: {user_id}, 书籍ISBN: {isbn}, 预约时间: {timestamp}")
            print("以下是你的预约记录")
            print(self.users[i]["users_reservation_queue"])
            return
        print("该书籍不存在")
        return
    print("\n"+"用户不存在,无法预约书籍")
# 预约记录
class BookReservationQueue:
  def __init__(self,books):
    self.books = books
  def get_next_reservation(self):
    for j in self.books:
      if self.books[j]["book_reservation_queue"]:
        timestamp, user_id, book_isbn = heapq.heappop(self.books[j]["book_reservation_queue"])
        print(f"用户ID: {user_id}, 书籍ISBN: {book_isbn}, 预约时间: {timestamp}")
    else:
      return None

class Status:
  def __init__(self,books,users):
    self.books = books
    self.users = users
    self.borrow_record_list = []
    # 显示所有书籍的借阅记录（按借阅次数降序排列）
  def display_books_status(self):
    for i in self.books:
      self.borrow_record_list.append((self.books[i]["isbn"],self.books[i]["title"],self.books[i]["author"],self.books[i]["borrow_count"]))
    self.borrow_record_list.sort(key=lambda x: x[3],reverse=True)
    print("以下是所有书籍的借阅记录（按借阅次数降序排列）：")
    for record in self.borrow_record_list:
      print(f"书籍ISBN: {record[0]}, 书籍名称: {record[1]}, 作者: {record[2]}, 借阅次数: {record[3]}")
      
      

def main():
  # 创建BorrowRecordList实例并调用方法
  record_list = BorrowRecordList()
  while(True):
    print("=========欢迎进入图书智能管理系统========")
    print("1.检索书籍")
    print("2.借还书籍")
    print("3.预约书籍")
    print("4.查看预约书籍")
    print("5.查看用户的借阅记录")
    print("6.查看书籍借阅报告")
    print("0.退出系统")
    choice = int(input("请输入你的选择："))
    match(choice):
      case 0:
        print("退出系统成功")
        break
      case 1:
        print("=========检索功能========")
        check_book = CheckBooks(books)
        check_book.choice()
      case 2:
        print("=========借还功能========")
        print("1.借阅")
        print("2.归还")
        flag2 = int(input("请输入你的选择："))
        match(flag2): 
          case 1:
            print("借阅书籍环节")
            borrow_book = BorrowBook(books,users,record_list)
            borrow_book.choice()
            
          case 2:
            print("归还书籍环节")
            return_book = ReturnBook(books,users)
            return_book.Check_User()
      case 3:
        print("预约书籍环节")
        reservation = Reservation(books,users)
        reservation.add_reservation()
      case 4:
        print("查看预约书籍环节")
        book_reservation_queue = BookReservationQueue(books)
        book_reservation_queue.get_next_reservation()
      case 5:
        print("查看借阅记录环节")
        record_list.display_records()
      case 6:
        print("查看借阅报告环节")
        status = Status(books,users)
        status.display_books_status()
if __name__ == "__main__":
  main()