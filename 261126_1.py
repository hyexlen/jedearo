# def open_box():
#     print("the box is now open")
#     open_box()
# """무한반복"""

# open_box()

# def open_box(num):
#     global count
#     count = num
#     print("the box is now open")
#     count -= 1
#     if count == 0:
#         print(f"You have {count} more attemps left")
#         return
#     open_box(count)

# #count = 10
# open_box(10)

def open_box():
    global count
    
    count -= 1
    print("count:", count)
    if count == 0:
        return
    open_box()
    print("the box is now open., count:", count)

count = 10
open_box()