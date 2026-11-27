#!/usr/bin/env python3
"""解法：区块链绩效笔试题 - 6道题全部解答"""

import openpyxl
from datetime import date
from copy import copy

FILE = '/Users/liangbin/Desktop/区块链/绩效笔试题Excel-姓名+日期（需在40分钟内完成）.xlsx'
TODAY = date(2026, 6, 25)

wb = openpyxl.load_workbook(FILE, data_only=True)

# ============================================================
# 读取 笔试实操题 sheet
# ============================================================
ws = wb['笔试实操题']

# 解析所有行
rows = list(ws.iter_rows(min_row=1, values_only=True))

# 第1行是表头
header = [str(c) if c else '' for c in rows[0]]
print("=== 表头 ===")
for i, h in enumerate(header[:15]):
    print(f"  列{i}: {h}")

# 找出数据行（有员工工号的行）
data_rows = []
for row in rows[1:]:
    emp_id = str(row[0]).strip() if row[0] else ''
    if emp_id.isdigit() and len(emp_id) >= 6:
        data_rows.append({
            '员工工号': emp_id,
            '姓名': str(row[1]) if row[1] else '',
            'ID': str(row[2]).strip() if row[2] else '',
            '出生日期': row[5] if row[5] else None,  # datetime or string
            '部门': str(row[6]).strip() if row[6] else '',
            '招聘来源': str(row[7]).strip() if row[7] else '',
            '职级': str(row[8]).strip() if row[8] else '',
            '续约率': float(row[10]) if row[10] else 0,
        })

print(f"\n共 {len(data_rows)} 条员工数据\n")

# ============================================================
# 题1：根据出生日期计算年龄（截止 2026-06-25）
# ============================================================
print("=" * 60)
print("题1：年龄计算")
print("=" * 60)

for d in data_rows:
    bd = d['出生日期']
    if bd:
        if isinstance(bd, str):
            from datetime import datetime
            bd = datetime.strptime(bd, '%Y-%m-%d').date()
        elif isinstance(bd, datetime):
            bd = bd.date()
        # 计算周岁
        age = TODAY.year - bd.year - ((TODAY.month, TODAY.day) < (bd.month, bd.day))
        d['年龄'] = age
    else:
        d['年龄'] = 0

print("前10条示例：")
for d in data_rows[:10]:
    print(f"  {d['姓名']} 出生 {d['出生日期']} → 年龄 {d['年龄']}")

# ============================================================
# 题2：补充邮箱 = ID@ziroom.com
# ============================================================
print("\n" + "=" * 60)
print("题2：邮箱地址")
print("=" * 60)
for d in data_rows:
    d['邮箱'] = f"{d['ID']}@ziroom.com"

for d in data_rows[:5]:
    print(f"  {d['姓名']} ID={d['ID']} → 邮箱={d['邮箱']}")

# ============================================================
# 题3：数据透视 - 招聘来源=内部推荐，按部门求人数、占比、平均年龄
# ============================================================
print("\n" + "=" * 60)
print("题3：数据透视（招聘来源=内部推荐）")
print("=" * 60)

internal = [d for d in data_rows if d['招聘来源'] == '内部推荐']
total_internal = len(internal)

# 按部门分组
dept_groups = {}
for d in internal:
    dept = d['部门']
    if dept not in dept_groups:
        dept_groups[dept] = []
    dept_groups[dept].append(d)

print(f"\n内部推荐总人数: {total_internal}")
print(f"{'部门':<20} {'人数':>6} {'占比':>8} {'平均年龄':>8}")
print("-" * 50)

for dept in sorted(dept_groups.keys()):
    group = dept_groups[dept]
    count = len(group)
    ratio = count / total_internal
    avg_age = sum(d['年龄'] for d in group) / count
    print(f"  {dept:<18} {count:>6} {ratio:>7.1%} {avg_age:>8.1f}")

# ============================================================
# 题4：根据职级匹配奖金
# ============================================================
print("\n" + "=" * 60)
print("题4：奖金匹配（职级 → 奖金）")
print("=" * 60)

BONUS = {
    'G0': 500, 'G1': 600, 'G2': 700, 'G3': 800, 'G4': 900,
    'G5': 1000, 'G6': 1100, 'G7': 1200, 'G8': 1300, 'G9': 1400
}

for d in data_rows:
    d['奖金'] = BONUS.get(d['职级'], 0)

# 按职级统计
from collections import Counter
level_count = Counter(d['职级'] for d in data_rows)
for lv in sorted(level_count.keys()):
    count = level_count[lv]
    bonus = BONUS.get(lv, 0)
    print(f"  职级 {lv}: {count}人, 每人奖金 {bonus}")

# ============================================================
# 题5：根据续约率 + 职级匹配系数
# ============================================================
print("\n" + "=" * 60)
print("题5：系数匹配（续约率 + 职级 → 系数）")
print("=" * 60)

# 系数表
# G0-G5 档
COEFF_G0_G5 = [
    (0.00, 0.70, 1.2),    # <70%
    (0.70, 0.75, 1.4),    # [70%, 75%)
    (0.75, 0.80, 1.6),    # [75%, 80%)
    (0.80, 0.85, 1.8),    # [80%, 85%)
    (0.85, 0.90, 2.0),    # [85%, 90%)
    (0.90, 1.01, 3.0),    # >=90%
]
# G6-G9 档
COEFF_G6_G9 = [
    (0.00, 0.70, 2.1),    # <70%
    (0.70, 0.75, 2.5),    # [70%, 75%)
    (0.75, 0.80, 2.7),    # [75%, 80%)
    (0.80, 0.85, 2.8),    # [80%, 85%)
    (0.85, 0.90, 2.9),    # [85%, 90%)
    (0.90, 1.01, 4.0),    # >=90%
]

def get_coefficient(level, renewal_rate):
    """根据职级和续约率返回系数"""
    level_num = int(level[1:])  # G3 → 3
    table = COEFF_G0_G5 if level_num <= 5 else COEFF_G6_G9
    for low, high, coeff in table:
        if low <= renewal_rate < high:
            return coeff
    return 0

for d in data_rows:
    d['系数'] = get_coefficient(d['职级'], d['续约率'])

# 示例
print("各档位示例：")
for d in data_rows[:5]:
    print(f"  {d['姓名']} 职级{d['职级']} 续约率{d['续约率']} → 系数 {d['系数']}")

# 验证几个边界
print("\n边界验证：")
test_cases = [('G3', 0.69, COEFF_G0_G5), ('G3', 0.72, COEFF_G0_G5),
              ('G3', 0.898, COEFF_G0_G5), ('G7', 0.659, COEFF_G6_G9),
              ('G7', 0.867, COEFF_G6_G9), ('G9', 0.932, COEFF_G6_G9)]
for lv, rate, tbl in test_cases:
    c = get_coefficient(lv, rate)
    print(f"  职级{lv} 续约率{rate} → 系数 {c}")

# ============================================================
# 题6：求收房量 = SUMIFS(收房量, 产品版本="友家6.0", 员工工号=xxx)
# ============================================================
print("\n" + "=" * 60)
print("题6：收房量（产品版本=友家6.0）")
print("=" * 60)

# 读取收房量 sheet
ws2 = wb['收房量']
shoufang_rows = list(ws2.iter_rows(min_row=2, values_only=True))

# 构建按员工工号汇总的收房量（仅友家6.0）
from collections import defaultdict
shoufang_map = defaultdict(int)

for row in shoufang_rows:
    if not row[1] or not row[2]:
        continue
    product = str(row[1]).strip()
    emp_id = str(row[2]).strip()
    qty = int(row[3]) if row[3] else 0
    if product == '友家6.0':
        shoufang_map[emp_id] += qty

print(f"友家6.0 收房记录: {len(shoufang_map)} 个员工有收房记录")

for d in data_rows:
    d['收房量'] = shoufang_map.get(d['员工工号'], 0)

# 显示几个
for d in data_rows[:5]:
    print(f"  {d['姓名']} (工号{d['员工工号']}) → 收房量 {d['收房量']}")

# 检查是否有员工没有收房记录
no_record = [d for d in data_rows if d['收房量'] == 0]
if no_record:
    print(f"\n⚠️ {len(no_record)} 人无友家6.0收房记录:")
    for d in no_record:
        print(f"  {d['员工工号']} {d['姓名']}")

# ============================================================
# 汇总输出 - 完整表格
# ============================================================
print("\n\n")
print("=" * 80)
print("📊 完整答题结果汇总")
print("=" * 80)
print(f"{'工号':<10} {'姓名':<10} {'ID':<14} {'邮箱':<24} {'年龄':>4} {'部门':<16} {'来源':<10} {'职级':>4} {'奖金':>6} {'续约率':>10} {'系数':>6} {'收房量':>6}")
print("-" * 140)

for d in data_rows:
    print(f"{d['员工工号']:<10} {d['姓名']:<10} {d['ID']:<14} {d['邮箱']:<24} {d['年龄']:>4} {d['部门']:<16} {d['招聘来源']:<10} {d['职级']:>4} {d['奖金']:>6} {d['续约率']:>10.3f} {d['系数']:>6} {d['收房量']:>6}")

# 导出到 CSV
import csv
csv_path = '/Users/liangbin/Desktop/区块链/答题结果.csv'
with open(csv_path, 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(['员工工号', '姓名', 'ID', '邮箱地址', '年龄', '出生日期', '部门', '招聘来源', '职级', '奖金', '续约率', '系数', '收房量'])
    for d in data_rows:
        writer.writerow([
            d['员工工号'], d['姓名'], d['ID'], d['邮箱'], d['年龄'],
            str(d['出生日期']), d['部门'], d['招聘来源'], d['职级'],
            d['奖金'], d['续约率'], d['系数'], d['收房量']
        ])

print(f"\n✅ 结果已导出到: {csv_path}")
print("   可直接复制粘贴到 Excel 中！")
