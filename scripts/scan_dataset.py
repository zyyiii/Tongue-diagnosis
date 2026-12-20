from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"

image_exts = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}

files = []
for p in RAW_DIR.rglob("*"):
    if p.is_file() and p.suffix.lower() in image_exts:
        files.append(p)

print("找到的图片数：", len(files))
print("前 3 个路径：")
for p in files[:3]:
    print(p.relative_to(ROOT))

with Image.open(files[0]) as img:
    print("第一张：", files[0].stem, img.size, img.mode)


person_counts = {}        #这个人的图片数
dimension_counts = {}     #这种尺寸的图片数
failed = []               #保存打不开的图片和原因
for p in files:
    try:
        with Image.open(p) as img:
            width, height = img.size
    except Exception as e:
        # 损坏就跳过
        failed.append((p, str(e)))
        continue
    #按人计数
    person = p.parent.name
    person_counts[person] = person_counts.get(person, 0) + 1
    #按宽高计数
    size_key = f"{width}x{height}" 
    dimension_counts[size_key] = dimension_counts.get(size_key, 0) + 1

print("成功读取的图片数：", sum(person_counts.values()))
print("人数（子文件夹数）：", len(person_counts))
print("不同宽高组合数：", len(dimension_counts))
print("读取失败数：", len(failed))
print("每人图片数范围：", min(person_counts.values()), "到", max(person_counts.values()))




# dimension_counts.items() 会给出 (尺寸, 张数) 这样的一对一对数据
# key=lambda item: item[1]：按每对的第 2 个元素（张数）排序
# reverse=True：从大到小排
TOP_N = 10
ranked_dimensions = sorted(
    dimension_counts.items(),
    key=lambda item: item[1],
    reverse=True,
)
total = sum(person_counts.values())
print()
print(f"共 {total} 张图片，{len(person_counts)} 个人，{len(dimension_counts)} 种宽高组合")
print(f"\n最常见尺寸 Top {TOP_N}：")
print("宽x高\t张数\t占比")
for size_key, count in ranked_dimensions[:TOP_N]:
    percent = count / total * 100
    print(f"{size_key}\t{count}\t{percent:.2f}%")



#生成 Markdown 报告
# 统计“每人图片数”的分布：例如 {1: 5992} 表示有 5992 人各 1 张
person_count_hist = {}
for count in person_counts.values():
    person_count_hist[count] = person_count_hist.get(count, 0) + 1

# 统计“每种尺寸出现几次”的分布：例如 {1: 5601, 2: 188, 3: 5}
dimension_count_hist = {}
for count in dimension_counts.values():
    dimension_count_hist[count] = dimension_count_hist.get(count, 0) + 1

# 创建 outputs 文件夹（不存在就创建，已存在也不报错）
output_dir = ROOT / "outputs"
output_dir.mkdir(parents=True, exist_ok=True)

report_path = output_dir / "数据扫描报告.md"

# 用列表逐行拼出 Markdown 文本
lines = []
lines.append("# 舌象数据集扫描报告")
lines.append("")
lines.append("## 一、总体情况")
lines.append("")
lines.append("| 项目 | 数值 |")
lines.append("| --- | ---: |")
lines.append("| 扫描目录 | `data/raw` |")
lines.append(f"| 找到图片数 | {len(files)} |")
lines.append(f"| 成功读取图片数 | {total} |")
lines.append(f"| 读取失败数 | {len(failed)} |")
lines.append(f"| 人数（子文件夹数） | {len(person_counts)} |")
lines.append(f"| 每人图片数最少 / 最多 | {min(person_counts.values())} / {max(person_counts.values())} |")
lines.append(f"| 不同宽高组合数 | {len(dimension_counts)} |")
lines.append("")
lines.append("## 二、按人分组")
lines.append("")
lines.append("| 每人图片数 | 人数 |")
lines.append("| ---: | ---: |")
for count, people in sorted(person_count_hist.items()):
    lines.append(f"| {count} | {people} |")
lines.append("")
lines.append("## 三、图片尺寸分布")
lines.append("")
lines.append("按原始图片的宽 × 高（像素）统计。")
lines.append("")
lines.append(f"最常见尺寸 Top {TOP_N}：")
lines.append("")
lines.append("| 排名 | 宽 × 高 | 图片数 | 占比 |")
lines.append("| ---: | --- | ---: | ---: |")
for rank, (size_key, count) in enumerate(ranked_dimensions[:TOP_N], start=1):
    display_size = size_key.replace("x", " × ")
    lines.append(f"| {rank} | {display_size} | {count} | {count / total * 100:.2f}% |")
lines.append("")
lines.append("各尺寸出现次数的分布：")
lines.append("")
lines.append("| 某尺寸的图片数（次） | 这样的尺寸有多少种 |")
lines.append("| ---: | ---: |")
for count, num_sizes in sorted(dimension_count_hist.items()):
    lines.append(f"| {count} | {num_sizes} |")
lines.append("")
lines.append("## 四、读取失败的文件")
lines.append("")
if failed:
    for path, message in failed:
        lines.append(f"- `{path.relative_to(ROOT)}`：{message}")
else:
    lines.append("无。")
lines.append("")

# 把很多行用换行符连成一个字符串，再用 UTF-8 写入文件
report_text = "\n".join(lines) + "\n"
report_path.write_text(report_text, encoding="utf-8")

print(f"\n报告已生成：{report_path}")