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


ICON UPDATE:
- The supplied PRAN-RFL Mold Photo SMS artwork is stored at assets/icon.png.
- GitHub Actions automatically generates Android launcher icons in all densities.
- Package ID remains com.suruj.moldphotosms.
- Version code is increased using the GitHub Actions run number.
IMPORTANT SIGNING NOTE:
- The workflow currently builds a debug APK. GitHub-hosted runners are temporary, so
  their automatically generated debug signing key can change between runs. To update
  an already-installed APK without uninstalling, configure one persistent signing
  keystore in GitHub Actions Secrets and use that same keystore for every build.
- The APK previously built by a different temporary runner may not be updateable
  with a new runner's debug key. Do not uninstall the existing app if it contains
  important local data until that signing issue is resolved/backed up.
