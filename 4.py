order_list = [
  "GE001 - PENDING",
  "GE002 - DELIVERING",
  "GE003 - CANCELLED"
]

while True :
  choice = input("""\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
  -> Nhập lựa chọn của bạn: """)
  
  if choice.strip() == '' :
    print("Không được để trống")
    continue
  
  try:
    choice = int(choice)
  except ValueError :
    print("Vui lòng nhập số nguyên")
    continue
  
  if choice != 1 and choice !=2 and choice !=3 and choice !=4 :
    print('Vui lòng chọn chức năng 1 -> 4')
    continue
  
  match choice :
    case 1:
      if len(order_list) == 0 :
        print("Danh sách hiện tại đang trống")
        continue
        
      for index , value in enumerate(order_list , 1) :
        print(f'{index}. {value}')
    case 2:
      while True :
        choice_son = input("""\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
5. Thoát
        -> Nhập lựa chọn của bạn: """)
        
        if choice_son.strip() == '' :
          print("Không được để trống")
          continue
        
        try:
          choice_son = int(choice_son)
        except ValueError :
          print("Vui lòng nhập số nguyên")
          continue
        
        if choice_son != 1 and choice_son !=2 and choice_son !=3 and choice_son !=4 :
          print('Vui lòng chọn chức năng 1 -> 4')
          continue
  
        match choice_son :
          case 1 :
            add_order_code = input('Nhập mã đơn hàng muốn thêm: ').strip().upper()
            valid_status = {"PENDING", "DELIVERING", "COMPLETED", "CANCELLED"}
            while True :
              add_statu = input(f"Nhập trạng thái cho đơn hàng {add_order_code}: ").strip().upper()
              if not add_statu in valid_status :
                print("Vui lòng nhập 1 trong 4 trạng thái PENDING, DELIVERING , COMPLETED , CANCELLED: ")
                continue
              break
            add_order_new = add_order_code + " - " + add_statu
            order_list.append(add_order_new)
            print(f"Đã thêm mã đơn hàng {add_order_new} thành công !!")
          case 2 :
            while True :
              update_order = int(input('Nhập vị trí cần sửa: '))
              update_order -= 1
              if update_order < 0 or update_order > len(order_list) : 
                print ("Vị trí không tồn tại !!!")
                continue
              break
            
            add_order_code = input('Nhập mã đơn hàng mới: ').strip().upper()
            valid_status = {"PENDING", "DELIVERING", "COMPLETED", "CANCELLED"}
            while True :
              add_statu = input(f"Nhập trạng thái cho đơn hàng {add_order_code}: ").strip().upper()
              if not add_statu in valid_status :
                print("Vui lòng nhập 1 trong 4 trạng thái PENDING, DELIVERING , COMPLETED , CANCELLED: ")
                continue
              break
            add_order_new = add_order_code + " - " + add_statu
            
            order_list[update_order] = add_order_new
            
          case 3 :
            while True :
              delete_order = int(input('Nhập vị trí cần xóa: '))
              delete_order -= 1
              if delete_order < 0 or delete_order > len(order_list) : 
                print ("Không tồn tại đơn hàng ở vị trí này!!!")
                continue
              break
            
            x = order_list.pop(delete_order)
            print(f"Đã xóa thành công {x}")
          
          case 4 :
            break 
            
            
    case 3:
      count_pending = 0 
      count_delivering = 0 
      count_completed = 0 
      count_cancelled = 0 
      for i in order_list :
        status = i.split(' - ')[1]
        if status == "PENDING" :
          count_pending += 1
        elif status == "DELIVERING" :
          count_delivering += 1
        elif status == "COMPLETED" :
          count_completed += 1
        elif status == 'CANCELLED' :
          count_cancelled += 1
      
      print('\n==== THỐNG KÊ ĐƠN HÀNG ====')
      print(f'PENDING: {count_pending}')
      print(f'DELIVERING: {count_delivering}')    
      print(f'COMPLETE: {count_completed}')    
      print(f'CANCELLED: {count_cancelled}')        
      print(f'Tổng số đơn hàng: {len(order_list)}')
    case 4:
      print("Đã thoát chương trình")
      break
      
      
# input : Nhập lựa chọn choi , Nhập các mã đơn hàng
# output : trả về các đơn , giá trị mới của đơn khi đc cập nhật
# sử dụng vòng lặp while để check điều kiện nhập . chỉ đc nhập 4 lựa chọn
# dùng lặp for để kiểm tra các trạng thái và đếm số lượng trạng thái đang có trong list
# dùng append để thêm mã vân đơn mới vào list
