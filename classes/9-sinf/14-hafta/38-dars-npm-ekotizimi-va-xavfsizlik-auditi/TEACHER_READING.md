# O'qituvchi uchun qo'llanma · 38-dars

**Dars:** NPM Ekotizimi, Tashqi Paketlar va Xavfsizlik Auditi
**Kohorta:** 9-sinf · **Hafta:** 14 · **Davomiyligi:** 80 daqiqa (juftlik blok)

## 1. Pedagogik maqsad
O'quvchi `package.json` (niyat), `package-lock.json` (haqiqat) va `.gitignore` (himoya) o'rtasidagi farqni tushunadi; semver va `npm audit` bilan ishlaydi.

## 2. Vaqt taqsimoti
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–08 | 1–2 | Kirish; 37-dars PWA dagi versiyasiz paketlar xatosi |
| 08–25 | 3–8 | Ishonch zanjiri, semver, `npm install` vs `npm ci`, audit darajalari |
| 25–35 | 9–11 | Ta'minot zanjiri, AI prompti, refleksiya va test |
| 35–65 | 12–13 | Arena: versiyalarni tartibga solish, lockfile, `npm audit` |
| 65–72 | juftlik | Peer review: lockfile ni o'chirib, `npm ci` xatosini ko'rsatish |
| 72–80 | demo | Audit natijalarini taqqoslash; 4+4+2 uy vazifasi |

## 3. Asosiy savollar
1. `^4.17.21` qaysi versiyalarga ruxsat beradi?
2. Nega lockfile commit qilinadi?
3. `npm install` va `npm ci` farqi nima?
4. `critical` zaiflikda nima qilamiz?

## 4. Tipik xatolar
- `latest` versiyasi — takrorlanmaydigan yig'ish.
- `node_modules` ni git ga qo'shish — yuzlab MB va xavf.
- Lockfile ni `.gitignore` ga yozish — har kompyuter boshqa versiya oladi.
- `npm audit fix --force` ni ko'r-ko'rona bajarish — major o'zgarish buzadi.

## 5. Vazifa fayllari
`prezentatsiya.html`, `varaqa.html`, `vazifa.html`.
