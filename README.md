# Job Hunt: সাইট বসানোর গাইড (নতুন করে শুরু করলে)

## ফোল্ডারে কী আছে
- **১৭টি `.html` পেজ**, `site.js` (সবার সাধারণ কোড), `ads.txt`, `robots.txt`, `sitemap.xml`।
- `fetch_jobs.py` + `jobs.json` + `.github/workflows/update-jobs.yml`: প্রতি ঘণ্টায় নতুন কাজ আনার বট।
- `logo.png`: একটি সাময়িক লোগো। নিজের লোগো থাকলে একই নাম `logo.png` দিয়ে আপলোড করলে বদলে যাবে।

## ধাপ ১: রিপোজিটরি
১. GitHub-এ **New repository** চাপুন।
২. নাম দিন হুবহু `mahadiahmednbj-code.github.io` (আপনার ইউজারনেম + `.github.io`), **Public** রাখুন।

## ধাপ ২: ফাইল বসান
১. **uploading an existing file** (বা Add file → Upload files) চাপুন।
২. ZIP খুলে ভেতরের **সব ফাইল ও `.github` ফোল্ডারসহ** টেনে এনে ফেলুন। আপলোড শেষ হলে নিচে **Commit changes** চাপুন।
৩. **`.github` ফোল্ডার না গেলে:** **Add file → Create new file** চাপুন, নামের ঘরে লিখুন `.github/workflows/update-jobs.yml` এবং `update-jobs.yml` ফাইলের লেখা পেস্ট করে Commit করুন।

## ধাপ ৩: সাইট চালু করুন
**Settings → Pages → Build and deployment**-এ Source: **Deploy from a branch**, Branch: **main**, Folder: **/ (root)** → **Save**। ১-২ মিনিট পর `https://mahadiahmednbj-code.github.io/` খুলবে।

## ধাপ ৪: কাজের বট চালান
**Actions → Update jobs → Run workflow**। সবুজ টিক এলে সাইটে কাজ আসবে (প্রথমবার ১ মিনিটের মতো লাগে)। এরপর প্রতি ঘণ্টায় নিজে চলবে। Actions বন্ধ থাকলে "Enable" চাপুন।

## ধাপ ৫ (ঐচ্ছিক): Jooble-র বাড়তি কাজ
Jooble-র চাবি থাকলে **Settings → Secrets and variables → Actions → New repository secret** চেপে নাম `JOOBLE_KEY`, মানে চাবিটি বসান।

## আগে থেকে বসানো আছে
- AdSense আইডি `ca-pub-9174323744315389` (সব পেজে ও `ads.txt`-এ)।
- Google Tag Manager `GTM-52PQ3PJJ` ও Analytics `G-C3DKZ3LE7S`।
- যোগাযোগের ইমেইল `site.js`-এর শুরুতে `CONTACT` লাইনে।
- ম্যানুয়াল বিজ্ঞাপন ইউনিট বন্ধ। AdSense-এ ইউনিট বানিয়ে নম্বরগুলো `site.js`-এর `SLOTS` লাইনে বসালে চালু হবে।

## সাইটের ঠিকানা বদলালে
সব জায়গায় `mahadiahmednbj-code.github.io` খুঁজে নতুন ঠিকানা বসাতে হবে (`site.js`, `sitemap.xml`, `robots.txt` ও পেজগুলোতে)। সাহায্য লাগলে আমাকে বলুন।

## সমস্যা হলে
Actions-এর লাল ক্রসের লেখা অথবা পেজের স্ক্রিনশট পাঠান।
