# خطة تطبيق متابعة دخل العامل (Worker Income Tracker)

## نظرة عامة
تطبيق ويب لمتابعة دخل العامل (يومي/أسبوعي/شهري/سنوي) مع توزيع تلقائي للمصروفات، الديون، والتحويش حسب نظام أولويات قابل للتعديل. كل شهر = 28 يوم (4 أسابيع).

---

## Phase 1: Dashboard UI & Basic Layout ✅
**الهدف:** بناء الواجهة الأساسية مع Dashboard والتنقل

- [x] إنشاء layout رئيسي (header، sidebar، main content area)
- [x] بناء Dashboard مع cards للإحصائيات الرئيسية (Surplus، Required Today، Savings، Debts)
- [x] إضافة navigation sidebar للانتقال بين الصفحات (Dashboard، Items، Reports، Settings)
- [x] تطبيق dark mode support مع نظام themes
- [x] إضافة RTL support للغة العربية وتجهيز multilingual structure

---

## Phase 2: Data Models & Core State Management ✅
**الهدف:** بناء نماذج البيانات ونظام الـ State الأساسي

- [x] إنشاء data models (User، Settings، Item، Surplus) كـ Reflex State classes
- [x] تطبيق local storage persistence باستخدام browser localStorage
- [x] بناء calculation engine للتقسيم اليومي/أسبوعي/شهري/سنوي
- [x] تطبيق rounding rules (تقريب > 100 لأعلى عشرات، <= 100 عادي)
- [x] إنشاء helper functions للـ date calculations (28-day month logic)

---

## Phase 3: Items Management & Priority System ✅
**الهدف:** إدارة البنود (مصروفات، ديون، تحويش) مع نظام الأولويات

- [x] بناء Items List page مع filtering (expenses، debts، savings، past_due)
- [x] إنشاء Add/Edit Item form مع validation (5-2000 حرف للملاحظات)
- [x] تطبيق drag & drop لترتيب الأولويات (أو up/down arrows كبديل)
- [x] إضافة search functionality للبحث في العناوين والملاحظات
- [x] Real-time updates: أي تغيير في البنود ينعكس فوراً على Dashboard

---

## Phase 4: Daily Income Distribution & Notifications ✅
**الهدف:** نظام إدخال الدخل اليومي والتوزيع التلقائي

- [x] بناء Quick Input screen لإدخال صافي الدخل اليومي
- [x] تطبيق distribution algorithm (FIFO، الأولويات، مع معاينة قبل التأكيد)
- [x] معالجة حالات: دخل أقل من المطلوب، استخدام الفائض، تقسيم على باقي الشهر
- [x] إضافة Surplus management (withdraw، add، history)
- [x] تطبيق daily reminder simulation (browser notification API + localStorage للـ scheduled time)

---

## Phase 5: Onboarding, Settings, Reports & Export ✅
**الهدف:** إكمال الميزات المتقدمة والتقارير

- [x] بناء Onboarding flow (3 slides، worker type selection، reminder time)
- [x] Settings page (language، dark mode، rounding rules، priorities، reminder time)
- [x] Reports page (monthly breakdown: expenses، debts، savings، surplus)
- [x] Export/Import functionality (JSON format) للـ backup واستعادة البيانات
- [x] Help/Documentation page مع FAQs وشرح للميزات

---

## Phase 6: Backend Error Fixes ✅
**الهدف:** إصلاح جميع الأخطاء في الباك إند

- [x] إصلاح استخدام .to_string() على float/int state vars
- [x] إضافة computed vars للتنسيق (formatted_deficit، formatted_remaining، formatted_surplus_amount)
- [x] إضافة formatted_required_today، formatted_savings_balance، formatted_debts_remaining
- [x] التأكد من type handling صحيح في جميع state methods
- [x] إصلاح استخدام dictionary items في foreach loops (إزالة .to_string() غير الضرورية)
- [x] اختبار شامل لجميع event handlers (CRUD، Distribution، Surplus management)
- [x] التحقق من عمل جميع الصفحات بدون أخطاء
- [x] تحديث جميع UI components لاستخدام formatted vars

---

## Phase 7: Advanced Features & Error Handling
**الهدف:** إضافة ميزات متقدمة وإصلاح جميع المشاكل

- [ ] إضافة due_date للديون وحساب المبلغ المطلوب بناءً على الوقت المتبقي
- [ ] تحديث calculations.py لإضافة calculate_daily_by_due_date()
- [ ] تحديث item dialog لإضافة date picker للديون
- [ ] إضافة nested exception handling في جميع state methods
- [ ] إضافة try-catch شاملة في جميع event handlers
- [ ] إضافة error logging مع logging.exception()
- [ ] عرض toast messages واضحة للمستخدم عند حدوث أخطاء
- [ ] إزالة dummy data - البدء ببيانات فارغة
- [ ] تحسين live updates - جميع التغييرات تنعكس فوراً

---

## Phase 8: UI Verification & Testing
**الهدف:** التحقق من جميع الشاشات وإصلاح أي مشاكل في الواجهة

- [ ] اختبار صفحة الـ Dashboard (عرض الإحصائيات والبيانات)
- [ ] اختبار صفحة الـ Onboarding (3 slides مع التنقل والحفظ)
- [ ] اختبار صفحة الـ Items (القائمة، البحث، الفلترة، drag & drop)
- [ ] اختبار إضافة بند جديد مع due_date
- [ ] اختبار صفحة الـ Income (إدخال الدخل اليومي والتوزيع)
- [ ] اختبار صفحة الـ Surplus (الفائض والسحب والإضافة)
- [ ] اختبار صفحة الـ Settings (جميع الخيارات تعمل بشكل صحيح)
- [ ] اختبار Export/Import للبيانات
- [ ] اختبار صفحة الـ Reports (عرض البيانات والرسوم البيانية)
- [ ] اختبار معالجة الأخطاء في جميع الصفحات

---

## ملاحظات تقنية
- **Storage:** Browser localStorage/IndexedDB (offline-first)
- **Localization:** Arabic (primary) + English support
- **Theme:** Dark/Light mode with system preference detection
- **Responsive:** Mobile-first design
- **Notifications:** Browser Notification API (يتطلب permission من المستخدم)
- **Backend Status:** ✅ All modules, states, and pages working correctly
- **Type Safety:** ✅ All formatted vars return strings, all numeric vars return correct types
- **Dictionary Access:** ✅ Dictionary values in foreach loops accessed directly without .to_string()
