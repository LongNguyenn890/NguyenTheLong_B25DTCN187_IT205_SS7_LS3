raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:

    print("""
===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
""")
    choice = int(input('Nhập lựa chọn: '))

    match choice:
        case 1:
            print(f'Dữ liệu gốc: \'{raw_data}\'')

        case 2:
            new_data = raw_data.split('|')
            print("\n===== BÁO CÁO NHÂN SỰ =====")
            print(f"{'ID':<12}{'HỌ TÊN':<25}{'SỐ ĐIỆN THOẠI':<20}{'PHÒNG BAN'}")
            print("-" * 70)
            for emp_data in new_data:
                infor = emp_data.split(';')

                emp_id = infor[0].strip().upper()

                full_name = infor[1].strip().title()

                phone = infor[2].strip().replace('-','')

                department = infor[3].strip().upper()

                if phone.isdigit():
                    phone = '******' + phone[-4:]
                else:
                    phone = 'Invalid Format'

                print(f"{emp_id:<12}{full_name:<25}{phone:<20}{department}")


        case 3:
            new_data = raw_data.split('|')

            id = input('Nhập ID: ')
            id = id.strip().upper()

            found = False

            for emp_data in new_data:
                infor = emp_data.split(';')

                emp_id = infor[0].strip().upper()

                full_name = infor[1].strip().title()

                phone = infor[2].strip().replace('-','')

                department = infor[3].strip().upper()

                if phone.isdigit():
                    phone = '******' + phone[-4:]
                else:
                    phone = 'Invalid Format'

                if id == emp_id:
                    print('\n===== THÔNG TIN NHÂN VIÊN =====')
                    print('ID:', emp_id)
                    print('Họ tên:', full_name)
                    print('SĐT:', phone)
                    print('Phòng ban:', department)

                    found = True
                    break
                
            if found == False:
                print('Không tìm thấy nhân viên')

        case 4:
            print('Bạn đã thoát khỏi chương trình !')
            break
        case _:
            print('Vui lòng chọn lại !')