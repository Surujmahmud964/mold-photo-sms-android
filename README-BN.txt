MOLD PHOTO SMS - ANDROID APK SOURCE

এই ZIP-এ আপডেট করা OCR-সহ HTML এবং GitHub Actions workflow আছে।

যা ঠিক করা হয়েছে:
1) Mold name আর আগের ভুল fixed নাম হিসেবে থাকবে না; ছবির Mold অংশ থেকে নাম পড়ার চেষ্টা করবে।
2) SCT/5CT OCR variation এবং newline থাকলেও Cycle time ধরার চেষ্টা করবে।
3) OCR না পেলে ভুল নাম বসাবে না; ঘরটি খালি থাকবে।

APK বানাতে:
1. ZIP Extract করুন।
2. GitHub-এ mold-photo-sms-android নামে repository তৈরি করুন।
3. Extract করা সব ফাইল upload করুন; .github ফোল্ডারসহ।
4. Commit changes দিন। Actions tab-এ Build Mold Photo SMS APK run হবে।
5. সফল হলে Artifacts থেকে Mold-Photo-SMS-APK download করুন।

নোট: এটি debug APK। OCR প্রথমবার চালাতে internet connection প্রয়োজন।
