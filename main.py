from threading import Timer
from datetime import datetime, timedelta
import sqlite3
import os
from flask import Flask, request, g, abort, jsonify, render_template, make_response, send_from_directory, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = "12345"  # flash 需要 session
# 設定快取時間Flask的css,js,jpg等檔案的預設快取時間設定是12小時，所以經常圖片更新了，但重新整理網頁後還是同一張圖片，解決方案如下:
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = timedelta(seconds=60) 


url = os.path.dirname(os.path.abspath(__file__))
script_name = os.path.basename(__file__).split('.py')[0]
os.chdir(url) # https://hook.us2.make.com/8ewibuzkuvgnk546qtsgs67mv92rc6ap

# 掃描 templates 底下所有子資料夾
allowed_pages = {}
for root, dirs, files in os.walk(app.template_folder):
    rel_root = os.path.relpath(root, app.template_folder)  # 相對於 templates
    # print(rel_root, root, dirs, files)
    # print('-----------------------')
    # if rel_root == ".":
    #     continue  # 跳過根目錄
    if rel_root not in ['.', 'test']:
        continue # 跳過非指定的資料夾
    for f in files:
        if f.endswith(".html"):
            name, _ = os.path.splitext(f)
            allowed_pages[name] = os.path.join(rel_root, f).replace("\\", "/")
for i, j in allowed_pages.items():print(i, '-->', j)

@app.route("/ping")
def ping():
    return "pong"

@app.route('/')
def home():
    return render_template('index.html')

@app.route("/<page>")
def render_dynamic(page):
    if page in allowed_pages:
        return render_template(allowed_pages[page])
    else:
        abort(404)

if __name__ == '__main__':
    app.run(debug=True)