files = {
    "درس الرياضيات.txt": "سليم",
    "بحث.txt": "سليم",
    "ملاحظات.txt": "سليم"
}

print("خطوة الدخول:")
first = next(iter(files))
files[first] = "مصاب في المحاكاة"
print(first, "←", files[first])

print("\nخطوة الانتشار داخل الذاكرة فقط:")
for name in files:
    if name != first:
        files[name] = "انتشرت إليه المحاكاة"
        print(name, "←", files[name])

print("\nخطوة الكشف والعزل:")
for name in files:
    files[name] = "معزول بأمان"
    print(name, "←", files[name])

print("\nانتهت المحاكاة دون مساس بأي ملف حقيقي")
