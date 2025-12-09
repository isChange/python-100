from PIL import Image

image = Image.open("../resource/guido.jpg")

print(image.format)
print(image.size)

# 裁剪
# 通过Image对象的crop方法指定剪裁区域剪裁图像
image.crop((80, 20, 310, 360)).show()

# 通过Image对象的thumbnail方法生成指定尺寸的缩略图
image.thumbnail((128, 128))
image.show()