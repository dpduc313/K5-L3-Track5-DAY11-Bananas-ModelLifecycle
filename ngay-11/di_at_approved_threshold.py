"""DI giới tính từng tháng ở ngưỡng ghi trong nhật ký và ở ngưỡng được duyệt 0.50.

Chạy từ gốc repo: py ngay-11/di_at_approved_threshold.py
Đọc du-lieu/nhat-ky-van-hanh.csv, ghi ket-qua/di-at-approved-threshold.md.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPROVED_THRESHOLD = 0.50


def disparate_impact(rows, is_approved):
    rates = []
    for gender in ("Nam", "Nữ"):
        group = [row for row in rows if row["gioi_tinh"] == gender]
        rates.append(sum(is_approved(row) for row in group) / len(group))
    return min(rates) / max(rates)


def main():
    with open(ROOT / "du-lieu" / "nhat-ky-van-hanh.csv", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    lines = ["# DI giới tính ở ngưỡng đã dùng và ở ngưỡng được duyệt", "",
             "| Tháng | DI theo đề xuất đã ghi | DI nếu dùng ngưỡng 0.50 |", "|---|---:|---:|"]
    for month in sorted({row["thang"] for row in rows}):
        monthly = [row for row in rows if row["thang"] == month]
        logged = disparate_impact(monthly, lambda row: row["de_xuat"] == "DUYET")
        approved = disparate_impact(monthly, lambda row: float(row["diem"]) >= APPROVED_THRESHOLD)
        lines.append(f"| {month} | {logged:.2f} | {approved:.2f} |")
    output = ROOT / "ket-qua" / "di-at-approved-threshold.md"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
