# โปรแกรมตรวจสอบผลการเรียน (ผ่าน / ไม่ผ่าน)

ต้องการ Python 3.8 ขึ้นไป (ไม่ต้องติดตั้งไลบรารีเพิ่ม)

## วิธีใช้
```
python main.py                                  # โหมดเมนูโต้ตอบ
python main.py students.csv                     # ตรวจจากไฟล์ CSV
python main.py students.csv -o result.csv       # บันทึกผลเป็น CSV
python main.py students.csv --pass-score 60     # เปลี่ยนเกณฑ์ผ่าน
python -m unittest -v                           # รันชุดทดสอบ
```

## รูปแบบไฟล์ CSV
คอลัมน์ `name,score` (คะแนน 0-100) ดูตัวอย่างใน `students.csv`

## เกณฑ์เกรด
80+ = A, 75 = B+, 70 = B, 65 = C+, 60 = C, 55 = D+, 50 = D, ต่ำกว่า 50 = F
เกณฑ์ผ่านเริ่มต้นคือ 50 คะแนน (แก้ได้ที่ `PASS_SCORE` ใน `grader.py` หรือใช้ `--pass-score`)
