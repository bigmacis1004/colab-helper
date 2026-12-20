"""Colab 小幫手：依中文題目關鍵字，用「電腦課」既有練習寫法組出程式碼。不使用外部 API。"""

TEMPLATES = [
    (["投資成本"], '''price = float(input("股價："))
shares = int(input("股數："))
cost = price * shares
print(f"投資成本：{cost:.2f}")'''),
    (["可購買", "剩餘資金"], '''capital = int(input("本金："))
price = int(input("股價："))
shares = capital // price
remaining = capital % price
print("可購買股數：", shares)
print("剩餘資金：", remaining)'''),
    (["貸款"], '''credit = int(input("信用分數："))
income = int(input("月收入："))
if credit >= 700:
    if income >= 40000:
        print("核准貸款")
    else:
        print("人工審查")
else:
    print("拒絕貸款")'''),
    (["信用評等", "評等"], '''credit = int(input("信用分數："))
if credit >= 800:
    print("AAA")
elif credit >= 700:
    print("AA")
elif credit >= 600:
    print("A")
else:
    print("B")'''),
    (["每月固定投入", "固定投入累積"], '''payment = float(input("每月投入："))
months = int(input("月數："))
total = 0
for i in range(months):
    total = total + payment
    print(f"第{i+1}個月：{total:.2f}")
print(f"累積本金：{total:.2f}")'''),
    (["正報酬"], '''returns = [10, -5, 3, -2, 8]
count = 0
total = 0
for r in returns:
    if r > 0:
        count += 1
        total += r
print("正報酬次數：", count)
print("正報酬總和：", total)'''),
    (["前一日", "上漲比例", "上漲天數"], '''prices = [100, 110, 105, 120, 115]
count = 0
for i in range(1, len(prices)):
    if prices[i] > prices[i-1]:
        count += 1
rate = count / (len(prices) - 1)
print(f"上漲比例：{rate:.2%}")'''),
    (["定期投入達目標", "達目標月數"], '''payment = float(input("每月投入："))
target = float(input("目標金額："))
total = 0
month = 0
while total < target:
    total += payment
    month += 1
print("所需月數：", month)
print("累積本金：", total)'''),
    (["複利"], '''capital = float(input("本金："))
target = float(input("目標金額："))
rate = float(input("年報酬率(%)：")) / 100
year = 0
while capital < target:
    capital = capital * (1 + rate)
    year += 1
print("所需年數：", year)
print(f"最終資產：{capital:.2f}")'''),
    (["投資組合", "總市值"], '''stocks = [{"name": "台積電", "price": 1000, "shares": 10}, {"name": "鴻海", "price": 200, "shares": 20}, {"name": "聯發科", "price": 1500, "shares": 5}]
total = 0
for s in stocks:
    value = s["price"] * s["shares"]
    total += value
    print(f"{s['name']}：{value:,}")
print(f"總市值：{total:,}")'''),
    (["市值"], '''stock = {"name": "台積電", "price": 1000, "shares": 20}
value = stock["price"] * stock["shares"]
print("名稱：", stock["name"])
print("股數：", stock["shares"])
print(f"市值：{value:,}")'''),
    (["股票代碼", "代碼"], '''code = input("股票代碼：")
code = code.strip().upper()
print("代碼：", code)
print("長度：", len(code))
if code == "0050":
    print("元大台灣50")
elif code == "2330":
    print("台積電")
else:
    print("其他商品")'''),
    (["新聞"], '''news = input("輸入新聞內容：")
if "AI" in news.upper():
    print("包含 AI")
if "營收" in news:
    print("包含營收")
if "財報" in news:
    print("包含財報")'''),
    (["兩檔", "ETF比較", "比較兩檔"], '''import csv

def read_etf_prices(filename):
    prices_a = []
    prices_b = []
    with open(filename, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            prices_a.append(float(row["ETF_A"]))
            prices_b.append(float(row["ETF_B"]))
    return prices_a, prices_b

def calc_avg(prices):
    total = 0
    for p in prices:
        total += p
    return total / len(prices)

def calc_change(prices):
    return (prices[-1] - prices[0]) / prices[0]

prices_a, prices_b = read_etf_prices("etf_prices_week14.csv")
avg_a = calc_avg(prices_a)
avg_b = calc_avg(prices_b)
roi_a = calc_change(prices_a)
roi_b = calc_change(prices_b)
print(f"ETF A 平均：{avg_a:.2f}，最高：{max(prices_a):.2f}，最低：{min(prices_a):.2f}，漲跌幅：{roi_a:.2%}")
print(f"ETF B 平均：{avg_b:.2f}，最高：{max(prices_b):.2f}，最低：{min(prices_b):.2f}，漲跌幅：{roi_b:.2%}")
if roi_a > roi_b:
    print("ETF A 表現較佳")
elif roi_a < roi_b:
    print("ETF B 表現較佳")
else:
    print("兩檔表現相同")'''),
    (["函式", "def"], '''def calc_roi(buy, sell):
    return (sell - buy) / buy

def calc_avg(prices):
    total = 0
    for p in prices:
        total += p
    return total / len(prices)

buy = float(input("買入價："))
sell = float(input("賣出價："))
roi = calc_roi(buy, sell)
print(f"報酬率：{roi:.2%}")'''),
    (["Buy", "Hold", "Sell", "決策"], '''buy = float(input("買入價："))
sell = float(input("賣出價："))
roi = (sell - buy) / buy * 100
print(f"ROI：{roi:.2f}%")
if roi >= 10:
    print("Buy")
elif roi >= 5:
    print("Hold")
else:
    print("Sell")'''),
    (["獲利狀態", "獲利或虧損"], '''buy = float(input("買入價："))
sell = float(input("賣出價："))
profit = sell - buy
if profit > 0:
    print("獲利")
elif profit < 0:
    print("虧損")
else:
    print("持平")'''),
    (["損益", "ROI"], '''buy = float(input("買入價："))
sell = float(input("賣出價："))
shares = int(input("股數："))
cost = buy * shares
profit = (sell - buy) * shares
roi = profit / cost
print(f"成本：{cost:,.2f}")
print(f"損益：{profit:,.2f}")
print(f"ROI：{roi:,.2%}")'''),
]

def generate(question):
    q = question
    # 先比對整題範本
    for keywords, code in TEMPLATES:
        if any(k in q for k in keywords):
            # 股價統計類組合題優先走下方組裝
            if not ("平均" in q and ("最高" in q or "最低" in q)):
                return code
    lines = []
    if "輸入" in q and ("List" in q or "list" in q or "儲存" in q or "存入" in q):
        days = 5
        for n, zh in [(5, "五"), (10, "十"), (7, "七"), (3, "三"), (30, "三十")]:
            if zh + "天" in q or str(n) + "天" in q:
                days = n
        lines += ["prices = []", f"days = {days}", "for i in range(days):",
                  '    price = float(input(f"第{i+1}天股價："))', "    prices.append(price)", ""]
    elif "csv" in q.lower():
        lines += ["import csv", "", "prices = []",
                  'with open("stock_prices_week12.csv", "r", encoding="utf-8-sig", newline="") as file:',
                  "    reader = csv.DictReader(file)", "    for row in reader:",
                  '        prices.append(float(row["Close"]))', ""]
    elif "平均" in q or "最高" in q or "最低" in q or "漲跌幅" in q:
        lines += ["prices = [100, 110, 105, 120, 115]", ""]
    if "平均" in q:
        lines += ["average = sum(prices) / len(prices)", 'print(f"平均股價：{average:.2f}")']
    if "最高" in q:
        lines.append('print(f"最高價：{max(prices):.2f}")')
    if "最低" in q:
        lines.append('print(f"最低價：{min(prices):.2f}")')
    if "漲跌幅" in q or "報酬率" in q:
        lines += ["roi = (prices[-1] - prices[0]) / prices[0]", 'print(f"期間漲跌幅：{roi:.2%}")']
    if "上漲" in q or "下跌" in q:
        if "roi" not in "\n".join(lines):
            lines.append("roi = (prices[-1] - prices[0]) / prices[0]")
        lines += ["if roi > 0:", '    print("期間上漲")', "elif roi < 0:",
                  '    print("期間下跌")', "else:", '    print("期間持平")']
    if not lines:
        return "# 找不到對應範本，請改用 Colab 魔杖「轉換程式碼」"
    return "\n".join(lines)

def show(question):
    print(generate(question))
