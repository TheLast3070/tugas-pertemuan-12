-- 1. Tambah data diri ke tabel mahasiswa
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140135', 'Baginda Parulian Siregar');

-- 2. Ambil mata kuliah semester 3 ke tabel krs
-- (5 matkul sesuai Hands-on 1.1; hapus 2 baris terakhir jika ingin 3 matkul sesuai Tugas 1.2)
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '124140135'), 1, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140135'), 2, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140135'), 3, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140135'), 4, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140135'), 5, 3);

-- 3. Tampilkan mata kuliah ber-SKS 3 urut nama, lalu UPDATE satu matkul
SELECT kode, nama, sks FROM matkul WHERE sks = 3 ORDER BY nama;

UPDATE matkul SET sks = 4 WHERE kode = 'IF25-22014';

SELECT kode, nama, sks FROM matkul ORDER BY nama;

-- 4. KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT m.nim, m.nama AS nama_mahasiswa, k.kode, k.nama AS nama_matkul, k.sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY m.nama, k.nama;

-- 5. Total SKS per mahasiswa di atas 6 (ganti 6 menjadi 9 untuk Hands-on 2.2)
SELECT m.nim, m.nama AS nama_mahasiswa, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(k.sks) > 6
ORDER BY total_sks DESC;