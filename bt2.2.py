# Bài tập 2.2 (Định dạng):

# Đặt màu nền là "lightblue".
# Thêm một Text "Xin chào, tôi đang học GUIZERO", màu "red", size 16.

from guizero import App, Text

cuaso = App("bai2.2")

cuaso.width = 600

cuaso.height = 400

cuaso.bg = "#add8e6"

chu = Text(cuaso, "Xin chào, tôi đang học GUIZERO")

chu.align = "bottom"

chu.text_color = "#DC080A"

chu.size = 16

cuaso.display()