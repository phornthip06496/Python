"""ตรรกะหลักสำหรับตรวจสอบผลการเรียน (ผ่าน / ไม่ผ่าน)"""

import csv
from dataclasses import dataclass

PASS_SCORE = 50.0  # เกณฑ์ผ่านเริ่มต้น (คะแนนเต็ม 100)

# ตารางเกรดมาตรฐาน (คะแนนขั้นต่ำ, เกรด, แต้มเกรด)
GRADE_TABLE = [
    (80, "A", 4.0),
    (75, "B+", 3.5),
    (70, "B", 3.0),
    (65, "C+", 2.5),
    (60, "C", 2.0),
    (55, "D+", 1.5),
    (50, "D", 1.0),
    (0, "F", 0.0),
]


@dataclass
class Result:
    name: str
    score: float
    grade: str
    point: float
    passed: bool

    @property
    def status(self) -> str:
        return "ผ่าน" if self.passed else "ไม่ผ่าน"


def validate_score(value) -> float:
    """แปลงค่าเป็นตัวเลขและตรวจว่าอยู่ในช่วง 0-100"""
    try:
        score = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"คะแนน '{value}' ไม่ใช่ตัวเลข")
    if not 0 <= score <= 100:
        raise ValueError(f"คะแนน {score} ต้องอยู่ระหว่าง 0 ถึง 100")
    return score


def get_grade(score: float):
    """คืนค่า (เกรด, แต้มเกรด) จากคะแนน"""
    for minimum, grade, point in GRADE_TABLE:
        if score >= minimum:
            return grade, point
    return "F", 0.0


def check_result(name: str, score, pass_score: float = PASS_SCORE) -> Result:
    """ตรวจผลการเรียนของนักเรียนหนึ่งคน"""
    score = validate_score(score)
    grade, point = get_grade(score)
    return Result(name, score, grade, point, score >= pass_score)


def load_csv(path: str, pass_score: float = PASS_SCORE):
    """อ่านไฟล์ CSV (คอลัมน์ name,score) คืนค่า (ผลลัพธ์, รายการข้อผิดพลาด)"""
    results, errors = [], []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for line_no, row in enumerate(reader, start=2):
            try:
                results.append(
                    check_result(row["name"].strip(), row["score"], pass_score)
                )
            except (ValueError, KeyError, AttributeError) as e:
                errors.append(f"บรรทัด {line_no}: {e}")
    return results, errors


def save_csv(path: str, results) -> None:
    """บันทึกผลลัพธ์ลงไฟล์ CSV"""
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "score", "grade", "point", "status"])
        for r in results:
            writer.writerow([r.name, r.score, r.grade, r.point, r.status])


def summarize(results) -> dict:
    """สรุปสถิติ"""
    total = len(results)
    passed = sum(r.passed for r in results)
    avg = sum(r.score for r in results) / total if total else 0.0
    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "average": avg,
    }
