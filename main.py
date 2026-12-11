"""โปรแกรมตรวจสอบผลการเรียน (ผ่าน / ไม่ผ่าน)

วิธีใช้:
    python main.py                       # เปิดเมนูโต้ตอบ
    python main.py students.csv          # ตรวจจากไฟล์ CSV
    python main.py students.csv -o out.csv --pass-score 60
"""

import argparse

from grader import (PASS_SCORE, check_result, load_csv, save_csv, summarize)


def print_table(results) -> None:
    print(f"\n{'ชื่อ':<20}{'คะแนน':>8}{'เกรด':>6}{'ผล':>10}")
    print("-" * 44)
    for r in results:
        print(f"{r.name:<20}{r.score:>8.2f}{r.grade:>6}{r.status:>10}")
    s = summarize(results)
    print("-" * 44)
    print(f"ทั้งหมด {s['total']} คน | ผ่าน {s['passed']} | "
          f"ไม่ผ่าน {s['failed']} | คะแนนเฉลี่ย {s['average']:.2f}")


def interactive(pass_score: float) -> None:
    results = []
    while True:
        print("\n===== ตรวจสอบผลการเรียน =====")
        print("1) กรอกคะแนนนักเรียน")
        print("2) แสดงผลทั้งหมด")
        print("3) ออกจากโปรแกรม")
        choice = input("เลือกเมนู (1-3): ").strip()

        if choice == "1":
            name = input("ชื่อนักเรียน: ").strip() or "ไม่ระบุชื่อ"
            try:
                r = check_result(name, input("คะแนน (0-100): "), pass_score)
            except ValueError as e:
                print(f"ผิดพลาด: {e}")
                continue
            results.append(r)
            print(f"→ {r.name}: {r.score:.2f} คะแนน เกรด {r.grade} ({r.status})")
        elif choice == "2":
            print_table(results) if results else print("ยังไม่มีข้อมูล")
        elif choice == "3":
            print("ขอบคุณที่ใช้งาน")
            break
        else:
            print("กรุณาเลือก 1-3")


def main() -> None:
    parser = argparse.ArgumentParser(description="ตรวจสอบผลการเรียน ผ่าน/ไม่ผ่าน")
    parser.add_argument("csv_file", nargs="?", help="ไฟล์ CSV (คอลัมน์ name,score)")
    parser.add_argument("-o", "--output", help="บันทึกผลลัพธ์เป็นไฟล์ CSV")
    parser.add_argument("--pass-score", type=float, default=PASS_SCORE,
                        help=f"คะแนนขั้นต่ำที่ผ่าน (ค่าเริ่มต้น {PASS_SCORE:g})")
    args = parser.parse_args()

    if not args.csv_file:
        interactive(args.pass_score)
        return

    try:
        results, errors = load_csv(args.csv_file, args.pass_score)
    except FileNotFoundError:
        print(f"ไม่พบไฟล์: {args.csv_file}")
        return

    print_table(results)
    for e in errors:
        print(f"ข้ามข้อมูลที่ผิดพลาด - {e}")
    if args.output:
        save_csv(args.output, results)
        print(f"บันทึกผลลัพธ์ที่ {args.output} แล้ว")


if __name__ == "__main__":
    main()
