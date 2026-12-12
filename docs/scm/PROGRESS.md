# EduTrack — Progress SCM dan Handoff Automasi

Snapshot disahkan pada **12 Disember 2026**, waktu Malaysia. Semak keadaan GitHub terkini sebelum melaksanakan kerja daripada snapshot ini. Syarat penilaian berpandukan PDF DEQ3093 Group Assignment 1. [Repositori](https://github.com/Alantan97/edutrack-scm) · [Project #4](https://github.com/users/Alantan97/projects/4)

## Progress yang disahkan

| Rekod | Status dan bukti |
| --- | --- |
| EDU-SRS-001 | Issue #9 assigned kepada Mijique. Field Ci ID diisi, path PDF dan commit `ce2f36e` direkodkan, dan PR #7 merujuk kepada Issue #9. SRS berstatus `In Review` dengan sasaran `v1.0.0-req`. [Issue #9](https://github.com/Alantan97/edutrack-scm/issues/9) · [PR #7](https://github.com/Alantan97/edutrack-scm/pull/7) |
| CI Izzati | Lima draft items assigned kepada IzzatiRajmi. EDU-DES-001 Architecture Diagram dan EDU-DES-004 SDD berstatus `In Review`. EDU-DES-002 ERD, EDU-DES-003 UML Use Case Diagram dan EDU-DB-001 Database Schema berstatus `Backlog`. [Team Workload](https://github.com/users/Alantan97/projects/4/views/6) · [CI & Baselines](https://github.com/users/Alantan97/projects/4/views/3) |
| Artifak teammate | Lima PR terbuka menuju `develop`. Gunakan PR ini untuk mengesan kerja yang sudah dihantar. [Login #4](https://github.com/Alantan97/edutrack-scm/pull/4) · [Portfolio #5](https://github.com/Alantan97/edutrack-scm/pull/5) · [Test Cases #6](https://github.com/Alantan97/edutrack-scm/pull/6) · [SRS #7](https://github.com/Alantan97/edutrack-scm/pull/7) · [SDD #8](https://github.com/Alantan97/edutrack-scm/pull/8) |
| CI Register | 13 entri. Padankan path, status, PR dan baseline dengan artifak sebenar. Selaraskan requirement IDs antara SRS, System Overview, code dan test cases. [CI Register](CI_Register.md) · [System Overview](../requirements/EduTrack_System_Overview.md) |
| Baseline, CR dan pipeline | Semakan menunjukkan 0 Git tags, 0 CR Issues, 0 GitHub Actions workflows dan 0 runs. Automasi terbina dalam GitHub Projects sudah dikonfigurasi. [Tags](https://github.com/Alantan97/edutrack-scm/tags) · [Issues](https://github.com/Alantan97/edutrack-scm/issues) · [Actions](https://github.com/Alantan97/edutrack-scm/actions) |

## Pelan automasi mengikut urutan

1. **Reconcile inventori.** Padankan CI dan CR ID dengan fail, commit SHA, Issue, PR dan Project item. Jalankan dry-run untuk menunjukkan rekod pendua, kerja tertunggak dan perubahan yang dicadangkan.
2. **Integrasi dan baseline.** Gunakan PR sedia ada untuk review dan integrasi ke Controlled Library. Sahkan peraturan tiga tier. Sediakan GitHub Actions untuk menjalankan lint dan ujian pada PR serta merekodkan commit SHA, keputusan dan execution logs. Sediakan manifest CI dan tag `v1.0.0-req`, `v1.0.0-des` dan `v1.0.0-prod` selepas review dan kelulusan.
3. **Change control.** Selepas Product Baseline dibekukan, rekod empat CR rasmi. Dokumentasikan Cost, Time, Risk dan Functionality. Rekod keputusan PM/CCB, PR pelaksanaan, bukti resolusi merge conflict dan keputusan ujian. Kekalkan rekod `CR-004` jika ditolak atau ditangguh.
4. **CSA dan serahan.** Jana draf CSA Report `v1.1.0` dan matrix Requirement → Design → Code → Test → CR daripada bukti GitHub. Susun pautan commit, review dan run bersama screenshot sebenar. Lengkapkan reflection dan laporan akhir berpandukan rubrik dan sumbangan individu.

Kelulusan PM/CCB, peer review, pengesahan QA dan keputusan release perlu direkodkan oleh ahli yang bertanggungjawab. Tindakan tulis Codex tertakluk kepada skop batch yang Amirul luluskan.

## Prompt untuk ChatGPT yang sudah membaca PDF dan README

Salin blok ini ke chat yang mempunyai dokumen sumber. Paste jawapan lengkapnya kepada Codex.

~~~text
Berdasarkan PDF penuh DEQ3093 Group Assignment 1, README GitHub dan bahan lain yang sudah saya berikan, hasilkan SATU dokumen Markdown bertajuk “EduTrack — Handoff Pelaksanaan untuk Codex”. Saya akan paste keseluruhan jawapan anda kepada Codex.

Konteks
- Repositori: Alantan97/edutrack-scm
- Workspace: checkout tempatan edutrack-scm yang dibuka dalam Codex.
- Project rasmi: EduTrack - SCM Management
- Owner: Alantan97
- Project number: 4
- Project ID: PVT_kwHOBkawdc4Bvklg
- Akaun GitHub CLI: Mijique
- Ahli: Amirul (@Mijique) PM, Alan (@Alantan97) Configuration Manager,
  Feez (@feezhafiz) Lead Developer, Atiqah (@atiqahisa203) QA Lead,
  dan Izzati (@IzzatiRajmi) System / Security Architect.
- Project #1 dan #2 milik Mijique di luar skop.
- Teammate sudah push tugasan. Sahkan live GitHub sebelum menilai
  artifak mana sudah dihantar atau masih tertunggak.

Susun jawapan seperti berikut.

1. Keperluan rasmi tugasan
   Senaraikan syarat dan deliverable Part A, B, C, D serta PLO6,
   termasuk minimum CI, baseline, senario CR, bukti, rubrik, format
   laporan dan tarikh serahan. Rujuk halaman atau seksyen PDF jika ada.
   Bezakan kehendak PDF daripada amalan dalam README.

2. Inventori yang diketahui
   Jadualkan CI ID, nama, owner, path sebenar atau dirancang, target
   version dan pautan Issue, PR, branch atau SHA yang disokong bukti.
   Catat percanggahan sumber, termasuk perbezaan requirement IDs.
   Tulis “PERLU DISAHKAN DI GITHUB” untuk maklumat yang mungkin berubah
   dan “TIDAK DINYATAKAN” jika bahan tidak menyebutnya.

3. Pelaksanaan mengikut dependency
   Nyatakan tindakan, owner, output, acceptance criteria dan bukti
   setiap fasa. Liputi CI Register, tiga tier library, tiga baseline
   rasmi, empat CR, impact analysis, keputusan PM/CCB, PR, resolusi
   merge conflict, CI/CD dengan execution logs, lifecycle CSA,
   CSA Report v1.1.0, matrix Requirement → Design → Code → Test → CR,
   sumbangan individu, reflection dan serahan akhir. Susun simulasi
   CR selepas Product Baseline dibekukan.

4. Automasi dan skop kelulusan
   Bezakan kerja Codex, GitHub Actions dan keputusan manusia.
   Cadangkan batch perubahan untuk kelulusan Amirul. Padankan
   kerja teammate dengan rekod sedia ada dan elakkan pendua.
   Jangan reka approval, keputusan ujian, screenshot atau sumbangan.

5. Arahan pertama kepada Codex
   Akhiri dengan arahan ini.
   “Mulakan sekarang dengan audit baca sahaja pada repositori tempatan
   dan GitHub, kemudian jalankan dry-run. Padankan kerja teammate
   dengan CI, Issues, PR dan Project #4. Beri saya senarai perubahan
   batch pertama untuk kelulusan. Buat perubahan tulis hanya untuk
   skop yang saya luluskan.”

Tulis dalam Bahasa Melayu dengan English technical terminology.
Beri satu jawapan yang boleh terus dipaste. Kecualikan credential
dan maklumat peribadi yang tidak diperlukan untuk pelaksanaan.
~~~
