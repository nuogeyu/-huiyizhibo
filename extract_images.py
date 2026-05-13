import re
import base64
import os

output_folder = 'images'
os.makedirs(output_folder, exist_ok=True)

with open('README.md', 'r', encoding='utf-8') as f:
    content = f.read()

pattern = r'!\[image\]\(data:image/png;base64,([A-Za-z0-9+/=]+)\)'
matches = re.findall(pattern, content)

print(f"发现 {len(matches)} 个图片")

for i, match in enumerate(matches):
    try:
        image_data = base64.b64decode(match)
        filename = f'{output_folder}/image_{i + 1}.png'
        with open(filename, 'wb') as img_file:
            img_file.write(image_data)
        print(f"已保存: {filename}")
    except Exception as e:
        print(f"保存图片 {i + 1} 时出错: {e}")

print("\n正在更新 README.md 中的图片引用...")
new_content = content
for i in range(len(matches)):
    old_pattern = r'!\[image\]\(data:image/png;base64,[A-Za-z0-9+/=]+\)'
    new_link = f'![image]({output_folder}/image_{i + 1}.png)'
    new_content = re.sub(old_pattern, new_link, new_content, count=1)

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("提取完成！README.md 已更新。")