# EduTrack — Progress SCM dan Handoff Automasi

Snapshot disahkan pada **13 Disember 2026**, waktu Malaysia. Semak keadaan GitHub terkini sebelum melaksanakan kerja daripada snapshot ini. Syarat penilaian berpandukan PDF DEQ3093 Group Assignment 1. [Repositori](https://github.com/Alantan97/edutrack-scm) · [Project #4](https://github.com/users/Alantan97/projects/4)

## Progress yang disahkan

Project #4 mempunyai **23 repository Issues aktif dan 0 draft items**. Lima draf Izzati ditukar pada item Project sedia ada kepada [Issues #11–#15](https://github.com/Alantan97/edutrack-scm/issues?q=is%3Aissue+assignee%3AIzzatiRajmi). Sebanyak 17 Issues tambahan melengkapkan penjejakan kerja pasukan. Status semasa ialah **6 In Review**, **2 Ready** dan **15 Backlog**. [Master Board](https://github.com/users/Alantan97/projects/4/views/1)

| View | Kandungan semasa |
| --- | --- |
| [Master Board](https://github.com/users/Alantan97/projects/4/views/1) | 23 Issues dengan status kerja untuk semakan PM. |
| [CI & Baselines](https://github.com/users/Alantan97/projects/4/views/3) | 13 Configuration Items dan 3 tugasan baseline. [Requirement #23](https://github.com/Alantan97/edutrack-scm/issues/23) · [Design #24](https://github.com/Alantan97/edutrack-scm/issues/24) · [Product #25](https://github.com/Alantan97/edutrack-scm/issues/25) |
| [CR Tracker](https://github.com/users/Alantan97/projects/4/views/4) dan [CSA Register](https://github.com/users/Alantan97/projects/4/views/5) | Empat Issues persediaan berstatus `Backlog`. Formal submission, CR lifecycle dan keputusan PM/CCB hanya direkod selepas Product Baseline dibekukan. [CR-001](https://github.com/Alantan97/edutrack-scm/issues/26) · [CR-002](https://github.com/Alantan97/edutrack-scm/issues/27) · [CR-003](https://github.com/Alantan97/edutrack-scm/issues/28) · [CR-004](https://github.com/Alantan97/edutrack-scm/issues/29) |
| [Team Workload](https://github.com/users/Alantan97/projects/4/views/6) | Amirul 3, Alan 7, Feez 4, Atiqah 3 dan Izzati 6. |

### Bukti kerja dan readiness

| Rekod | Status dan bukti |
| --- | --- |
| SRS | `EDU-SRS-001` kekal `In Review`. PDF sudah di-commit pada branch `srs` di `ce2f36e`; integrasi menunggu review dan kelulusan. [Issue #9](https://github.com/Alantan97/edutrack-scm/issues/9) · [PR #7](https://github.com/Alantan97/edutrack-scm/pull/7) |
| Design dan schema | Architecture dan SDD berstatus `In Review` dengan bukti PDF SDD dalam PR #8. ERD, UML Use Case Diagram dan Database Schema berstatus `Backlog` sementara artifak design dan schema disahkan. [Architecture #11](https://github.com/Alantan97/edutrack-scm/issues/11) · [ERD #12](https://github.com/Alantan97/edutrack-scm/issues/12) · [Use Case #13](https://github.com/Alantan97/edutrack-scm/issues/13) · [SDD #14](https://github.com/Alantan97/edutrack-scm/issues/14) · [Schema #15](https://github.com/Alantan97/edutrack-scm/issues/15) · [PR #8](https://github.com/Alantan97/edutrack-scm/pull/8) |
| Source dan QA | Login, portfolio dan dokumen test cases berstatus `In Review`. Setiap Issue memautkan PR dan commit yang diserahkan. Keputusan QA dalam PDF masih memerlukan build SHA dan execution logs untuk disahkan. [Login #16](https://github.com/Alantan97/edutrack-scm/issues/16) · [Portfolio #17](https://github.com/Alantan97/edutrack-scm/issues/17) · [Test Cases #19](https://github.com/Alantan97/edutrack-scm/issues/19) |
| Configuration dan readiness produk | Config berada pada `main` dan `develop`. Automated login tests, pipeline dan Release Notes mempunyai Issues penjejakan. Semakan mengesahkan **0 Git tags**, **0 GitHub Actions workflows** dan **0 runs**. [Config #18](https://github.com/Alantan97/edutrack-scm/issues/18) · [Login Tests #20](https://github.com/Alantan97/edutrack-scm/issues/20) · [Pipeline #21](https://github.com/Alantan97/edutrack-scm/issues/21) · [Release Notes #22](https://github.com/Alantan97/edutrack-scm/issues/22) · [Actions](https://github.com/Alantan97/edutrack-scm/actions) |
| Pentadbiran dan serahan | Tracking Issues tersedia untuk pengesahan branch protection, CSA Report dan traceability matrix, serta reflection dan bukti serahan. [Branch protection #30](https://github.com/Alantan97/edutrack-scm/issues/30) · [CSA #31](https://github.com/Alantan97/edutrack-scm/issues/31) · [Serahan #32](https://github.com/Alantan97/edutrack-scm/issues/32) |

Status kerja direkodkan dalam Issues dan Project #4. Pemilik setiap Issue mengemas kini status dan menambah pautan bukti apabila artifak, review atau keputusan sebenar tersedia. CI Register kekal sebagai rujukan ID, path dan versi yang perlu diselaraskan dengan bukti GitHub. [Issues](https://github.com/Alantan97/edutrack-scm/issues) · [CI Register](CI_Register.md)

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
