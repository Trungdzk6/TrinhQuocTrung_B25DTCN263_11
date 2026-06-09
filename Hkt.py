pc = [{
    'id' : 'TS001',
    'Name' : 'Máy tính dell XPS 15',
    'Use_people' : 'Phòng công nghệ',
    'total': 35000000,
    'Use_year' : 5,
    'chiet_khau' : 2,
    'gia_tri_tai_san' : 21000000,
    'trang_thai_khau_hao' : 'Khấu hao nhanh'
}]

while True :
    choice = input('''
==================================
        Quản lý tài sản
==================================
1.Hiển thị danh sách tài sản
2.Khai báo tài sản mới
3.Cập nhật thời gian khấu hao
4.Xóa tài sản khỏi danh mục
5.Tìm kiếm tài sản
6.Thống khê trạng thái tài sản
7.Tính toán khấu hao tự động
8.Thoát chương trình
==================================      
Mời bạn nhập lựa chọn : 
''').strip()

    def tai_san (danh_sach):
        print('========== Hiện thị danh sách ==========')
       
        #    print('Danh sách trống!')
    def add() :
        id = input('Nhập mã định danh tài sản :')
        name = input('Nhập tên tài sản/thiết bị ')
        Use_people = input('Người/Phong ban sử dụng')
        total = float(input('Nguyên giá ban đầu mua(VNĐ)'))
        Use_year = float(input('Số năm sử dụng hữu ích(năm)'))
        chiet_khau = float(input('Số năm thực tế đã khấu hao tài sản'))
        gia_tri_tai_san = float(input('Giá trị còn lại của tài sản'))
        trang_thai_khau_hao = input('Trạng thái khấu hao tài sản')
    def update():
        


    
        match choice :
            case '1' :
              tai_san()
            case '2' :
              add()
            case '8' :
             print('Đã thoát chương trình!Hẹn gặp lại')
             break
            case _:
                print('Vui lòng nhập lại lựa chọn!')