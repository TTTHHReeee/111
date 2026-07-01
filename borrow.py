# 借阅记录节点
class BorrowRecordNode:
  def __init__(self,user_id,book_isbn,borrow_date,borrow_count):
    self.user_id = user_id
    self.book_isbn = book_isbn
    self.borrow_date = borrow_date
    self.borrow_count = borrow_count
    self.next = None
class BorrowRecordList:
  def __init__(self):
    self.head = None
  def add_record(self,user_id,book_isbn,borrow_date,borrow_count):
    new_node = BorrowRecordNode(user_id,book_isbn,borrow_date,borrow_count)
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