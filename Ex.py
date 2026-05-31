employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

print(employee)

emp_id = input("Nhập vào mã nhân viên: ").strip().upper()

emp_name = employee["full_name"]

emp_dept = employee["department"]

emp_stats = input("Nhập vào trạng thái: ").strip().lower()


if emp_id in employee["employee_id"]:
    employee["status"] = emp_stats
    print(employee)
else:
    print("Không tìm thấy nhân viên này")

'''
    Trả lời câu hỏi:
    Dictionary employee gồm những key nào?
    employee_id, full name,department,status
    Vì sao dòng sau gây lỗi?
    employee_id = employee[0]
        vì đang cố gắng truy cập vào một key không hề tồn tại tham số cần truyền vào là tên key không phải index
    Dictionary có truy cập phần tử bằng index giống list không?
        không, vì dictionary sẽ truy cập thông qua tên key
    Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
        employee_id = employee["employee_id"]
    Vì sao dòng sau gây lỗi?
    full_name = employee["name"]
        lệnh đang cố gắng truy cập vào một key không hề tồn tại
    Key đúng để lấy họ tên nhân viên là gì?
        full_name
    Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
    employee["employee_status"] = "official"
        vì lệnh đnag cố truy cập vào một key không tồn tại do đó nó sẽ báo lỗi thay vì cập nhật
    Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
        status
    Vì sao dòng sau gây lỗi?
    employee.append("base_salary", 15000000)
    cách cập nhật sai, không chỉ rõ là cần cập nhật giá trị cho key nào
    Dictionary có phương thức append() không?
    có, nhưng chỉ hỗ trợ thêm dữ liệu mới chứ không phải key 
    Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
    employee["salary"] = 15000000
    Vì sao dòng sau gây lỗi?
    del employee["team"]
    Đang truy cập sai key
    Muốn xóa thông tin phòng ban, cần dùng key nào?
    department 
'''