from google import genai
from google.genai import types  # 1. 新增：匯入 types

# 初始化 Client（請換成你的新 API Key）
client = genai.Client(api_key="AIzaSyB1r58gL5Ej4poBJQQMhGczkwMur-Uc9SA")

# 上傳本機的文件
uploaded_file = client.files.upload(file="D:/b11413040/info.txt")

# 3. 加入西海岸風格（West Coast Style）的語氣設定
uploaded_file = client.files.upload(file="D:/b11413040/Fake_News.html")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=[uploaded_file, "請幫我用繁體中文總結這份文件的三個重點，並吐槽裡面的內容。"],
    config=types.GenerateContentConfig(
        system_instruction="請用美國西海岸街頭嘻哈風格（Chill、幽默、愛吐槽）的語氣回答。",
        temperature=0.8
    )
)

print(response.text)



