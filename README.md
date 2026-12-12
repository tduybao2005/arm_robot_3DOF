<div align="center">

# 🦾 Cánh tay robot 3 bậc tự do (RRR)

**Thiết kế CAD cánh tay robot để bàn: 3 khớp quay, truyền động đai, 2 phiên bản gripper**

![DOF](https://img.shields.io/badge/DOF-3%20(RRR)-f28c21)
![CAD](https://img.shields.io/badge/CAD-SolidWorks%20%7C%20STEP-0d99a8)
![Motor](https://img.shields.io/badge/Stepper-NEMA%2017-38393f)
![Python](https://img.shields.io/badge/Python-DH%20table-3776ab)

</div>

## Hai phiên bản gripper

<table>
  <tr>
    <th width="50%">Gripper cũ</th>
    <th width="50%">Gripper mới</th>
  </tr>
  <tr>
    <td><img src="docs/images/arm-gripper-old.png" alt="Cánh tay robot với gripper cũ"></td>
    <td><img src="docs/images/arm-gripper-new.png" alt="Cánh tay robot với gripper mới"></td>
  </tr>
  <tr>
    <td><img src="docs/images/gripper-old.png" alt="Cận cảnh gripper cũ"></td>
    <td><img src="docs/images/gripper-new.png" alt="Cận cảnh gripper mới"></td>
  </tr>
  <tr>
    <td align="center">Ngàm cong, cơ cấu thanh nối<br>Servo <b>DS3225MG</b> (25 kg)</td>
    <td align="center">Ngàm song song, bánh răng – thanh răng<br>Servo <b>MG90S</b></td>
  </tr>
  <tr>
    <td align="center"><a href="RRR_Uarm_GripperBig/RRR_Uarm_GripperBig/StepFile/AssemGripperBig.STEP">📦 File STEP</a></td>
    <td align="center"><a href="RRR_Uarm_GripperBig/RRR_Uarm_GripperBig/StepFile/AssemGripperBig_GripperMoi.STEP">📦 File STEP</a></td>
  </tr>
</table>

> Màu trong ảnh được tô lại để dễ phân biệt: cam là chi tiết kết cấu, xanh và xám sáng là gripper, đen là động cơ và hộp điện.

## Kích thước động học

<div align="center">
  <img src="docs/images/kich-thuoc.png" width="640" alt="Kích thước động học, bản gripper mới">
</div>

| Đại lượng | Giá trị (mm) | Ý nghĩa |
|---|---|---|
| d₁ | 169.5 | Đáy đế → trục vai (J2) |
| a₂ | 140 | Vai → khuỷu (J2 → J3) |
| a₃ | 140 | Khuỷu → chốt cổ tay |
| TCP (gripper mới) | 35 ngang, 48 xuống | Chốt cổ tay → điểm kẹp |

Cơ cấu hình bình hành giữ gripper **luôn thẳng đứng** ở mọi tư thế, nên độ lệch TCP không xoay theo cẳng tay.

## Linh kiện chính

| Linh kiện | Vai trò |
|---|---|
| 3 × động cơ bước NEMA 17 (17HS4401) | Đế, vai, khuỷu |
| Puly GT2 20 răng | Truyền động đai |
| Vòng bi 6004, F696ZZ, F693ZZ | Ổ đỡ các khớp |
| Công tắc hành trình | Về gốc |
| Servo | Đóng mở gripper |

## Cấu trúc thư mục

```
├── DH/DH.py                  # Bảng tham số DH
├── Assem6/                   # Cụm lắp gripper mới
├── RRR_Uarm_GripperBig/      # Chi tiết và cụm lắp SolidWorks
│   └── .../StepFile/         # File STEP của cả cánh tay
└── docs/images/              # Ảnh dùng trong README
```

## Mở thiết kế

- **SolidWorks:** mở `AssemGripperBig.SLDASM`.
- **Fusion, FreeCAD hoặc phần mềm CAD khác:** mở file `.STEP`.

## Chạy bảng DH

```bash
pip install pandas tabulate
python DH/DH.py
```

## Ghi công

Một số chi tiết (các file `robot_belt_arm …`, động cơ, servo, vòng bi) dựa trên model có sẵn từ cộng đồng. Bản quyền các model đó thuộc về tác giả gốc.
