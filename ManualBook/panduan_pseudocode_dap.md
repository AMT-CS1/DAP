# Panduan Lengkap Pseudocode DAP (Deskripsi Algoritma Pseudocode)

> **Fakultas Informatika — Telkom University**  
> **Mata Kuliah:** Pengenalan Pemrograman / Algoritma & Pemrograman (AMT-CS1)  
> **Acuan Compiler:** DAP Compiler & Emulator (`dap.go`, `scanner/scanner.go`, `parser/parser.go`, `emulator/emulator.go`)

---

## Ringkasan Aturan Kritis (Referensi Cepat untuk AI & Developer)

Bagian ini merangkum aturan mutlak yang ditegakkan oleh **DAP Compiler** saat ini agar penulisan kode (baik oleh manusia maupun AI) selalu valid dan langsung lulus kompilasi:

1. **Struktur Wajib**: Setiap program **wajib** memiliki 4 bagian berurutan: `program <Nama>`, `kamus`, `algoritma`, dan `endprogram`. Bagian `kamus` wajib ada walaupun kosong.
2. **Karakter & Assignment**: Gunakan `<-` (ASCII, disarankan) atau `←` (panah Unicode yang kini didukung scanner) untuk assignment. Hindari tanda kutip lengkung `“ ”` atau simbol non-ASCII lain (`Illegal hidden character`). Gunakan `"` dan `'` standar ASCII.
3. **Indentasi Blok Ketat**: Lebar indentasi (`tab_width`) ditetapkan otomatis dari kolom pernyataan pertama di dalam `algoritma`. Setiap blok bersarang (*nested*) wajib diindentasi tepat `level * tab_width` spasi. Gunakan spasi (disarankan 4 spasi); karakter Tab dihitung kelipatan 8 spasi.
4. **Konsistensi Gaya**:
   - Jangan mencampur gaya komentar (`{ }`, `//`, `(* *)`, `/* */`) dalam satu file (compile error).
   - Jangan mencampur gaya assignment `<-` dengan `:=` dalam satu file (compile error).
   - Disarankan konsisten memakai satu gaya keyword (mis. selalu `output`, jangan campur `output` dan `tulis`).
5. **Tipe Data Primitif**: Hanya 5 tipe data yang didukung: `integer` (`int`), `real`, `character` (`char`), `boolean` (`logical`), dan `string`. Kata kunci `float` dan `bool` **tidak dikenal**.
6. **Konstanta Wajib Bertipe**: Sintaks konstanta wajib menyertakan tipe data: `constant NAMA : tipe = nilai` (atau `<-`).
7. **Operator Pembagian & Modulo**:
   - `/` selalu menghasilkan `real` (meskipun kedua operand `integer`).
   - `div` (pembagian bulat) dan `mod` (sisa bagi) **hanya** untuk `integer`. Simbol `%` **tidak didukung**.
   - `^` adalah **Bitwise XOR**, **bukan** pangkat. Operator `**` tidak didukung.
8. **Operator Perbandingan**: Gunakan `<`, `<=`, `>`, `>=`, `==`, dan `!=`. Tanda `=` tunggal adalah assignment, bukan perbandingan.
9. **Kondisi Konstan Dilarang**: Kondisi `if`, `while`, dan `repeat-until` harus bertipe `boolean` dan **tidak boleh** berupa literal/konstanta `true` atau `false` (memicu compile error `Infinite loop!`, `Loop never entered!`, dll.).
10. **Percabangan Multi-Kasus**: Mendukung **`depend on (expr) ... enddependon`** (berbasis nilai), **`depend on ... enddependon`** (berbasis kondisi boolean), maupun **`case <expr> of ... endcase`** / **`switch <expr> of ... endswitch`**. Label boleh sejajar kolom maupun menjorok 1 level, dan aksi boleh ditulis sebaris (`1 : output("Hello")`) maupun multi-baris.
11. **Perulangan `for ... step`**: Mendukung langkah kustom `for i <- awal to/downto akhir step langkah do ... endfor` (default `1` jika `step` tidak ditulis).
12. **Format Output**: Setiap perintah `output(...)` memisahkan beberapa argumen dengan **1 spasi** dan selalu diakhiri **baris baru (newline)**. Nilai `real` dicetak dengan 7 angka di belakang koma (`%.7f`).
13. **Belum Didukung**: Array penuh, fungsi/prosedur, struct/record, `break`/`continue`, operasi konkatenasi `+` pada `string` (perbandingan `==` dan `!=` pada `string` sudah didukung).

---

## Daftar Isi

- [Prakata](#prakata)
- [1. Struktur Dasar Program dan Aturan Penulisan](#1-struktur-dasar-program-dan-aturan-penulisan)
- [2. Output](#2-output)
- [3. Variabel dan Tipe Data](#3-variabel-dan-tipe-data)
- [4. Konstanta](#4-konstanta)
- [5. Komentar](#5-komentar)
- [6. Input dan Output](#6-input-dan-output)
- [7. Operator dan Ekspresi](#7-operator-dan-ekspresi)
- [8. Perulangan](#8-perulangan)
- [9. Percabangan](#9-percabangan)
- [10. Perulangan dan Percabangan](#10-perulangan-dan-percabangan)
- [Lampiran A: Ringkasan Gramatika (EBNF)](#lampiran-a-ringkasan-gramatika-ebnf)
- [Lampiran B: Tabel Lengkap Keyword dan Alias](#lampiran-b-tabel-lengkap-keyword-dan-alias)
- [Lampiran C: Keterbatasan Compiler Saat Ini](#lampiran-c-keterbatasan-compiler-saat-ini)
- [Lampiran D: Daftar Pesan Error Umum dan Solusinya](#lampiran-d-daftar-pesan-error-umum-dan-solusinya)
- [Lampiran E: Menjalankan Program DAP lewat CLI](#lampiran-e-menjalankan-program-dap-lewat-cli)

---

## Prakata

Panduan ini ditujukan bagi mahasiswa, dosen, serta sistem otomasi/AI yang menggunakan bahasa pseudocode **DAP (Deskripsi Algoritma Pseudocode)** pada mata kuliah Pengenalan Pemrograman / Algoritma & Pemrograman (AMT-CS1) di Fakultas Informatika, Telkom University.

Berbeda dengan pseudocode tradisional di atas kertas yang sifatnya sangat bebas, pseudocode DAP **dapat dikompilasi dan dieksekusi langsung** oleh DAP Compiler & Emulator (termasuk sebagai *autograder* pada LMS). Oleh karena itu, seluruh aturan sintaks, semantik, struktur blok, hingga contoh program pada panduan ini telah disesuaikan secara ketat dan diverifikasi langsung terhadap perilaku compiler DAP saat ini.

Pembahasan disusun secara bertahap mulai dari struktur dasar program, output, variabel dan tipe data, konstanta, komentar, input-output, operator, struktur kontrol perulangan dan percabangan, hingga studi kasus terpadu dan lampiran referensi teknis compiler.

---

## 1. Struktur Dasar Program dan Aturan Penulisan

### 1.1. Kerangka Program DAP

Setiap berkas sumber DAP (berakhiran `.dap`) wajib mengikuti kerangka empat bagian berikut:

```dap
program NamaProgram
kamus
    { deklarasi konstanta dan variabel }
algoritma
    { rangkaian pernyataan / instruksi }
endprogram
```

Penjelasan bagian-bagian kerangka:
- **`program NamaProgram`**: Header program yang diikuti satu identifier nama program.
- **`kamus`**: Bagian deklarasi variabel dan konstanta. Bagian ini **wajib ada** meskipun tidak ada variabel yang dideklarasikan (boleh dikosongkan atau diisi komentar seperti `{ tidak ada kamus }`).
- **`algoritma`**: Bagian utama berisi pernyataan-pernyataan yang dieksekusi secara berurutan dari atas ke bawah.
- **`endprogram`**: Penanda akhir program.

### 1.2. Aturan Penamaan (Identifier)

- Identifier (nama program, variabel, konstanta) harus diawali huruf (`A–Z`, `a–z`) atau garis bawah (`_`), dan dapat diikuti huruf, angka (`0–9`), atau garis bawah (`_`).
- Nama variabel dan konstanta bersifat **case-sensitive** (`Nilai` berbeda dengan `nilai`).
- Tidak boleh menggunakan kata kunci (*keyword*) bahasa DAP sebagai nama identifier (lihat [Lampiran B](#lampiran-b-tabel-lengkap-keyword-dan-alias)).

### 1.3. Case-Insensitivity Kata Kunci (Keyword)

Semua kata kunci DAP dikenali secara **case-insensitive** (tidak membedakan huruf besar/kecil). Misalnya `program`, `Program`, dan `PROGRAM` dianggap sama; demikian pula `kamus`/`Kamus`, `algoritma`/`Algoritma`, `endif`/`EndIf`.

Meskipun demikian, disarankan menulis seluruh kata kunci dengan **huruf kecil secara konsisten** (`program`, `kamus`, `algoritma`, `if`, `then`, `endif`, dst.) agar tidak memicu peringatan `Inconsistence keywords` dari scanner.

### 1.4. Aturan Indentasi Blok

Compiler DAP menggunakan **indentasi** untuk menentukan batas blok pernyataan pada `algoritma`, `if`, `while`, `for`, `repeat`, dan `case`:
- Pernyataan pertama di dalam `algoritma` menentukan **lebar indentasi dasar** (misalnya 4 spasi).
- Setiap blok bersarang (*level* berikutnya) **wajib** memiliki indentasi tepat sebesar `level * lebar_indentasi` (misalnya level 1 = 4 spasi, level 2 = 8 spasi, level 3 = 12 spasi).
- Kata kunci `elif`, `else`, `else if`, `endif`, `endfor`, `endwhile`, `until`, label `case`, `otherwise`, dan `endcase` harus **sejajar kolom** dengan kata kunci pembuka bloknya (`if`, `for`, `while`, `repeat`, `case`).
- **Hindari mencampur spasi dan Tab**; karakter Tab dihitung melompat ke kelipatan 8 kolom.

### 1.5. Karakter ASCII dan Konsistensi Gaya

- Gunakan karakter **ASCII standar** untuk seluruh kode sumber. Panah assignment `<-` (ASCII) sangat disarankan, meski panah Unicode `←` juga diterima oleh scanner. Simbol non-ASCII lain seperti tanda kutip lengkung `“ ”` akan ditolak compiler (`Illegal hidden character`).
- Jangan mencampur `<-` dengan `:=` dalam satu file. Penggunaan `=` pada `constant` bersamaan dengan `<-` di `algoritma` diperbolehkan tanpa peringatan.
- Gunakan satu gaya komentar saja dalam satu file (misalnya hanya `{ ... }`, jangan dicampur dengan `//`).

---

## 2. Output

Mencetak ke layar pada DAP dilakukan dengan perintah `output(...)`. Compiler juga mengenali alias `tulis`, `write`, dan `print`, serta memperbolehkan penulisan tanpa tanda kurung (mis. `output a`). Pada panduan ini, penulisan `output(...)` digunakan secara konsisten.

Karakteristik penting perintah `output(...)` di compiler DAP:
- Setiap pemanggilan `output(...)` **selalu diakhiri baris baru (newline)**.
- Jika terdapat lebih dari satu argumen yang dipisahkan koma `,`, setiap argumen **otomatis dipisahkan oleh satu spasi**.
- Bilangan bertipe `real` dicetak dalam format desimal tetap **7 angka di belakang koma** (`%.7f`).

### Program 1. Mencetak string `"Hello, World!"`

```dap
program HelloWorld
kamus
    { tidak ada kamus }
algoritma
    output("Hello, World!")
endprogram
```

**Output:**
```text
Hello, World!
```

### Program 2. Mencetak string melalui variabel

```dap
program HelloWorldVar
kamus
    a : string
algoritma
    a <- "Hello, World!"
    output(a)
endprogram
```

**Output:**
```text
Hello, World!
```

### Program 3. Mencetak bilangan bulat (`integer`)

```dap
program BilanganBulat
kamus
    { tidak ada kamus }
algoritma
    output(1)
endprogram
```

**Output:**
```text
1
```

### Program 4. Mencetak bilangan riil (`real`)

```dap
program BilanganReal
kamus
    { tidak ada kamus }
algoritma
    output(3.14)
endprogram
```

**Output:**
```text
3.1400000
```

> **Catatan:** Pada mode eksekusi CLI (`-run`), nilai bertipe `real` selalu dicetak dengan 7 digit di belakang koma (`3.1400000`).

### Program 5. Mencetak karakter (`character`)

Literal karakter diapit tanda petik tunggal `'...'`, sedangkan literal string diapit tanda petik ganda `"..."`.

```dap
program CetakKarakterLiteral
kamus
    { tidak ada kamus }
algoritma
    output('A')
endprogram
```

**Output:**
```text
A
```

### Program 6. Mencetak banyak nilai sekaligus (multi-argumen)

```dap
program MultiOutput
kamus
    n : integer
    r : real
    b : boolean
algoritma
    n <- 100
    r <- 3.14
    b <- true
    output("Total:", n, r, b)
    output("Selesai")
endprogram
```

**Output:**
```text
Total: 100 3.1400000 true
Selesai
```

---

## 3. Variabel dan Tipe Data

Variabel dideklarasikan pada bagian `kamus` dengan memisahkan nama variabel dan tipe datanya menggunakan tanda titik dua (`:`). Kata kunci opsional `var` / `variable` / `variabel` boleh ditulis di depan nama variabel, tetapi umumnya dihilangkan agar ringkas.

DAP mendukung **5 tipe data primitif**:

| Tipe Data | Alias yang Diterima | Deskripsi | Contoh Literal |
|---|---|---|---|
| `integer` | `int` | Bilangan bulat bertanda | `0`, `42`, `-15` |
| `real` | *(tidak ada)* | Bilangan desimal (floating-point 64-bit) | `3.14`, `-0.5`, `.25` |
| `character` | `char` | Satu karakter ASCII | `'A'`, `'z'`, `'9'` |
| `boolean` | `logical` | Nilai kebenaran logika | `true`, `false` (alias `benar`, `salah`) |
| `string` | *(tidak ada)* | Untaian karakter (teks) | `"Halo"`, `"John Lennon"` |

> **Peringatan:** Kata kunci `float` dan `bool` **tidak dikenali** oleh compiler DAP. Selalu gunakan `real` dan `boolean`.

Aturan penting variabel pada DAP:
- Nama variabel tidak boleh dideklarasikan dua kali pada program yang sama (`already declared`).
- Setiap variabel **wajib diberi nilai** (melalui assignment, inisialisasi di `kamus`, atau `input`) sebelum dibaca. Membaca variabel yang belum diinisialisasi akan menghasilkan error runtime `Illegal access to uninitialized variable`.

### Program 7. Variabel bertipe bilangan bulat (`integer`)

```dap
program VarInteger
kamus
    bilangan : integer
algoritma
    bilangan <- 4
    output(bilangan)
endprogram
```

**Output:**
```text
4
```

### Program 8. Variabel bertipe bilangan riil (`real`)

```dap
program VarReal
kamus
    bilangan : real
algoritma
    bilangan <- 2.5
    output(bilangan)
endprogram
```

**Output:**
```text
2.5000000
```

### Program 9. Variabel bertipe teks (`string`)

```dap
program VarString
kamus
    nama : string
algoritma
    nama <- "John Lennon"
    output(nama)
endprogram
```

**Output:**
```text
John Lennon
```

### Program 10. Variabel bertipe karakter (`char` / `character`)

```dap
program VarChar
kamus
    nilai : char
algoritma
    nilai <- 'A'
    output(nilai)
endprogram
```

**Output:**
```text
A
```

### Program 11. Variabel bertipe `boolean`

```dap
program VarBoolean
kamus
    ketemu, selesai : boolean
algoritma
    ketemu <- false
    selesai <- true
    output(ketemu)
    output(selesai)
endprogram
```

**Output:**
```text
false
true
```

### Program 12. Deklarasi beberapa variabel sekaligus

Beberapa variabel dengan tipe data yang sama dapat dideklarasikan dalam satu baris, dipisahkan dengan koma (`,`).

```dap
program BanyakVariabel
kamus
    a, b : integer
algoritma
    a <- 1
    b <- 2
    output("Nilai a =", a, "b =", b)
endprogram
```

**Output:**
```text
Nilai a = 1 b = 2
```

### Program 13. Inisialisasi variabel langsung di bagian `kamus`

Compiler DAP mendukung pemberian nilai awal (*inline initialization*) langsung pada saat deklarasi di bagian `kamus`, baik untuk satu variabel maupun beberapa variabel sekaligus dengan nilai konstan.

```dap
program InisialisasiKamus
kamus
    total : integer <- 9000
    a, b, c : integer <- 5
    flag : boolean <- true
algoritma
    output(total)
    output(a, b, c)
    output(flag)
endprogram
```

**Output:**
```text
9000
5 5 5
true
```

### Program 14. Konversi otomatis pada inisialisasi `integer` dan `real`

Saat menginisialisasi variabel `real` dengan nilai `integer`, nilai dipromosikan menjadi `real`. Sebaliknya, saat menginisialisasi variabel `integer` dengan nilai `real`, bagian desimalnya dipotong (*truncation*, bukan pembulatan).

```dap
program KonversiInisialisasi
kamus
    x : real <- 5
    y : integer <- 7.9
algoritma
    output(x)
    output(y)
endprogram
```

**Output:**
```text
5.0000000
7
```

---

## 4. Konstanta

Konstanta adalah nilai tetap yang dideklarasikan di bagian `kamus` menggunakan kata kunci `constant` (atau alias `const`, `konstan`). Pada compiler DAP, deklarasi konstanta **wajib mencantumkan tipe data secara eksplisit**:

```dap
constant NAMA : tipe <- nilai
{ atau menggunakan tanda = }
constant NAMA : tipe = nilai
```

> **Tips:** Jika di bagian `algoritma` Anda menggunakan `<-`, Anda boleh menggunakan `<-` juga pada `constant` (mis. `constant PI : real <- 3.14`) untuk menghindari peringatan *inconsistent keywords* dari scanner. Penggunaan `=` pada `constant` tetap valid dan berhasil dikompilasi.

Aturan konstanta:
- Nilai konstanta tidak dapat diubah di bagian `algoritma` (meng-assign konstanta menghasilkan error `Not a variable`).
- Literal `integer` pada konstanta bertipe `real` otomatis dipromosikan menjadi `real` (mis. `constant X : real <- 3`).
- Jika tipe nilai tidak cocok dengan tipe yang dideklarasikan (mis. `constant OK : boolean <- 5`), kompilasi akan gagal.

### Program 15. Konstanta bertipe `real`

```dap
program KonstantaReal
kamus
    constant pi : real <- 3.14
    radius : real
algoritma
    radius <- 10
    output(2 * pi * radius)
endprogram
```

**Output:**
```text
62.8000000
```

### Program 16. Konstanta bertipe `integer`

```dap
program KonstantaInteger
kamus
    constant MAXTINGGI : integer <- 170
    tinggi : integer
algoritma
    tinggi <- 165
    output(MAXTINGGI - tinggi)
endprogram
```

**Output:**
```text
5
```

### Program 17. Promosi otomatis literal `integer` ke konstanta `real`

```dap
program KonstantaPromosi
kamus
    const X : real <- 3
algoritma
    output(X)
endprogram
```

**Output:**
```text
3.0000000
```

---

## 5. Komentar

Komentar adalah teks penjelasan yang diabaikan oleh compiler. DAP mendukung 4 gaya penulisan komentar:

| Gaya Komentar | Cakupan | Contoh |
|---|---|---|
| `{ ... }` | 1 baris atau multi-baris | `{ komentar kurawal }` |
| `// ...` | Hingga akhir baris (1 baris) | `// komentar satu baris` |
| `(* ... *)` | 1 baris atau multi-baris | `(* komentar pascal *)` |
| `/* ... */` | 1 baris atau multi-baris | `/* komentar gaya C */` |

> **Peringatan Penting:** Anda **tidak boleh mencampur** dua gaya komentar berbeda dalam satu file program (misalnya memakai `{ ... }` sekaligus `// ...`). Compiler akan menghentikan kompilasi dengan pesan `DAP.s -- Don't mix '{ ... }' vs. '// ... EOL'`.

### Program 18. Komentar satu baris

```dap
program KomentarSatuBaris
kamus
    a : integer
algoritma
    input(a) { membaca data }
    output(a) { mencetak data }
endprogram
```

**Input:**
```text
5
```

**Output:**
```text
5
```

### Program 19. Komentar lebih dari satu baris

```dap
program KomentarMultiBaris
{ program ini akan membaca masukan
  berupa bilangan bulat dan mencetaknya
  di layar }
kamus
    a : integer
algoritma
    input(a)
    output(a)
endprogram
```

**Input:**
```text
5
```

**Output:**
```text
5
```

### Program 20. Komentar alternatif menggunakan `//`

```dap
program KomentarSlash
kamus
    a : integer // menyimpan bilangan bulat
algoritma
    a <- 10 // inisialisasi nilai
    output(a)
endprogram
```

**Output:**
```text
10
```

---

## 6. Input dan Output

Membaca masukan dari perangkat input (keyboard / `stdin`) menggunakan perintah `input(...)` (alias: `read`, `baca`). Tanda kurung bersifat opsional, namun disarankan selalu menggunakan `input(...)`.

Beberapa variabel dapat dibaca sekaligus dalam satu perintah `input(a, b, c)` yang dipisahkan koma. Semua argumen `input` harus berupa variabel yang sudah dideklarasikan di `kamus` (bukan konstanta atau ekspresi).

### Program 21. Input dan output bilangan bulat (`integer`)

```dap
program IOInteger
kamus
    a : integer
algoritma
    input(a)
    output(a)
endprogram
```

**Input:**
```text
5
```

**Output:**
```text
5
```

### Program 22. Input dan output bilangan riil (`real`)

```dap
program IOReal
kamus
    a : real
algoritma
    input(a)
    output(a)
endprogram
```

**Input:**
```text
5.5
```

**Output:**
```text
5.5000000
```

### Program 23. Input dan output `string` (satu kata)

```dap
program IOString
kamus
    a : string
algoritma
    input(a)
    output(a)
endprogram
```

**Input:**
```text
Telkom
```

**Output:**
```text
Telkom
```

### Program 24. Perilaku input `string` yang mengandung spasi

Input `string` pada DAP menggunakan pemindaian berbasis *whitespace* (`fmt.Scan`), sehingga pembacaan berhenti saat menemui spasi atau baris baru. Masukan `"Telkom University"` hanya akan terbaca `"Telkom"`.

```dap
program IOStringSpasi
kamus
    a : string
algoritma
    input(a)
    output(a)
endprogram
```

**Input:**
```text
Telkom University
```

**Output:**
```text
Telkom
```

### Program 25. Input dan output karakter (`char`)

Input karakter membaca tepat satu karakter (termasuk spasi/newline jika ada di buffer), sehingga masukan `qw` tanpa spasi langsung mengisi `a <- 'q'` dan `b <- 'w'`.

```dap
program IOChar
kamus
    a, b : char
algoritma
    input(a, b)
    output(a, b)
endprogram
```

**Input:**
```text
qw
```

**Output:**
```text
q w
```

### Program 26. Input dan output `boolean`

```dap
program IOBoolean
kamus
    a, b : boolean
algoritma
    input(a, b)
    output(b, a)
endprogram
```

**Input:**
```text
true false
```

**Output:**
```text
false true
```

---

## 7. Operator dan Ekspresi

### 7.1. Operator Assignment (Penugasan)

Operator penugasan yang direkomendasikan adalah `<-` (ASCII). Compiler juga menerima `:=` dan `=`, tetapi melarang pencampuran `<-` dengan `:=` dalam satu file.

Aturan konversi tipe pada assignment:
- `real <- integer`: otomatis dikonversi menjadi `real`.
- `integer <- real`: otomatis dikonversi menjadi `integer` dengan memotong angka di belakang koma (*truncation*).
- Selain pasangan numerik tersebut, tipe sisi kiri dan kanan harus sama persis (jika berbeda: `Type mismatch in assignment`).

#### Program 27. Assignment dasar dan konversi `integer` ↔ `real`

```dap
program OpAssignment
kamus
    a, b, c : integer
    r : real
algoritma
    input(a, b)
    c <- a + b
    r <- c
    output(c)
    output(r)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
3
3.0000000
```

---

### 7.2. Operator Aritmatika

| Operator | Fungsi | Tipe Operand | Tipe Hasil |
|---|---|---|---|
| `+` | Penjumlahan | `integer`, `real` | `integer` jika keduanya `integer`; `real` jika salah satu `real` |
| `-` | Pengurangan / Negasi unary | `integer`, `real` | `integer` jika keduanya `integer`; `real` jika salah satu `real` |
| `*` | Perkalian | `integer`, `real` | `integer` jika keduanya `integer`; `real` jika salah satu `real` |
| `/` | Pembagian riil | `integer`, `real` | **Selalu `real`** |
| `div` | Pembagian bilangan bulat | **Khusus `integer`** | `integer` |
| `mod` | Sisa pembagian (modulo) | **Khusus `integer`** | `integer` |

> **Catatan:** Pembagian atau modulo dengan nol (`0` atau `0.0`) dideteksi baik pada saat kompilasi (jika operand konstanta) maupun saat runtime (`Illegal division by zero` / `Illegal modulo division by zero`).

#### Program 28. Penjumlahan (`+`)

```dap
program OpTambah
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a + b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
3
```

#### Program 29. Pengurangan (`-`) dan negasi unary

```dap
program OpKurang
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a - b, -b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
-1 -2
```

#### Program 30. Perkalian (`*`)

```dap
program OpKali
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a * b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
2
```

#### Program 31. Pembagian bilangan riil (`/`)

Operator `/` selalu menghasilkan `real`, bahkan jika kedua operand bertipe `integer`.

```dap
program OpBagiReal
kamus
    a, b : real
algoritma
    input(a, b)
    output(a / b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
0.5000000
```

#### Program 32. Pembagian bilangan bulat (`div`)

```dap
program OpDiv
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a div b)
endprogram
```

**Input:**
```text
7 2
```

**Output:**
```text
3
```

#### Program 33. Sisa pembagian (`mod`)

```dap
program OpMod
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a mod b)
endprogram
```

**Input:**
```text
7 2
```

**Output:**
```text
1
```

---

### 7.3. Operator Relasional (Perbandingan)

Operasi perbandingan menghasilkan nilai bertipe `boolean` (`true` atau `false`). Operator yang digunakan adalah `<`, `<=`, `>`, `>=`, `==`, dan `!=`.

Perbandingan antara `integer` dan `real` diperbolehkan (operand `integer` dipromosikan otomatis ke `real`). Perbandingan antar `character` diperbolehkan berdasarkan kode ASCII-nya, dan perbandingan kesamaan `==` / `!=` pada `string` juga didukung.

#### Program 34. Lebih kecil dari (`<`)

```dap
program OpLT
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a < b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
true
```

#### Program 35. Lebih kecil dari atau sama dengan (`<=`)

```dap
program OpLEQ
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a <= b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
true
```

#### Program 36. Lebih besar dari (`>`)

```dap
program OpGT
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a > b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
false
```

#### Program 37. Lebih besar dari atau sama dengan (`>=`)

```dap
program OpGEQ
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a >= b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
false
```

#### Program 38. Sama dengan (`==`)

```dap
program OpEQ
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a == b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
false
```

#### Program 39. Tidak sama dengan (`!=`)

```dap
program OpNEQ
kamus
    a, b : integer
algoritma
    input(a, b)
    output(a != b)
endprogram
```

**Input:**
```text
1 2
```

**Output:**
```text
true
```

---

### 7.4. Operator Logika dan Short-Circuit Evaluation

Operator logika bekerja pada operand bertipe `boolean`:
- **`and`** (alias: `&&`, `dan`) — bernilai `true` hanya jika kedua operand `true`.
- **`or`** (alias: `||`, `atau`) — bernilai `true` jika minimal satu operand `true`.
- **`not`** (alias: `!`, `tidak`) — membalik nilai boolean.

Compiler DAP mendukung:
1. **Ekspresi logika berantai**: misalnya `(a < b) and (b < c) and (c < d)`.
2. **Short-circuit evaluation**:
   - Pada `A and B`: jika `A` bernilai `false`, ekspresi `B` **tidak dievaluasi**.
   - Pada `A or B`: jika `A` bernilai `true`, ekspresi `B` **tidak dievaluasi**.

#### Program 40. Logika `and`

```dap
program OpAND
kamus
    a, b : boolean
algoritma
    input(a, b)
    output(a and b)
endprogram
```

**Input:**
```text
true false
```

**Output:**
```text
false
```

#### Program 41. Logika `or`

```dap
program OpOR
kamus
    a, b : boolean
algoritma
    input(a, b)
    output(a or b)
endprogram
```

**Input:**
```text
true false
```

**Output:**
```text
true
```

#### Program 42. Logika `not`

```dap
program OpNOT
kamus
    a : boolean
algoritma
    input(a)
    output(not a)
endprogram
```

**Input:**
```text
true
```

**Output:**
```text
false
```

#### Program 43. Ekspresi logika berantai

```dap
program LogikaBerantai
kamus
    d1, d2, d3, d4 : integer
    terurut : boolean
algoritma
    input(d1, d2, d3, d4)
    terurut <- (d1 < d2) and (d2 < d3) and (d3 < d4)
    output(terurut)
endprogram
```

**Input:**
```text
1 2 3 4
```

**Output:**
```text
true
```

#### Program 44. Short-circuit evaluation mencegah pembagian dengan nol

Ketika `n == 0`, kondisi kiri `n != 0` bernilai `false`, sehingga bagian kanan `10 div n == 1` tidak pernah dijalankan dan program tidak mengalami runtime error *division by zero*.

```dap
program ShortCircuit
kamus
    n : integer
    hasil : boolean
algoritma
    input(n)
    hasil <- (n != 0) and (10 div n == 1)
    output(hasil)
endprogram
```

**Input:**
```text
0
```

**Output:**
```text
false
```

---

### 7.5. Operator Bitwise

DAP juga menyediakan operator bitwise khusus untuk tipe `integer`:
- `&` (Bitwise AND), `|` (Bitwise OR), `^` (Bitwise XOR), `<<` (Shift Left), `>>` (Shift Right).

> **Peringatan Kritis:** Operator `^` pada DAP adalah **Bitwise XOR**, **bukan** pangkat! Misalnya `6 ^ 3` menghasilkan `5` (bukan `216`). Untuk perpangkatan, gunakan perkalian berulang atau loop `for`.

#### Program 45. Operator bitwise pada `integer`

```dap
program OpBitwise
kamus
    a, b : integer
algoritma
    a <- 6
    b <- 3
    output(a & b, a | b, a ^ b, a << 1, a >> 1)
endprogram
```

**Output:**
```text
2 7 5 12 3
```

---

### 7.6. Tabel Presedensi Operator (Tertinggi ke Terendah)

Urutan evaluasi operator sesuai gramatika `parser/parser.go`:

| Prioritas | Level Grammar | Operator | Keterangan |
|---|---|---|---|
| 1 (Tertinggi) | `literal` | `( ... )`, unary `-`, `not` (`!`, `tidak`) | Tanda kurung dan operator unary |
| 2 | `mulexpr` | `*`, `/`, `div`, `mod` | Evaluasi dari kiri ke kanan |
| 3 | `addexpr` | `+`, `-`, `<<`, `>>` | Evaluasi dari kiri ke kanan |
| 4 | `relexpr` | `<`, `<=`, `>`, `>=`, `==`, `!=` | Tidak dapat dirantai langsung (`a < b < c` tidak valid; tulis `(a < b) and (b < c)`) |
| 5 (Terendah) | `boolexpr` | `and` (`&&`, `dan`), `or` (`||`, `atau`), `&`, `|`, `^` | Evaluasi dari kiri ke kanan; **perhatikan `and` dan `or` memiliki prioritas setara** — selalu gunakan tanda kurung `(...)` saat mencampur `and` dan `or`! |

---

## 8. Perulangan

DAP menyediakan tiga struktur kontrol perulangan: `for`, `while`, dan `repeat-until`.

> **Catatan Penutup Blok:** Compiler menerima kata kunci penutup satu kata (`endfor`, `endwhile`) maupun dua kata yang ditulis pada baris yang sama (`end for`, `end while`). Penulisan satu kata (`endfor`, `endwhile`) adalah bentuk standar yang direkomendasikan.

### 8.1. Perulangan `for-to-do`, `for-downto-do`, dan Klausa `step`

Perulangan `for ... to ... do ... endfor` secara default menaikkan nilai variabel pencacah sebesar **+1**, sedangkan `for ... downto ... do ... endfor` menurunkannya sebesar **-1**. Jika dibutuhkan langkah selain 1, tambahkan klausa opsional **`step <ekspresi>`** (bertipe `integer`, boleh konstanta maupun variabel).

#### Program 46. Perulangan `for-to-do`

```dap
program ForToDo
kamus
    a, b, i : integer
algoritma
    input(a, b)
    for i <- a to b do
        output(i)
    endfor
endprogram
```

**Input:**
```text
1 3
```

**Output:**
```text
1
2
3
```

#### Program 47. Perulangan `for-downto-do`

```dap
program ForDowntoDo
kamus
    a, b, i : integer
algoritma
    input(a, b)
    for i <- a downto b do
        output(i)
    endfor
endprogram
```

**Input:**
```text
3 1
```

**Output:**
```text
3
2
1
```

#### Program 48. Perulangan `for` dengan klausa `step`

```dap
program ForStep
kamus
    i : integer
algoritma
    for i <- 1 to 10 step 2 do
        output(i)
    endfor
endprogram
```

**Output:**
```text
1
3
5
7
9
```

### 8.3. Perulangan `while-do`

Perulangan `while <kondisi> do ... endwhile` mengevaluasi `<kondisi>` sebelum setiap iterasi. Badan perulangan dijalankan selama `<kondisi>` bernilai `true`.
- `<kondisi>` wajib bertipe `boolean`.
- `<kondisi>` **tidak boleh** berupa konstanta/literal `true` atau `false` (compile error: `Infinite loop!` atau `Loop never entered!`).

#### Program 49. Perulangan `while-do`

```dap
program WhileDo
kamus
    a, b, i : integer
algoritma
    input(a, b)
    i <- a
    while i <= b do
        output(i)
        i <- i + 1
    endwhile
endprogram
```

**Input:**
```text
1 3
```

**Output:**
```text
1
2
3
```

### 8.4. Perulangan `repeat-until`

Perulangan `repeat ... until <kondisi>` mengeksekusi badan perulangan **minimal satu kali**, lalu mengevaluasi `<kondisi>` di akhir. Perulangan **berhenti** ketika `<kondisi>` bernilai `true`.
- `<kondisi>` wajib bertipe `boolean` dan tidak boleh berupa literal `true` atau `false` (compile error: `Useless repeat-until` atau `Infinite repeat-until loop`).

#### Program 50. Perulangan `repeat-until`

```dap
program RepeatUntil
kamus
    a, b, i : integer
algoritma
    input(a, b)
    i <- a
    repeat
        output(i)
        i <- i + 1
    until i > b
endprogram
```

**Input:**
```text
1 0
```

**Output:**
```text
1
```

### 8.5. Perulangan Bersarang (*Nested Loop*)

Badan sebuah perulangan dapat berisi perulangan lain. Pastikan setiap tingkat bersarang memiliki indentasi tepat satu kelipatan lebih dalam.

#### Program 51. Perulangan bersarang dengan `for`

```dap
program NestedFor
kamus
    i, j : integer
algoritma
    for i <- 1 to 2 do
        output("Baris", i)
        for j <- 1 to 2 do
            output("  Kolom", j)
        endfor
    endfor
endprogram
```

**Output:**
```text
Baris 1
  Kolom 1
  Kolom 2
Baris 2
  Kolom 1
  Kolom 2
```

#### Program 52. Perulangan bersarang dengan `while`

```dap
program NestedWhile
kamus
    i, j : integer
algoritma
    i <- 0
    while i < 2 do
        output("Satu")
        j <- 0
        while j < 2 do
            output("Dua")
            j <- j + 1
        endwhile
        i <- i + 1
    endwhile
endprogram
```

**Output:**
```text
Satu
Dua
Dua
Satu
Dua
Dua
```

---

## 9. Percabangan

DAP mendukung percabangan menggunakan `if-then-else` dan `case-of`.

### 9.1. Percabangan `if-then`

Kondisi `if` wajib bertipe `boolean` dan tidak boleh berupa literal `true` atau `false`. Penutup blok boleh `endif` atau `end if` (dalam satu baris).

#### Program 53. Percabangan `if`

```dap
program PercabanganIf
kamus
    a : integer
algoritma
    input(a)
    if a > 6 then
        output("Hello")
    endif
endprogram
```

**Input:**
```text
9
```

**Output:**
```text
Hello
```

### 9.2. Percabangan `if-then-else`

#### Program 54. Percabangan `if-else`

```dap
program PercabanganIfElse
kamus
    a : integer
algoritma
    input(a)
    if a > 6 then
        output("Hello")
    else
        output("Hi")
    endif
endprogram
```

**Input:**
```text
3
```

**Output:**
```text
Hi
```

### 9.3. Percabangan `if-else if` dan `if-else if-else`

Cabang tambahan dapat ditulis menggunakan `else if <kondisi> then` (dalam **satu baris yang sama**), atau menggunakan kata kunci tunggal `elif` / `elseif`.

> **Perhatian:** Jika `else` dan `if` ditulis pada **baris terpisah**, compiler menganggapnya sebagai `if` bersarang di dalam `else`, sehingga membutuhkan **dua** `endif`.

#### Program 55. Percabangan `if-else if`

```dap
program PercabanganElseIf
kamus
    a : integer
algoritma
    input(a)
    if a > 6 then
        output("Hello")
    else if a < 6 then
        output("Hi")
    endif
endprogram
```

**Input:**
```text
3
```

**Output:**
```text
Hi
```

#### Program 56. Percabangan `if-else if-else`

```dap
program PercabanganElseIfElse
kamus
    a : integer
algoritma
    input(a)
    if a > 6 then
        output("Hello")
    else if a < 6 then
        output("Hi")
    else
        output("Yes")
    endif
endprogram
```

**Input:**
```text
6
```

**Output:**
```text
Yes
```

### 9.4. Percabangan `depend on` dan `case-of`

Untuk percabangan banyak pilihan, DAP mendukung dua sintaks yang setara sesuai standar kampus:
1. **`depend on ... enddependon`** (juga menerima `end depend on` / `enddepend`), tersedia dalam **dua bentuk**:
   - **Berbasis nilai:** `depend on (a)` dengan label nilai (`1 :`, `2 :`, `default :`).
   - **Berbasis kondisi boolean:** `depend on` tanpa ekspresi di sampingnya, lalu tiap cabang berisi kondisi boolean (`a == 1 :`, `a >= 80 :`, `default :`).
2. **`case <ekspresi> of ... endcase`** (alias `switch ... of ... endswitch`, `otherwise`, `default`, `end case`).

Pada keduanya, label boleh ditulis **menjorok 1 level** di dalam blok maupun **sejajar kolom**, dan perintah aksi boleh ditulis **sebaris** setelah `:` (`1 : output("Hello")`) maupun **multi-baris** pada baris berikutnya.

#### Program 57. Percabangan `depend on` berbasis nilai

```dap
program DependOnNilai
kamus
    a : integer
algoritma
    input(a)
    depend on (a)
        1 : output("Hello")
        2 : output("Hi")
        3 : output("Hola")
        default : output("No")
    enddependon
endprogram
```

**Input:**
```text
1
```

**Output:**
```text
Hello
```

#### Program 58. Percabangan `depend on` berbasis kondisi boolean

```dap
program DependOnKondisi
kamus
    a : integer
algoritma
    input(a)
    depend on
        a == 1 : output("Hello")
        a == 2 : output("Hi")
        a == 3 : output("Hola")
        default : output("No")
    enddependon
endprogram
```

**Input:**
```text
2
```

**Output:**
```text
Hi
```

#### Program 59. Percabangan `case-of` untuk `character`

```dap
program PercabanganCaseChar
kamus
    kode : character
algoritma
    input(kode)
    case kode of
        'A' : output("Sangat Baik")
        'B' : output("Baik")
        'C' : output("Cukup")
        otherwise : output("Perlu Perbaikan")
    endcase
endprogram
```

**Input:**
```text
B
```

**Output:**
```text
Baik
```

### 9.5. Percabangan Bersarang (*Nested If*)

#### Program 60. Percabangan bersarang (`nested if`)

```dap
program PercabanganBersarang
kamus
    umur : integer
algoritma
    input(umur)
    if umur <= 18 then
        if umur <= 10 then
            output("anak-anak")
        else
            output("remaja")
        endif
    else
        output("non remaja/anak-anak")
    endif
endprogram
```

**Input:**
```text
5
```

**Output:**
```text
anak-anak
```

---

## 10. Perulangan dan Percabangan

Struktur perulangan dan percabangan dapat digabungkan untuk menyelesaikan persoalan algoritmik yang lebih kompleks.

### Program 61. Mencetak bilangan genap dalam rentang `[a, b]`

```dap
program BilanganGenap
kamus
    a, b, i : integer
algoritma
    input(a, b)
    for i <- a to b do
        if i mod 2 == 0 then
            output(i)
        endif
    endfor
endprogram
```

**Input:**
```text
1 5
```

**Output:**
```text
2
4
```

### Program 62. Menghitung jumlah bilangan positif hingga sentinel `0`

```dap
program AkumulasiPositif
kamus
    x, total : integer
algoritma
    total <- 0
    input(x)
    while x != 0 do
        if x > 0 then
            total <- total + x
        endif
        input(x)
    endwhile
    output(total)
endprogram
```

**Input:**
```text
5 -2 10 -4 3 0
```

**Output:**
```text
18
```

### Program 63. Konversi nilai angka ke indeks huruf (studi kasus terpadu)

```dap
program KalkulatorNilai
kamus
    constant KKM : real <- 75.0
    nilai : real
    status : character
algoritma
    input(nilai)
    if nilai >= 90.0 then
        status <- 'A'
    else if nilai >= 80.0 then
        status <- 'B'
    else if nilai >= KKM then
        status <- 'C'
    else
        status <- 'D'
    endif
    output(status)
endprogram
```

**Input:**
```text
77
```

**Output:**
```text
C
```

---

## Lampiran A: Ringkasan Gramatika (EBNF)

```ebnf
Program      ::= "program" Ident
                 DictHeader Declaration*
                 CodeHeader Statement*
                 "endprogram"

DictHeader   ::= "kamus" | "dictionary" | "declaration" | "decl" | "deklarasi"
CodeHeader   ::= "algoritma" | "algorithm" | "pseudocode" | "code"

Declaration  ::= ConstDecl | VarDecl
ConstDecl    ::= ("constant" | "const" | "konstan") Ident ":" Type AssignOp Expr
VarDecl      ::= ["var" | "variable" | "variabel"] IdentList ":" Type [AssignOp Expr]
IdentList    ::= Ident { "," Ident }
Type         ::= "integer" | "int" | "real" | "character" | "char"
               | "boolean" | "logical" | "string"
AssignOp     ::= "<-" | ":=" | "="

Statement    ::= Assignment | InputStmt | OutputStmt
               | ForStmt | WhileStmt | RepeatStmt | IfStmt | CaseStmt

Assignment   ::= Ident AssignOp Expr
InputStmt    ::= ("input" | "read" | "baca") ( "(" IdentList ")" | IdentList )
OutputStmt   ::= ("output" | "tulis" | "write" | "print") ( "(" ExprList ")" | ExprList )

ForStmt      ::= "for" Assignment ("to" | "downto") AddExpr ["step" AddExpr] ["do"]
                 Block ("endfor" | "end" "for")
WhileStmt    ::= "while" BoolExpr "do"
                 Block ("endwhile" | "end" "while")
RepeatStmt   ::= "repeat" Block "until" BoolExpr

IfStmt       ::= "if" BoolExpr "then" Block
                 { ("elif" | "elseif" | "else" "if") BoolExpr "then" Block }
                 [ "else" Block ]
                 ("endif" | "end" "if")

CaseStmt     ::= ("case" | "switch") Expr "of"
                 { Expr (":" | ")" | ":)") (Statement | Block) }
                 [ ("otherwise" | "default") [":" | ")"] (Statement | Block) ]
                 ("endcase" | "endswitch" | "end" "case")

DependStmt   ::= "depend" "on" [Expr]
                 { (Expr | BoolExpr) (":" | ")") (Statement | Block) }
                 [ ("otherwise" | "default") [":" | ")"] (Statement | Block) ]
                 ("enddependon" | "enddepend" | "end" "depend" ["on"])

Expr         ::= BoolExpr
BoolExpr     ::= RelExpr { ("and" | "or" | "&" | "|" | "^") RelExpr }
RelExpr      ::= AddExpr [ ("<" | "<=" | ">" | ">=" | "==" | "!=") AddExpr ]
AddExpr      ::= MulExpr { ("+" | "-" | "<<" | ">>") MulExpr }
MulExpr      ::= Literal { ("*" | "/" | "div" | "mod") Literal }
Literal      ::= Ident | IntLit | RealLit | CharLit | StringLit
               | "true" | "false" | "(" Expr ")" | "-" Literal | "not" Literal
```

---

## Lampiran B: Tabel Lengkap Keyword dan Alias

Berdasarkan `scanner/scanner.go`, berikut seluruh kata kunci dan alias yang dikenali (semua kata kunci alfabetik bersifat *case-insensitive*):

| Kategori | Bentuk Standar (Disarankan) | Alias yang Dikenali Compiler |
|---|---|---|
| Struktur Program | `program`, `kamus`, `algoritma`, `endprogram` | `dictionary`, `declaration`, `decl`, `deklarasi`, `local`, `global`, `lokal`, `umum`, `algorithm`, `pseudocode`, `code`, `endprog` |
| Deklarasi | `constant`, *(tanpa `var`)* | `const`, `konstan`, `var`, `variable`, `variabel` |
| Tipe Data | `integer`, `real`, `character`, `boolean`, `string` | `int`, `char`, `logical` |
| Input / Output | `input`, `output` | `read`, `baca`, `tulis`, `write`, `print` |
| Perulangan | `for`, `to`, `downto`, `step`, `do`, `endfor`, `while`, `endwhile`, `repeat`, `until` | `end for`, `end while` (wajib sebaris) |
| Percabangan | `if`, `then`, `else if`, `else`, `endif`, `depend on`, `default`, `enddependon`, `case`, `of`, `otherwise`, `endcase` | `elif`, `elseif`, `end if`, `end depend on`, `enddepend`, `switch`, `endswitch`, `end case` |
| Logika & Boolean | `and`, `or`, `not`, `true`, `false` | `&&`, `dan`, `\|\|`, `atau`, `!`, `tidak`, `benar`, `salah` |
| Aritmatika & Relasi | `+`, `-`, `*`, `/`, `div`, `mod`, `<`, `<=`, `>`, `>=`, `==`, `!=` | *(selalu gunakan `!=` untuk tidak sama dengan)* |
| Assignment | `<-` | `←`, `:=`, `=` |
| Bitwise | `&`, `\|`, `^`, `<<`, `>>` | *(tidak ada)* |

---

## Lampiran C: Keterbatasan Compiler Saat Ini

Hal-hal berikut **belum didukung** atau memiliki perilaku khusus pada compiler DAP saat ini (jangan digunakan saat menulis program `.dap`):

1. **Array**: Deklarasi `array [1..n] of tipe` belum berfungsi penuh di parser/emulator.
2. **Subprogram (Fungsi & Prosedur)**: Meskipun token `function`/`procedure`/`call` tercatat di scanner, parser belum mengimplementasikan deklarasi maupun pemanggilan fungsi/prosedur dan rekursi.
3. **Tipe Bentukan (`type` / `struct` / `record`)**: Belum didukung.
4. **Kontrol Loop Lanjut**: Tidak ada `break` maupun `continue` (klausa `step` pada `for` sudah didukung).
5. **Operator Pangkat**: Tidak ada `**`, dan `^` adalah **Bitwise XOR**, bukan pangkat.
6. **Operator `%`**: Tidak didukung untuk modulo; gunakan `mod`.
7. **Konkatenasi `string`**: Operasi `s1 + s2` belum didukung (perbandingan `s1 == s2` dan `s1 != s2` sudah didukung).
8. **Tipe `float` dan `bool`**: Telah dihapus dari scanner; gunakan `real` dan `boolean`.
9. **Karakter Non-ASCII (Selain `←`)**: Simbol seperti `≤`, `≥`, `≠`, `“`, `”` akan gagal dikompilasi (`Illegal hidden character`). Panah `←` sudah didukung.

---

## Lampiran D: Daftar Pesan Error Umum dan Solusinya

| Pesan Error | Tahap | Penyebab Umum | Solusi |
|---|---|---|---|
| `Illegal hidden character [226]` | Scanner | Terdapat karakter non-ASCII seperti `←` atau tanda kutip lengkung `“ ”` | Ganti dengan ASCII `<-` dan `"` / `'` |
| `Don't mix '{ ... }' vs. '// ... EOL'` | Scanner | Mencampur gaya komentar berbeda dalam satu file | Gunakan satu gaya komentar saja di seluruh file |
| `Don't mix assignment styles, '<-' vs. ':='` | Scanner | Mencampur `<-` dan `:=` dalam satu file | Gunakan `<-` secara konsisten |
| `Inconsistent block indentation X vs. Y` | Parser | Indentasi baris tidak sesuai kelipatan indentasi blok | Samakan lebar indentasi (mis. 4 spasi per level) dan hindari campur Tab/spasi |
| `Must be at the beginning of line` | Parser | Dua pernyataan ditulis pada baris yang sama | Pisahkan setiap pernyataan ke baris baru |
| `Error, variable :x is not defined` | Parser | Variabel `x` belum dideklarasikan di `kamus` (atau salah kapitalisasi) | Deklarasikan `x` di `kamus` dengan ejaan persis sama |
| `Variable/constant x already declared` | Parser | Nama variabel/konstanta dideklarasikan lebih dari sekali | Hapus deklarasi duplikat atau ganti nama |
| `Type mismatch in assignment` | Parser | Tipe nilai kanan tidak kompatibel dengan tipe variabel kiri | Samakan tipe data atau perbaiki ekspresi |
| `Illegal operation for real type $DIV/$MOD` | Parser | Menggunakan `div` atau `mod` pada tipe `real` | Gunakan `/` untuk `real`, atau pastikan kedua operand `integer` |
| `Infinite loop!` / `Loop never entered!` | Parser | Kondisi `while` atau `repeat-until` berupa konstanta `true`/`false` | Gunakan ekspresi relasional/boolean berbasis variabel |
| `endfor expected` / `endif expected` / `endwhile expected` | Parser | Lupa menutup blok atau indentasi penutup tidak sejajar | Tambahkan penutup blok sejajar dengan pembukanya |
| `Illegal access to uninitialized variable` | Runtime | Membaca nilai variabel sebelum diberi nilai awal | Beri nilai awal lewat `<-`, `input(...)`, atau inisialisasi di `kamus` |
| `Illegal division by zero` | Compile / Runtime | Pembagian (`/` atau `div`) atau `mod` dengan nilai `0` | Pastikan pembagi tidak bernilai `0` (bisa dijaga dengan short-circuit `b != 0 and ...`) |

---

## Lampiran E: Menjalankan Program DAP lewat CLI

```bash
# Build compiler DAP dari source code Go
go build -o dap .

# Menjalankan file program .dap
./dap -run nama_program.dap

# Menjalankan dengan batas langkah eksekusi kustom (default: 1000000)
./dap -run -steps 5000000 nama_program.dap

# Melihat representasi AST dalam format JSON
./dap -show-ast-json nama_program.dap

# Menjalankan mode animasi interaktif berbasis web (default port :2345)
./dap -animate -l :2345 nama_program.dap
```
