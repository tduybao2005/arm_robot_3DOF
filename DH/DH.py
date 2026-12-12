import pandas as pd 
import math
'''
row = [['a', 'chiều dài link', 'khoảng cách giữa 2 trục z liên tiếp, đo theo trục x'],
       ['alpha', 'góc xoắn', 'góc giữa 2 trục z liên tiếp, đo quanh trục x'],
       ['d', 'độ dời', 'khoảng cách dịch dọc theo trục z'],
       ['theta', 'góc khớp', 'góc xoay quanh trục z (đây là biến của khớp xoay)']]

df = pd.DataFrame(row, columns=["Ký hiệu", "Tên", "Nghĩa"]) 
print(df.to_markdown(tablefmt="grid"))
'''


# # #độ dài link 3: 
# right_length_out = left_length_out = math.sqrt((2*(193.18**2 + 196.637**2) - 14**2)) / 2
# print(right_length_out)
# right_length_in = left_length_in = math.sqrt((2*(166.414**2 + 170.415**2) - 14**2)) / 2 
# print(right_length_in)
# link3 = math.sqrt((2*(right_length_out**2 + right_length_in**2) - 27.5**2)) / 2 
# print(link3)

# #theta 3 
# theta3 = -105.4

'''
link3 = 181.49880425914657
+----+-----+--------+-------+---------+
|    |  a  | alpha  |   d   |  theta  |
+====+=====+========+=======+=========+
| 1  |  0  |   90   | 169.5 |    0    |
+----+-----+--------+-------+---------+
| 2  | 140 |   0    |   0   |   90    |
+----+-----+--------+-------+---------+
| 3  |link3|   0    |   0   |  -105.4 |
+----+-----+--------+-------+---------+
'''
rows_DH = [[0, 90, 169.5, 0], [140, 0, 0, 90], [181.49880425914657, 0, 0, -105.4]]
DH_table = pd.DataFrame(rows_DH, columns=["a", "alpha", "d", "theta"], index=[1, 2, 3])
print(DH_table.to_markdown(tablefmt="grid"))
