# DaneshYar | دستیار آموزشی دانشگاه

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Vazirmatn&size=30&duration=3000&pause=900&color=8B5CF6&center=true&vCenter=true&width=800&height=70&lines=DaneshYar+%7C+University+Assistant;Smart+Academic+Scheduling;Automated+Class+Timetables;Plan+Smarter.+Schedule+Better." alt="DaneshYar animated title" />
</p>

<p align="center">
  سامانه هوشمند مدیریت آموزشی و برنامه‌ریزی کلاس‌های دانشگاه
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/pywebview-Desktop-6C63FF?style=for-the-badge" alt="pywebview" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/Excel-Import%20%2F%20Export-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white" alt="Excel" />
</p>

---

## درباره پروژه

**دستیار (DaneshYar)** یک نرم‌افزار دسکتاپ برای مدیریت فرآیندهای آموزشی دانشگاه و تولید خودکار برنامه هفتگی کلاس‌هاست.

این سامانه با استفاده از موتور زمان‌بندی هوشمند، محدودیت‌های استادان، اتاق‌ها و ظرفیت کلاس‌ها را در نظر می‌گیرد تا فرآیند پیچیده چیدمان کلاس‌ها ساده‌تر و دقیق‌تر انجام شود.

هدف پروژه، ایجاد یک محیط یکپارچه برای مدیریت اطلاعات آموزشی، اعتبارسنجی تعارض‌ها و تولید برنامه‌های کلاسی است.

## امکانات

<table>
  <tr>
    <td width="50%">
      <h3>📊 داشبورد مدیریتی</h3>
      نمایش آمار و دسترسی سریع به بخش‌های مختلف سامانه.
    </td>
    <td width="50%">
      <h3>🎓 مدیریت رشته‌ها و دروس</h3>
      ثبت و مدیریت رشته‌ها، دروس، واحدها و پیش‌نیازها.
    </td>
  </tr>
  <tr>
    <td>
      <h3>👨‍🏫 مدیریت استادان</h3>
      ثبت اطلاعات استادان، تخصص‌ها و محدودیت‌های زمانی.
    </td>
    <td>
      <h3>🏢 مدیریت فضاهای آموزشی</h3>
      مدیریت دانشکده‌ها، ساختمان‌ها، اتاق‌ها و ظرفیت‌ها.
    </td>
  </tr>
  <tr>
    <td>
      <h3>⚙️ برنامه‌ریزی خودکار</h3>
      تولید چیدمان کلاس‌ها با توجه به محدودیت‌های آموزشی و مکانی.
    </td>
    <td>
      <h3>🔍 اعتبارسنجی تعارض‌ها</h3>
      بررسی تعارض‌های زمانی و مکانی در برنامه کلاس‌ها.
    </td>
  </tr>
  <tr>
    <td>
      <h3>📁 ورود و خروجی Excel</h3>
      دریافت اطلاعات آموزشی از فایل اکسل و خروجی گرفتن از نتایج.
    </td>
    <td>
      <h3>🧩 معماری ماژولار</h3>
      موتور زمان‌بندی، اعتبارسنج و مدل‌های داده مستقل و قابل توسعه.
    </td>
  </tr>
</table>

## موتور زمان‌بندی

هسته اصلی دستیار، موتور برنامه‌ریزی آموزشی است که برای تولید چیدمان کلاس‌ها طراحی شده است.

این موتور با در نظر گرفتن محدودیت‌های مختلف، فرآیند تخصیص کلاس‌ها را انجام می‌دهد و در کنار اعتبارسنج، به بررسی سازگاری برنامه تولیدشده کمک می‌کند.

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Vazirmatn&size=20&pause=1200&color=2EA44F&center=true&vCenter=true&width=650&height=45&lines=Courses+%E2%86%92+Constraints+%E2%86%92+Scheduler;Scheduler+%E2%86%92+Timetable+%E2%86%92+Validation" alt="Scheduling workflow" />
</p>

## معماری فنی

ساختار پروژه به‌صورت لایه‌ای و ماژولار طراحی شده است.

| بخش | مسئولیت |
|---|---|
| رابط کاربری | HTML, CSS, JavaScript در محیط pywebview |
| API | ارتباط میان رابط کاربری و منطق برنامه |
| Scheduler Engine | تولید و بهینه‌سازی چیدمان کلاس‌ها |
| Validator | بررسی محدودیت‌ها و تشخیص تعارض‌ها |
| Models | مدل‌سازی داده‌های آموزشی |
| Database | ذخیره‌سازی اطلاعات با SQLite |
| Excel | ورود و خروجی داده‌های آموزشی |

این جداسازی باعث می‌شود موتور زمان‌بندی و اعتبارسنج به‌صورت مستقل توسعه و آزمایش شوند و تغییرات الگوریتمی با کمترین وابستگی به سایر بخش‌ها انجام شود.

## تکنولوژی‌ها

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,html,css,js,sqlite" alt="Technology stack" />
</p>

- Python
- pywebview
- SQLite
- openpyxl
- HTML5
- CSS3
- JavaScript
- Scheduler Engine
- Constraint Validation

## تصاویر پروژه

برای مشاهده محیط نرم‌افزار، داشبورد و جزئیات بیشتر، صفحه معرفی پروژه را ببینید:

<p align="center">
  <a href="https://soulless-warfare.github.io/Portfolio/DaneshYar.html">
    <img src="https://img.shields.io/badge/Explore-DaneshYar-8B5CF6?style=for-the-badge&logo=github" alt="Explore DaneshYar" />
  </a>
</p>

## توسعه‌دهنده

<p align="center">
  <b>مهدی مظاهری</b><br/>
  Software Developer
</p>

<p align="center">
  <a href="https://soulless-warfare.github.io/Portfolio/">
    <img src="https://img.shields.io/badge/Portfolio-Visit-8B5CF6?style=for-the-badge" alt="Portfolio" />
  </a>
  <a href="https://github.com/soulless-warfare">
    <img src="https://img.shields.io/badge/GitHub-Profile-181717?style=for-the-badge&logo=github" alt="GitHub" />
  </a>
</p>

---

<p align="center">
  <i>Smarter Scheduling. Better Academic Planning.</i>
</p>