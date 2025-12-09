"""
操作模式	具体含义
'r'	读取 （默认）
'w'	写入（会先截断之前的内容）
'x'	写入，如果文件已经存在会产生异常
'a'	追加，将内容写入到已有文件的末尾
'b'	二进制模式
't'	文本模式（默认）
'+'	更新（既可以读又可以写）
"""

file_read = open("../resource/hello.txt","r",encoding="utf-8")

print(file_read.read())


file_read.close()

file_write = open("../resource/hello.txt","a",encoding="utf-8")

print(file_write.write("\nhello world2"))
file_write.close()

file_read = open("../resource/hello.txt","r",encoding="utf-8")
lines = file_read.readlines()

for line in lines:
    print(line)

file_read.close()

# 既可以读又可以写
print("既可以读又可以写")
file = open("../resource/hello.txt","a+",encoding="utf-8")

try:
    file.write("\nhello world3")
    for readline in file.readlines():
        print(readline)
except Exception as e:
    print(e)
finally:
    file.close()

# 利用上下文管理器实现自动关闭流

with open("../resource/hello.txt","r",encoding="utf-8") as file:
    for line in file.readlines():
        print(line)

# 复制文件

try:
    with open("../resource/hello.txt","b+r") as read_file,open("../resource/hello2.txt","b+w") as write_file:
        read = read_file.read(1024)
        while read:
            write_file.write(read)
            read = read_file.read(1024)
except Exception as e:
    print(e)
