MOLD PHOTO SMS - ANDROID APK SOURCE

এই ZIP-এ আপনার Mold Photo SMS HTML অ্যাপ এবং GitHub Actions দিয়ে বিনামূল্যে Android APK build করার workflow আছে।

Package name: com.suruj.moldphotosms
App name: Mold Photo SMS

পরবর্তী কাজ:
1) GitHub-এ New repository তৈরি করুন (নাম: mold-photo-sms-android)। Public বা Private যেকোনোটি হতে পারে।
2) এই ZIP extract করে সব ফাইল repository-তে upload করুন। .github ফোল্ডারটিও upload করতে হবে।
3) Commit changes করুন।
4) Repository-এর Actions tab খুলুন। Build Mold Photo SMS APK workflow নির্বাচন করে Run workflow চাপুন।
5) কাজ শেষ হলে workflow run-এর Artifacts থেকে Mold-Photo-SMS-APK download করুন। ZIP-এর ভিতরে app-debug.apk পাবেন।

গুরুত্বপূর্ণ:
- এটি প্রথম Android debug APK। Play Store-এ প্রকাশের signed release APK নয়।
- HTML-এ OCR engine প্রথমবার internet থেকে Tesseract.js CDN দিয়ে load হয়, তাই OCR ব্যবহারে internet লাগবে।
- Android-এ camera/gallery আচরণ ফোনে পরীক্ষা করতে হবে। বর্তমান HTML মূলত Gallery file picker ব্যবহার করে; সরাসরি camera launch যোগ করা হয়নি।
- এই পদ্ধতিতে Builder watermark যোগ করা হয় না।
