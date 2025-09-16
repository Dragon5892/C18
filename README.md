# Enhanced Educational Bot - البوت التعليمي المحسن

## نظرة عامة / Overview

This is an enhanced version of the Educational Bot with advanced features including:

هذا إصدار محسن من البوت التعليمي مع ميزات متقدمة تشمل:

### الميزات الجديدة / New Features

1. **نظام الكليات والأقسام / Faculty-Department System**
   - ربط الكليات بالأقسام (علاقة متعددة)
   - إمكانية تخصيص نفس القسم لعدة كليات
   - تنظيم المحتوى حسب الكلية والفرقة والفصل الدراسي والقسم

2. **رفع ومعالجة الملفات / File Upload & Processing**
   - دعم ملفات Word (.docx, .doc)
   - دعم ملفات PDF  
   - دعم ملفات نصية (.txt)
   - دعم الصور (JPG, PNG, GIF)
   - معالجة تلقائية لاستخراج النصوص من الملفات

3. **نظام الجلسات والمحادثات المحسن / Enhanced Session & Conversation System**
   - تسجيل مفصل للمحادثات مع معرفات جلسات منفصلة
   - حفظ تفاصيل الجلسة (الكلية، الفرقة، الفصل، الأقسام)
   - إمكانية عرض المحادثات السابقة للمديرين
   - تتبع أوقات الاستجابة ومصادر المعلومات

4. **لوحة المطور للكتب / Developer Panel for Books**
   - رفع الكتب مع تخصيصها للكلية والفرقة والفصل
   - ربط الكتب بعدة أقسام
   - معالجة الكتب في الخلفية
   - البحث التلقائي في محتوى الكتب للرد على الأسئلة

5. **رفع الملفات في المحادثة / Chat File Upload**
   - إمكانية رفع الملفات والصور أثناء المحادثة
   - سحب وإفلات الملفات
   - معاينة الصور المرفوعة

## متطلبات التشغيل / Requirements

### Python Libraries
```
Flask==2.3.3
Flask-CORS==4.0.0
requests==2.31.0
Werkzeug==2.3.7
gunicorn==23.0.0
google-generativeai
python-dotenv
python-docx==0.8.11
PyPDF2==3.0.1
pdfplumber==0.9.0
docx2txt==0.8
openpyxl==3.1.2
Pillow==10.0.1
```

### Environment Variables
Create a `.env` file with:
```
GEMINI_API_KEY=your_gemini_api_key_here
SECRET_KEY=your_secret_key_here
```

## التثبيت والتشغيل / Installation & Setup

### 1. Install Dependencies / تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

### 2. Initialize Database / تهيئة قاعدة البيانات
```bash
python init_db.py
```

### 3. Run Application / تشغيل التطبيق
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## الاستخدام / Usage

### للمستخدمين / For Users

1. **بدء محادثة جديدة / Starting a New Chat**
   - اختر الكلية من القائمة المنسدلة
   - اختر الفرقة الدراسية
   - اختر الفصل الدراسي
   - اختر الأقسام المطلوبة (يمكن اختيار أكثر من قسم)
   - اضغط "بدء المحادثة"

2. **التفاعل مع البوت / Interacting with the Bot**
   - اكتب سؤالك في صندوق النص
   - يمكنك رفع ملفات أثناء المحادثة
   - البوت سيجيب بناءً على الكتب المرفوعة للكلية والأقسام المحددة

3. **رفع الملفات / File Upload**
   - اسحب وأفلت الملفات في منطقة الرفع
   - أو انقر على زر "اختيار ملفات"
   - الأنواع المدعومة: PDF, Word, Text, Images

### للمديرين / For Administrators

1. **تسجيل الدخول / Admin Login**
   - انقر على "دخول المدير"
   - Username: `admin`
   - Password: `admin123`

2. **إدارة الكتب / Books Management**
   - رفع كتب جديدة مع تحديد الكلية والفرقة والفصل
   - ربط الكتاب بعدة أقسام
   - متابعة حالة معالجة الكتب

3. **سجل المحادثات / Conversation History**
   - عرض جميع الجلسات
   - تفاصيل كل محادثة
   - معلومات الجلسة والمستخدم

4. **إدارة البيانات / Data Management**
   - إضافة كليات وأقسام جديدة
   - تعديل الفرق والفصول الدراسية
   - ربط الأقسام بالكليات

## هيكل المشروع / Project Structure

```
enhanced_bot/
├── app.py                 # التطبيق الرئيسي / Main application
├── init_db.py            # سكريبت تهيئة قاعدة البيانات / Database initialization
├── requirements.txt       # متطلبات Python / Python dependencies
├── .env                  # متغيرات البيئة / Environment variables
├── database/             # قاعدة البيانات / Database
│   └── educational_bot.db
├── uploads/              # الملفات المرفوعة / Uploaded files
│   ├── books/           # كتب المديرين / Admin books
│   └── chat_files/      # ملفات المحادثة / Chat files
├── utils/               # الأدوات المساعدة / Utilities
│   ├── __init__.py
│   ├── database_init.py  # تهيئة قاعدة البيانات / Database setup
│   └── file_processor.py # معالجة الملفات / File processing
├── static/              # الملفات الثابتة / Static files
│   ├── css/
│   │   └── style.css    # أنماط CSS / Styling
│   └── js/
│       └── app.js       # JavaScript للواجهة / Frontend JS
└── templates/           # قوالب HTML / HTML templates
    └── index.html       # الصفحة الرئيسية / Main page
```

## قاعدة البيانات / Database Schema

### الجداول الجديدة / New Tables

- **faculties**: الكليات
- **faculty_departments**: ربط الكليات بالأقسام
- **books**: الكتب والمواد التعليمية
- **book_departments**: ربط الكتب بالأقسام
- **conversation_sessions**: جلسات المحادثة
- **chat_files**: ملفات المحادثة المرفوعة

### الجداول المحسنة / Enhanced Tables

- **conversations**: محادثات محسنة مع معلومات إضافية
- **departments**: أقسام مع دعم متعدد اللغات
- **grades**: فرق دراسية محسنة
- **semesters**: فصول دراسية محسنة

## API Endpoints

### Public Endpoints
- `GET /api/faculties` - Get all faculties
- `GET /api/faculties/{id}/departments` - Get faculty departments
- `GET /api/grades` - Get all grades
- `GET /api/semesters` - Get all semesters
- `POST /api/init-session` - Initialize chat session
- `POST /api/chat` - Send chat message
- `POST /api/upload-chat-file` - Upload file in chat

### Admin Endpoints (Require Authentication)
- `POST /api/admin/login` - Admin login
- `POST /api/admin/logout` - Admin logout
- `POST /api/admin/upload-book` - Upload educational book
- `GET /api/admin/conversations` - Get conversation history
- `GET /api/admin/conversations/{session_id}` - Get session messages

## الميزات التقنية / Technical Features

### معالجة الملفات / File Processing
- **PDF**: استخراج النص باستخدام pdfplumber و PyPDF2
- **Word**: معالجة ملفات .docx و .doc
- **Images**: ضغط وتحويل إلى base64 للعرض
- **Text**: دعم عدة ترميزات نصية

### الأمان / Security
- حماية ملفات الرفع
- تسجيل محاولات تسجيل الدخول
- جلسات آمنة للمديرين

### الأداء / Performance
- معالجة الملفات في الخلفية
- فهرسة قاعدة البيانات للبحث السريع
- ضغط الصور تلقائياً

## الاستكشاف والإصلاح / Troubleshooting

### مشاكل شائعة / Common Issues

1. **خطأ في معالجة PDF**
   - تأكد من تثبيت pdfplumber و PyPDF2
   - بعض ملفات PDF قد تكون محمية أو مشفرة

2. **خطأ في معالجة Word**
   - تأكد من تثبيت python-docx و docx2txt
   - ملفات .doc القديمة قد تحتاج معالجة خاصة

3. **خطأ في قاعدة البيانات**
   - شغل `python init_db.py` لإعادة تهيئة قاعدة البيانات
   - تأكد من وجود مجلد database

4. **خطأ في Gemini API**
   - تأكد من صحة GEMINI_API_KEY في ملف .env
   - تحقق من حصة الاستخدام

## التطوير المستقبلي / Future Development

### ميزات مقترحة / Suggested Features
- دعم المزيد من أنواع الملفات (PowerPoint, Excel)
- نظام إشعارات في الوقت الفعلي
- تحليلات استخدام متقدمة
- دعم تعدد اللغات الكامل
- API للتكامل مع أنظمة أخرى

### تحسينات تقنية / Technical Improvements
- نظام cache للاستعلامات
- معالجة أفضل للملفات الكبيرة
- نظام نسخ احتياطي تلقائي
- مراقبة الأداء

## الترخيص / License

هذا المشروع مفتوح المصدر ومتاح للاستخدام والتطوير.

This project is open source and available for use and development.

## المساهمة / Contributing

نرحب بالمساهمات لتحسين البوت. يرجى:
1. عمل Fork للمشروع
2. إنشاء فرع جديد للميزة
3. إجراء التغييرات المطلوبة
4. إرسال Pull Request

We welcome contributions to improve the bot. Please:
1. Fork the project
2. Create a feature branch
3. Make your changes
4. Submit a Pull Request

---

**تم تطوير هذا البوت المحسن بواسطة الذكاء الاصطناعي**
**Enhanced Bot developed with AI assistance**
