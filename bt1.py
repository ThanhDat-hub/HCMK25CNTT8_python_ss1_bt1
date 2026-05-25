print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bệnh: ');

print(' --- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', symptom);
print('Tuổi:', name_patient);
print ('Triệu chứng:', age);

# ở code mà đề bài cho hiện đang bị sai phần in ra phiếu khám bệnh, phần tên bệnh nhân và tuổi bị đảo ngược, phần triệu chứng thì lại in ra tuổi. 
# các tên biến khi khai báo bị sai tên biến của từng phần, nên khi in ra phiếu khám bệnh thì bị sai.

#code sửa 
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bệnh: ');

print(' --- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print ('Triệu chứng:', symptom);