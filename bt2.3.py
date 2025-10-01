# Bài tập 2.3 (Sáng tạo):

# Tạo một cửa sổ với tiêu đề "Hộp thoại của tôi".
# Chèn 2 Text: một dòng giới thiệu tên bạn, một dòng ghi "Học GUI thật thú vị!".
# Thử thay đổi màu chữ từng dòng.

from guizero import App, Text

cuaso = App("Hộp thoại của tôi")

cuaso.width = 600

cuaso.height = 400

cuaso.bg = "#e3dcf5"

chu = Text(cuaso, "Xin chào, tôi là Dha")
chu1 = Text(cuaso, "Học GUI thật thú vị!")

chu.align = "bottom"
chu1.align = "bottom"

chu.text_color = "#e67989"
chu1.text_color = "#79a8e6"

chu.size = 16
chu1.size = 16
cuaso.display()