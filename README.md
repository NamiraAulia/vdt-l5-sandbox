# Virtual Dev Team — Level 5 Sandbox

Dummy repository for testing **Virtual-dev-team Level 5 (Autonomous Org)** safely without touching production code.

## Cara Push ke GitHub Baru

1. Buat **1 repository kosong** baru di GitHub (tanpa README/gitignore), misalnya `vdt-l5-sandbox`.
2. Jalankan perintah berikut di folder ini:

```bash
git init
git branch -M main
git add .
git commit -m "chore: initial Level 5 sandbox"
git remote add origin https://github.com/<USERNAME_GITHUB_KAMU>/vdt-l5-sandbox.git
git push -u origin main
```

3. Buka aplikasi **Virtual-dev-team**, klik **+ Project**, lalu masukkan `<USERNAME_GITHUB_KAMU>/vdt-l5-sandbox`.
4. Buat task contoh:
   - **Title:** `Fix ZeroDivisionError in app/calculator.py`
   - **Description:** `Fungsi divide(a, b) di app/calculator.py crash ZeroDivisionError saat b == 0. Tambahkan pengecekan b == 0 dengan ValueError yang jelas beserta unit test-nya.`
# vdt-l5-sandbox
