#!/usr/bin/env python3
"""将6道题的答案写回原 xlsx 文件"""

import openpyxl
from openpyxl.utils import get_column_letter
from datetime import date, datetime
from collections import defaultdict, Counter
from copy import copy

FILE = '/Users/liangbin/Desktop/区块链/绩效笔试题Excel-姓名+日期（需在40分钟内完成）.xlsx'
OUTPUT = '/Users/liangbin/Desktop/区块链/绩效笔试题Excel-已完成.xlsx'
TODAY = date(2026, 6, 25)

# ============================================================
# 奖金标准
# ============================================================
BONUS = {
    'G0': 500, 'G1': 600, 'G2': 700, 'G3': 800, 'G4': 900,
    'G5': 1000, 'G6': 1100, 'G7': 1200, 'G8': 1300, 'G9': 1400
}

# ============================================================
# 系数标准
# ============================================================
COEFF_G0_G5 = [
    (0.00, 0.70, 1.2),    # <70%
    (0.70, 0.75, 1.4),    # [70%, 75%)
    (0.75, 0.80, 1.6),    # [75%, 80%)
    (0.80, 0.85, 1.8),    # [80%, 85%)
    (0.85, 0.90, 2.0),    # [85%, 90%)
    (0.90, 1.01, 3.0),    # >=90%
]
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
    level_num = int(level[1:])
    table = COEFF_G0_G5 if level_num <= 5 else COEFF_G6_G9
    for low, high, coeff in table:
        if low <= renewal_rate < high:
            return coeff
    return 0


def calc_age(birth_date):
    """计算周岁年龄"""
    if not birth_date:
        return 0
    if isinstance(birth_date, str):
        birth_date = datetime.strptime(birth_date, '%Y-%m-%d').date()
    elif isinstance(birth_date, datetime):
        birth_date = birth_date.date()
    return TODAY.year - birth_date.year - ((TODAY.month, TODAY.day) < (birth_date.month, birth_date.day))


# ============================================================
# 打开原文件
# ============================================================
wb = openpyxl.load_workbook(FILE)
ws = wb['笔试实操题']
ws2 = wb['收房量']

# ============================================================
# 读取收房量数据，构建 SUMIFS 结果
# ============================================================
shoufang_map = defaultdict(int)
for row in ws2.iter_rows(min_row=2, values_only=True):
    if not row[1] or not row[2]:
        continue
    product = str(row[1]).strip()
    emp_id = str(row[2]).strip()
    qty = int(row[3]) if row[3] else 0
    if product == '友家6.0':
        shoufang_map[emp_id] += qty

# ============================================================
# 识别并处理每一行
# ============================================================
# 表头在第1行，数据从第2行开始
# 需要找到所有包含员工工号的数据行
# 数据行的特征：A列是纯数字且长度>=6

data_rows_info = []  # (row_idx, emp_id, id_str, birth_date, dept, source, level, renewal_rate)

for row_idx in range(2, ws.max_row + 1):
    cell_a = ws.cell(row=row_idx, column=1).value
    emp_id = str(cell_a).strip() if cell_a else ''

    if not emp_id.isdigit() or len(emp_id) < 6:
        continue  # 跳过非数据行（如标准表行、题目说明等）

    # 读取各列原始值
    id_val = str(ws.cell(row=row_idx, column=3).value or '').strip()
    birth_val = ws.cell(row=row_idx, column=6).value
    dept_val = str(ws.cell(row=row_idx, column=7).value or '').strip()
    source_val = str(ws.cell(row=row_idx, column=8).value or '').strip()
    level_val = str(ws.cell(row=row_idx, column=9).value or '').strip()
    renewal_val = ws.cell(row=row_idx, column=11).value

    # 解析续约率
    try:
        renewal_rate = float(renewal_val) if renewal_val else 0
    except:
        renewal_rate = 0

    # 解析出生日期
    birth_date = None
    if birth_val:
        if isinstance(birth_val, datetime):
            birth_date = birth_val
        elif isinstance(birth_val, str):
            try:
                birth_date = datetime.strptime(birth_val.strip(), '%Y-%m-%d')
            except:
                pass

    # === 题1：写年龄到 E 列 (column 5) ===
    age = calc_age(birth_date)
    ws.cell(row=row_idx, column=5).value = age

    # === 题2：写邮箱到 D 列 (column 4) ===
    email = f"{id_val}@ziroom.com" if id_val else ''
    ws.cell(row=row_idx, column=4).value = email

    # === 题4：写奖金到 J 列 (column 10) ===
    bonus = BONUS.get(level_val, 0)
    ws.cell(row=row_idx, column=10).value = bonus

    # === 题5：写系数到 L 列 (column 12) ===
    coeff = get_coefficient(level_val, renewal_rate) if level_val else 0
    ws.cell(row=row_idx, column=12).value = coeff

    # === 题6：写收房量到 M 列 (column 13) ===
    sf = shoufang_map.get(emp_id, 0)
    ws.cell(row=row_idx, column=13).value = sf

    data_rows_info.append({
        'row': row_idx,
        '员工工号': emp_id,
        '姓名': str(ws.cell(row=row_idx, column=2).value or ''),
        'ID': id_val,
        '出生日期': birth_date,
        '年龄': age,
        '部门': dept_val,
        '招聘来源': source_val,
        '职级': level_val,
        '续约率': renewal_rate,
        '奖金': bonus,
        '系数': coeff,
        '收房量': sf,
    })

print(f"已填充 {len(data_rows_info)} 行数据")

# ============================================================
# 题3：创建透视表（新 Sheet）
# ============================================================
pts = wb.create_sheet('题3-内部推荐透视')

# 筛选内部推荐
internal = [d for d in data_rows_info if d['招聘来源'] == '内部推荐']
total_internal = len(internal)

# 按部门汇总
dept_groups = defaultdict(list)
for d in internal:
    dept_groups[d['部门']].append(d)

# 写透视表
pts.cell(row=1, column=1).value = '题3：数据透视 — 招聘来源=内部推荐'
pts.cell(row=1, column=1).font = openpyxl.styles.Font(bold=True, size=14)

pts.cell(row=3, column=1).value = f'内部推荐总人数: {total_internal}'
pts.cell(row=3, column=1).font = openpyxl.styles.Font(bold=True)

# 表头
headers = ['部门', '人数', '占比', '平均年龄']
for col, h in enumerate(headers, 1):
    cell = pts.cell(row=5, column=col)
    cell.value = h
    cell.font = openpyxl.styles.Font(bold=True)
    cell.fill = openpyxl.styles.PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    cell.font = openpyxl.styles.Font(bold=True, color='FFFFFF')

# 数据
row = 6
for dept in sorted(dept_groups.keys()):
    group = dept_groups[dept]
    count = len(group)
    ratio = count / total_internal
    avg_age = sum(d['年龄'] for d in group) / count

    pts.cell(row=row, column=1).value = dept
    pts.cell(row=row, column=2).value = count
    pts.cell(row=row, column=3).value = ratio
    pts.cell(row=row, column=3).number_format = '0.0%'
    pts.cell(row=row, column=4).value = round(avg_age, 1)
    row += 1

# 合计行
row_total = row
pts.cell(row=row, column=1).value = '合计'
pts.cell(row=row, column=1).font = openpyxl.styles.Font(bold=True)
pts.cell(row=row, column=2).value = total_internal
pts.cell(row=row, column=3).value = 1.0
pts.cell(row=row, column=3).number_format = '0.0%'
pts.cell(row=row, column=4).value = round(sum(d['年龄'] for d in internal) / total_internal, 1)

# 调整列宽
pts.column_dimensions['A'].width = 20
pts.column_dimensions['B'].width = 10
pts.column_dimensions['C'].width = 12
pts.column_dimensions['D'].width = 12

# ============================================================
# 调整笔试实操题列宽
# ============================================================
for col, w in enumerate([12, 10, 14, 24, 8, 14, 18, 14, 8, 8, 10, 8, 10], 1):
    ws.column_dimensions[get_column_letter(col)].width = w

# ============================================================
# 保存
# ============================================================
wb.save(OUTPUT)
print(f"\n✅ 已完成！保存到: {OUTPUT}")
print(f"   - Sheet「笔试实操题」: 填充了 邮箱/年龄/奖金/系数/收房量")
print(f"   - Sheet「题3-内部推荐透视」: 新建数据透视表")
print(f"   - 共 {len(data_rows_info)} 人，内部推荐 {total_internal} 人")
