import math
import os

from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageEnhance
from PIL.PngImagePlugin import PngInfo

ROOT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

text = "|423307"

# width = 100
# height = 200

# 配置
options = {}
size = options.get("size", 30)  # 字体大小
font_height_crop = options.get("font_height_crop", 1.2)  # 高度缩放比例
font = options.get("font", os.path.join(ROOT_PATH,
                                        "Fonts/Alibaba-PuHuiTi-Bold.ttf"))  # 字体文件路径
color = options.get("color", "#10000001")  # 字体颜色
opacity = options.get("opacity", 0.005)  # 透明度
space = options.get("space", 80)  # 行间距
angle = options.get("angle", -30)  # 倾斜角度

# 图片大小
is_height_crop_float = isinstance(font_height_crop, float)
font = ImageFont.truetype(font, size=size)
text_width = font.getlength(text)
width = int(text_width) + 10
if is_height_crop_float:
    height = round(size * float(font_height_crop))
else:
    height = int(size*font_height_crop)

# 生成水印
mark = Image.new("RGBA", (width, height), (255, 255, 255, 0))
draw_table = ImageDraw.Draw(im=mark)
draw_table.text(xy=(0, 0), text=text, fill=color, font=font)

mark_data = mark.getdata()
new_data = []
for item in mark_data:
    if item == (255,255,255,0):
        new_data.append(item)
        continue
    # print(item)
    item = (16,0,0,255)
    new_data.append(item)
mark.putdata(new_data)
# mark.save('./testAlpha.png')

del draw_table

# mark.show()

# 根据要添加水印图片绘图
image_path = '/home/xp/Downloads/origin_qie.png'
image = Image.open(image_path).convert("RGBA")
# image = Image.new("RGBA", (300,300),(255,255,255,0))
c = int(math.sqrt(image.size[0] * image.size[0] + image.size[1] * image.size[1]))
mark2 = Image.new("RGBA", (c, c), (255, 255, 255, 0))

# mark2.show()

y, idx = 0, 0
while y < c:
    # 制造x坐标错位
    x = -int((mark.size[0] + space) * 0.5 * idx)  # mark.size[0]为宽
    idx = (idx + 1) % 2  # 0或者1

    while x < c:
        # 在该位置粘贴mark水印图片
        mark2.paste(mark, (x, y))
        x = x + mark.size[0] + space
    y = y + mark.size[1] + space
# 将大图旋转一定角度
mark2 = mark2.rotate(angle)


# 将大图黏贴到图片上
cent_x = mark2.width // 2
cent_y = mark2.height // 2
left = cent_x - (image.width // 2)
top = cent_y - (image.height // 2)
right = left + image.width
bottom = top + image.height

mark2 = mark2.crop((left, top, right, bottom))
image_data = image.getdata()
image = Image.alpha_composite(image, mark2)


image_watermark_data = image.getdata()

# for i,item in enumerate(image_watermark_data):
#     if item == image_data[i]:
#         continue
#     print(item,image_data[i])
#     print('\n')

image.save('123.png')

# meta_kv = {
#     'title': '用途声明',
#     'description': '该图片仅限用于个人飞书头像',
#     'subject': '图片用途',
#     'identifier': 'pxr'
# }
#
# metadata = PngInfo()
# for key, value in meta_kv.items():
#     metadata.add_text(key, value)
# image.save('3.png', pnginfo=metadata)
#
# aaa = mark2.getdata()
# aaa = image.getdata()
# for item in aaa:
#     if item == (255, 255, 255, 0):
#         continue
#     if item == (0, 0, 0, 0):
#         continue
#     print(item)

