from DrissionPage import ChromiumPage  # pip install DrissionPage
import time

URL = input("请输入B站视频链接: ")
num = int(input("请输入要爬取的页面次数: "))

page = ChromiumPage()
page.set.load_mode.none()

# 监听评论接口
page.listen.start('https://api.bilibili.com/x/v2/reply/wbi/main?')

# 打开视频页面
page.get(URL)
time.sleep(5)

# 模拟滚动，加载评论
for _ in range(num + 1):
    page.scroll.to_bottom()
    time.sleep(2)

responses = []

try:
    # 监听多次请求
    for _ in range(num):
        packet = page.listen.wait()
        page.stop_loading()
        response_body = packet.response.body
        responses.append(response_body)
        time.sleep(1)

except Exception as e:
    print(f"解析出现错误: {e}")

# 打开一个TXT文件保存
with open("bilibili_comments.txt", "w", encoding="utf-8") as f:
    total_comments = 0

    for response in responses:
        try:
            if 'data' in response:
                datas = response['data']['replies']
                total_comments += len(datas)
                for data in datas:
                    comments = data['content']['message']
                    uname = data['member']['uname']
                    sex = data['member']['sex']
                    IP = data['reply_control']['location']

                    text = f"评论内容: {comments}\n用户名: {uname}\n性别: {sex}\nIP地址: {IP}\n\n"
                    print(text)       # 打印到控制台
                    f.write(text)     # 写入文件

        except KeyError as e:
            print(f"处理响应时出现错误: {e}")

page.close()

print(f"✅ 总评论数量: {total_comments}")
print("💾 评论已保存到文件: bilibili_comments.txt")
