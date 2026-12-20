"""Colab 小幫手：依中文題目關鍵字，用既有練習寫法組出程式碼。不使用外部 API。"""

def generate(question):
    q = question
    lines = []
    # 輸入多天股價存 List（既有寫法：第10格）
    if "輸入" in q and ("List" in q or "list" in q or "儲存" in q or "存入" in q):
        days = 5
        for n, zh in [(5, "五"), (10, "十"), (7, "七"), (3, "三")]:
            if zh + "天" in q or str(n) + "天" in q:
                days = n
        lines += [
            "prices = []",
            f"days = {days}",
            "for i in range(days):",
            '    price = float(input(f"第{i+1}天股價："))',
            "    prices.append(price)",
            "",
        ]
    elif "csv" in q.lower() or "CSV" in q:
        lines += [
            "import csv",
            "",
            "prices = []",
            'with open("stock_prices_week12.csv", "r", encoding="utf-8-sig", newline="") as file:',
            "    reader = csv.DictReader(file)",
            "    for row in reader:",
            '        prices.append(float(row["Close"]))',
            "",
        ]
    if "平均" in q:
        lines += [
            "average = sum(prices) / len(prices)",
            'print(f"平均股價：{average:.2f}")',
        ]
    if "最高" in q:
        lines.append('print(f"最高價：{max(prices):.2f}")')
    if "最低" in q:
        lines.append('print(f"最低價：{min(prices):.2f}")')
    if "漲跌幅" in q or "報酬率" in q:
        lines += [
            "roi = (prices[-1] - prices[0]) / prices[0]",
            'print(f"期間漲跌幅：{roi:.2%}")',
        ]
    if "上漲" in q or "下跌" in q:
        lines += [
            "if roi > 0:",
            '    print("期間上漲")',
            "elif roi < 0:",
            '    print("期間下跌")',
            "else:",
            '    print("期間持平")',
        ]
    if not lines:
        return "# 找不到對應範本，請改用 Colab 魔杖「轉換程式碼」"
    return "\n".join(lines)

def show(question):
    code = generate(question)
    print(code)
    return code
