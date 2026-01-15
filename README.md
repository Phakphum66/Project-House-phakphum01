# Project House – ระบบรับออกแบบและก่อสร้างบ้าน (Django)

ระบบตัวอย่างสำหรับ “รับออกแบบและก่อสร้างบ้าน” แยกเป็นหลายแอป (apps) ตามโดเมนงาน: สมัคร/ล็อกอิน, แคตตาล็อกแบบบ้าน, ขอออกแบบ, ขอใบเสนอราคา+สร้าง PDF, ติดตามงานก่อสร้าง, แชท, แดชบอร์ดแอดมิน, และอีเมลแจ้งเตือนแบบเทมเพลต

## Tech Stack
- Python + Django
- SQLite (dev)
- Media uploads: Pillow
- PDF: xhtml2pdf
- Email: Django email backend (ค่าเริ่มต้นเป็น console backend สำหรับ dev)

## Quick Start
1) สร้าง virtual env และติดตั้ง dependencies
- Windows PowerShell:
  - `python -m venv .venv`
  - `.\.venv\Scripts\Activate.ps1`
  - `pip install -r requirements.txt`

2) migrate และสร้าง superuser
- `python manage.py migrate`
- `python manage.py createsuperuser`

3) run server
- `python manage.py runserver`

เปิดเว็บ: `http://127.0.0.1:8000/`

ถ้าต้องการเข้าแคตตาล็อกโดยตรง: `http://127.0.0.1:8000/catalog/designs/`

## Production Configuration (Env Vars)
ตั้งค่าหลักผ่าน environment variables (ดูตัวอย่างใน `.env.example`)
- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG` (`1` หรือ `0`)
- `DJANGO_ALLOWED_HOSTS` (คั่นด้วย comma)
- `DJANGO_SITE_URL` (เช่น `https://your-domain.com` เพื่อให้ลิงก์ในอีเมลเป็น absolute)
- `DJANGO_CSRF_TRUSTED_ORIGINS` (คั่นด้วย comma, ใช้เมื่อ `DJANGO_DEBUG=0`)

Email (ถ้าใช้ SMTP):
- `DJANGO_EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend`
- `DJANGO_EMAIL_HOST`, `DJANGO_EMAIL_PORT`, `DJANGO_EMAIL_HOST_USER`, `DJANGO_EMAIL_HOST_PASSWORD`, `DJANGO_EMAIL_USE_TLS`

## Roles / Permissions
- **User (ทั่วไป)**
  - สมัคร/ล็อกอิน
  - ดูแคตตาล็อกแบบบ้าน
  - ส่งคำขอออกแบบ (Design Request) และจัดการเฉพาะของตนเอง
  - ขอใบเสนอราคา (Quote) และดูเฉพาะของตนเอง
  - ดูโครงการก่อสร้างที่ผูกกับ Quote ของตนเอง
  - เข้าแชทได้เฉพาะห้องที่เป็น participant

- **Admin** (ผ่าน `is_staff`/`is_superuser` หรือกลุ่ม `admin` หรือ `Profile.role=admin`)
  - จัดการแบบบ้าน (CRUD)
  - เห็นรายการ Design Requests/Quotes/Projects ทั้งหมด
  - อนุมัติ Quote
  - เพิ่ม Progress Update ให้โครงการก่อสร้าง
  - เข้าได้ทุกห้องแชท
  - เข้าแดชบอร์ด `/dashboard/`

## Apps Overview
- `apps/accounts`
  - Register/Login/Logout/Profile
  - `Profile` + Signals สร้างโปรไฟล์และจัดกลุ่มผู้ใช้
  - helper: `user_is_admin`, decorator: `admin_required`

- `apps/catalog`
  - `HouseDesign` (ชื่อ/รายละเอียด/รูปปก/ไฟล์แปลน)
  - CRUD (เขียนได้เฉพาะแอดมิน)

- `apps/designs`
  - `HouseDesignRequest` ผูกกับผู้ใช้ + แนบไฟล์/รูป
  - ผู้ใช้เห็นเฉพาะของตนเอง, แอดมินเห็นทั้งหมด
  - signal แจ้งแอดมินเมื่อมีคำขอใหม่

- `apps/quotes`
  - `Quote` สถานะ `pending/approved` ผูกผู้ใช้ + แบบบ้าน
  - เมื่ออนุมัติ: สร้างไฟล์ PDF (`xhtml2pdf`) จากเทมเพลต `quotes/contract_pdf.html`
  - signal แจ้งผู้ใช้เมื่ออนุมัติ

- `apps/construction`
  - `ConstructionProject` (OneToOne กับ Quote)
  - `ProgressUpdate` (เปอร์เซ็นต์/โน้ต/รูป)
  - สร้างโปรเจกต์อัตโนมัติเมื่อ Quote ถูกอนุมัติ และแจ้งเตือนเมื่อมี progress update

- `apps/chat`
  - `ChatRoom`/`Message`
  - Access control: participant-only (แอดมินเข้าได้ทุกห้อง)

- `apps/admin_dashboard`
  - Dashboard สรุปจำนวนข้อมูลสำคัญ (users/quotes/projects)
  - เปิดใช้เฉพาะแอดมิน

- `apps/emails`
  - Email service แบบเทมเพลต (subject/body ทั้ง txt/html)
  - utilities หา recipient ของแอดมิน
  - apps อื่นเรียกใช้ผ่าน signals

## Project Structure (High-level)
```
Project-House-phakphum01/
  apps/
    accounts/
    admin_dashboard/
    catalog/
    chat/
    construction/
    designs/
    emails/
    quotes/
  config/
  media/
  static/
  db.sqlite3
  manage.py
  requirements.txt
```

## Important Routes
- Auth
  - `/accounts/register/`
  - `/accounts/login/`
  - `/accounts/logout/`
  - `/accounts/profile/`

- Catalog
  - `/catalog/`

- Design Requests
  - `/designs/`

- Quotes
  - `/quotes/`

- Construction
  - `/construction/`

- Chat
  - `/chat/`

- Admin dashboard
  - `/dashboard/`

- Django admin
  - `/admin/`

## Media / Static
- Media ถูกเก็บในโฟลเดอร์ `media/` และถูก serve ในโหมด `DEBUG=True`
- Static assets อยู่ใน `static/`

### Upload Validation
มีการตรวจสอบพื้นฐานเพื่อลดความเสี่ยงไฟล์ไม่เหมาะสม/ไฟล์ใหญ่เกิน:
- รูป (`jpg/jpeg/png/webp`) จำกัดขนาดด้วย `MAX_IMAGE_UPLOAD_MB` (default 5 MB)
- ไฟล์แปลน (`pdf/jpg/jpeg/png`) จำกัดขนาดด้วย `MAX_FILE_UPLOAD_MB` (default 15 MB)
- PDF จำกัดขนาดด้วย `MAX_PDF_UPLOAD_MB` (default 15 MB)

## Email Behavior (Dev)
- ค่าเริ่มต้นเป็น console backend: อีเมลจะพิมพ์ออกที่ console/terminal
- สามารถเปลี่ยนเป็น SMTP ได้โดยปรับค่าใน `config/settings.py` (เช่น `EMAIL_HOST`, `EMAIL_PORT`, ฯลฯ)

## Security Notes (Baseline)
- ใช้ `LoginRequired` และ object-level checks เพื่อลดความเสี่ยง IDOR
- ใช้ CSRF protection ผ่าน Django templates/forms
- สำหรับ production ควรตั้งค่า `DEBUG=False`, `ALLOWED_HOSTS`, secret management, secure cookies, HTTPS/HSTS, และพิจารณา rate limiting/audit log ตามความเหมาะสม
