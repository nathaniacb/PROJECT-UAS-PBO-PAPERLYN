-- Jalankan file ini setelah membuat & memilih database 'penjualan'.
-- Nama database ini harus sama dengan DB_NAME di environment variable
-- (lihat models/database.py), default-nya adalah 'penjualan'.
CREATE DATABASE IF NOT EXISTS penjualan;
USE penjualan;

CREATE TABLE admin (
    admin_id VARCHAR(20) PRIMARY KEY,
    admin_name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE users (
    user_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    user_name VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    contact VARCHAR(15),
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_location VARCHAR(255)
);

select * from users;

INSERT INTO admin (admin_id, admin_name, email, password) VALUES
('ADM001', 'Admin Chelsea', 'chelsea.admin@gmail.com', '123'),
('ADM002', 'Admin Claren', 'claren.admin@gmail.com', '123'),
('ADM003', 'Admin Nathania', 'nathania.admin@gmail.com', '123');

select * from admin;

CREATE TABLE kategori (
    id_kategori VARCHAR(6) PRIMARY KEY,
    nama_kategori VARCHAR(50) NOT NULL
);

-- INSERT KATEGORI BUKU
INSERT INTO kategori (id_kategori, nama_kategori) VALUES
('KTG001', 'Fiksi & Novel'),
('KTG002', 'Teknologi & Komputer'),
('KTG003', 'Sains & Matematika'),
('KTG004', 'Biografi & Otobiografi'),
('KTG005', 'Sejarah & Budaya'),
('KTG006', 'Bisnis & Ekonomi'),
('KTG007', 'Pengembangan Diri & Motivasi'),
('KTG008', 'Agama & Spiritualitas'),
('KTG009', 'Kesehatan & Kedokteran'),
('KTG010', 'Hukum & Politik'),
('KTG011', 'Seni & Fotografi'),
('KTG012', 'Komik & Manga'),
('KTG013', 'Anak-anak & Parenting'),
('KTG014', 'Bahasa & Kamus'),
('KTG015', 'Kuliner & Resep Makanan'),
('KTG016', 'Sastra & Puisi'),
('KTG017', 'Traveling & Geografi'),
('KTG018', 'Edukasi & Buku Sekolah'),
('KTG019', 'Filsafat & Pemikiran'),
('KTG020', 'Misteri & Thriller'),
('KTG021', 'Fantasi & Sci-Fi'),
('KTG022', 'Psikologi & Hubungan'),
('KTG023', 'Sosial & Antropologi'),
('KTG024', 'Olahraga & Kebugaran'),
('KTG025', 'Arsitektur & Desain');


CREATE TABLE buku (
    id_buku INT AUTO_INCREMENT PRIMARY KEY,
    id_kategori VARCHAR(6),
    judul_buku VARCHAR(255) NOT NULL,
    penulis VARCHAR(100),
    penerbit VARCHAR(100),
    tahun_terbit YEAR,
    stok INT DEFAULT 0,
    -- Menambahkan relasi Foreign Key ke tabel kategori
    CONSTRAINT fk_buku_kategori 
        FOREIGN KEY (id_kategori) 
        REFERENCES kategori(id_kategori)
        ON DELETE SET NULL 
        ON UPDATE CASCADE
);

ALTER TABLE buku 
ADD harga DECIMAL(10,2) DEFAULT 0.00,
ADD gambar VARCHAR(255);

-- KTG001: Fiksi & Novel
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG001', 'Laskar Pelangi', 'Andrea Hirata', 'Bentang Pustaka', 2005, 15, 79000.00, ''),
('KTG001', 'Bumi Manusia', 'Pramoedya Ananta Toer', 'Lentera Dipantara', 2005, 12, 136000.00, ''),
('KTG001', 'Pulang', 'Leila S. Chudori', 'Kepustakaan Populer Gramedia', 2012, 10, 95000.00, ''),
('KTG001', 'Cantik Itu Luka', 'Eka Kurniawan', 'Gramedia Pustaka Utama', 2002, 8, 110000.00, ''),
('KTG001', 'Perahu Kertas', 'Dee Lestari', 'Bentang Pustaka', 2009, 14, 84000.00, ''),
('KTG001', 'Laut Bercerita', 'Leila S. Chudori', 'Kepustakaan Populer Gramedia', 2017, 20, 115000.00, ''),
('KTG001', 'Gadis Kretek', 'Ratih Kumala', 'Gramedia Pustaka Utama', 2012, 18, 89000.00, ''),
('KTG001', 'Dilan: Dia adalah Dilanku Tahun 1990', 'Pidi Baiq', 'Pastel Books', 2014, 25, 75000.00, ''),
('KTG001', 'Hujan', 'Tere Liye', 'Gramedia Pustaka Utama', 2016, 22, 95000.00, ''),
('KTG001', 'Aroma Karsa', 'Dee Lestari', 'Bentang Pustaka', 2018, 11, 125000.00, '');

-- KTG002: Teknologi & Komputer
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG002', 'Clean Code', 'Robert C. Martin', 'Prentice Hall', 2008, 10, 450000.00, ''),
('KTG002', 'Introduction to Algorithms', 'Thomas H. Cormen', 'MIT Press', 2009, 5, 89000.00, ''),
('KTG002', 'Dasar Pemrograman Python', 'Abdul Kadir', 'Andi Offset', 2018, 15, 115000.00, ''),
('KTG002', 'Otodidak Web Programming', 'Muhammad Sadeli', 'Maxikom', 2019, 12, 68000.00, ''),
('KTG002', 'Pemrograman Android dengan Flutter', 'Nazruddin Safaat H.', 'Informatika', 2020, 9, 135000.00, ''),
('KTG002', 'Belajar Jaringan Komputer untuk Pemula', 'Iwan Sofana', 'Informatika', 2017, 14, 95000.00, ''),
('KTG002', 'The Pragmatic Programmer', 'Andrew Hunt', 'Addison-Wesley', 2019, 7, 420000.00, ''),
('KTG002', 'SQL murni Dasar untuk Pemula', 'Jubilee Enterprise', 'Elex Media Komputindo', 2021, 20, 75000.00, ''),
('KTG002', 'Artificial Intelligence: A Modern Approach', 'Stuart Russell', 'Pearson', 2020, 6, 650000.00, ''),
('KTG002', 'Dasar Logika Pemrograman Komputer', 'Abdul Kadir', 'Andi Offset', 2017, 11, 98000.00, '');

-- KTG003: Sains & Matematika
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG003', 'A Brief History of Time', 'Stephen Hawking', 'Bantam Books', 1988, 12, 120000.00, ''),
('KTG003', 'Cosmos', 'Carl Sagan', 'Random House', 1980, 8, 150000.00, ''),
('KTG003', 'The Selfish Gene', 'Richard Dawkins', 'Oxford University Press', 1976, 6, 175000.00, ''),
('KTG003', 'Fisika Dasar Edisi 7', 'Halliday & Resnick', 'Erlangga', 2010, 15, 290000.00, ''),
('KTG003', 'Kalkulus Edisi 9', 'Dale Varberg', 'Erlangga', 2011, 14, 320000.00, ''),
('KTG003', 'The Elegant Universe', 'Brian Greene', 'W. W. Norton & Company', 1999, 5, 160000.00, ''),
('KTG003', 'Gen: Suatu Kisah Intim', 'Siddhartha Mukherjee', 'Kepustakaan Populer Gramedia', 2017, 9, 145000.00, ''),
('KTG003', 'Astofisika untuk Orang Sibuk', 'Neil deGrasse Tyson', 'Gramedia Pustaka Utama', 2018, 22, 78000.00, ''),
('KTG003', 'Matematika Diskrit', 'Rinaldi Munir', 'Informatika', 2016, 11, 110000.00, ''),
('KTG003', 'Sapiens: Riwayat Singkat Umat Manusia', 'Yuval Noah Harari', 'Kepustakaan Populer Gramedia', 2011, 30, 150000.00, '');

-- KTG004: Biografi & Otobiografi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG004', 'Steve Jobs', 'Walter Isaacson', 'Simon & Schuster', 2011, 10, 180000.00, ''),
('KTG004', 'Soekarno: Penyambung Lidah Rakyat Indonesia', 'Cindy Adams', 'Yayasan Bung Karno', 2014, 15, 125000.00, ''),
('KTG004', 'Becoming', 'Michelle Obama', 'Crown Publishing Group', 2018, 8, 210000.00, ''),
('KTG004', 'Gus Dur: Biografi Singkat 1940-2009', 'Muhammad Rifai', 'Garuda Nusantara', 2013, 12, 65000.00, ''),
('KTG004', 'Elon Musk: Tesla, SpaceX, and the Quest for a Fantastic Future', 'Ashlee Vance', 'Ecco', 2015, 14, 195000.00, ''),
('KTG004', 'Tan Malaka: Biografi Singkat', 'Masykur Arif Rahman', 'Klik Media', 2018, 7, 58000.00, ''),
('KTG004', 'Habibie & Ainun', 'B.J. Habibie', 'THC Mandiri', 2010, 20, 90000.00, ''),
('KTG004', 'Diary of a Young Girl', 'Anne Frank', 'Constable & Robinson', 1947, 9, 85000.00, ''),
('KTG004', 'Mohammad Hatta: Biografi Politik', 'Deliar Noer', 'LP3ES', 2012, 6, 110000.00, ''),
('KTG004', 'Nelson Mandela: Long Walk to Freedom', 'Nelson Mandela', 'Little, Brown', 1994, 5, 220000.00, '');

-- KTG005: Sejarah & Budaya
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG005', 'Guns, Germs, and Steel', 'Jared Diamond', 'W. W. Norton & Company', 1997, 11, 160000.00, ''),
('KTG005', 'Sejarah Nusantara', 'Bernard H.M. Vlekke', 'Kepustakaan Populer Gramedia', 2008, 9, 135000.00, ''),
('KTG005', 'Nusantara: Sejarah Indonesia', 'Bernard H.M. Vlekke', 'Kepustakaan Populer Gramedia', 2016, 13, 140000.00, ''),
('KTG005', 'The Silk Roads', 'Peter Frankopan', 'Bloomsbury Publishing', 2015, 7, 198000.00, ''),
('KTG005', 'Kebudayaan Jawa', 'Koentjaraningrat', 'Balai Pustaka', 1984, 6, 95000.00, ''),
('KTG005', 'A History of Modern Indonesia c.1200 to the Present', 'M.C. Ricklefs', 'Palgrave Macmillan', 2008, 8, 250000.00, ''),
('KTG005', 'Max Havelaar', 'Multatuli', 'Qanita', 2014, 15, 75000.00, ''),
('KTG005', 'Sejarah Nasional Indonesia Edisi Pemutakhiran', 'Sartono Kartodirdjo', 'Balai Pustaka', 2010, 5, 180000.00, ''),
('KTG005', 'Orientalisme', 'Edward W. Said', 'Pustaka Pelajar', 2001, 10, 98000.00, ''),
('KTG005', 'Homo Deus: Masa Depan Umat Manusia', 'Yuval Noah Harari', 'Harvill Secker', 2015, 22, 155000.00, '');

-- KTG006: Bisnis & Ekonomi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG006', 'The Intelligent Investor', 'Benjamin Graham', 'Harper Business', 1949, 14, 280000.00, ''),
('KTG006', 'Rich Dad Poor Dad', 'Robert T. Kiyosaki', 'Warner Books', 1997, 30, 85000.00, ''),
('KTG006', 'Think and Grow Rich', 'Napoleon Hill', 'The Ralston Society', 1937, 20, 78000.00, ''),
('KTG006', 'Good to Great', 'Jim Collins', 'Harper Business', 2001, 12, 240000.00, ''),
('KTG006', 'The Lean Startup', 'Eric Ries', 'Crown Business', 2011, 15, 185000.00, ''),
('KTG006', 'Zero to One', 'Peter Thiel', 'Crown Business', 2014, 18, 145000.00, ''),
('KTG006', 'The Wealth of Nations', 'Adam Smith', 'Strahan & Cadell', 1776, 5, 210000.00, ''),
('KTG006', 'Principles', 'Ray Dalio', 'Simon & Schuster', 2017, 10, 390000.00, ''),
('KTG006', 'Capital in the Twenty-First Century', 'Thomas Piketty', 'Harvard University Press', 2013, 6, 450000.00, ''),
('KTG006', 'The 4-Hour Workweek', 'Timothy Ferriss', 'Crown Publishing', 2007, 11, 135000.00, '');

-- KTG007: Pengembangan Diri & Motivasi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG007', 'Atomic Habits', 'James Clear', 'Penguin Business', 2018, 40, 128000.00, ''),
('KTG007', 'The 7 Habits of Highly Effective People', 'Stephen R. Covey', 'Free Press', 1989, 25, 145000.00, ''),
('KTG007', 'Sebuah Seni untuk Bersikap Bodo Amat', 'Mark Manson', 'Gramedia Pustaka Utama', 2016, 35, 85000.00, ''),
('KTG007', 'How to Win Friends and Influence People', 'Dale Carnegie', 'Simon & Schuster', 1936, 20, 95000.00, ''),
('KTG007', 'Start With Why', 'Simon Sinek', 'Portfolio', 2009, 15, 135000.00, ''),
('KTG007', 'Mindset: The New Psychology of Success', 'Carol S. Dweck', 'Ballantine Books', 2006, 18, 110000.00, ''),
('KTG007', 'The Power of Habit', 'Charles Duhigg', 'Random House', 2012, 14, 120000.00, ''),
('KTG007', 'Bicara Itu Ada Seninya', 'Oh Su Hyang', 'Bhuana Ilmu Populer', 2018, 30, 88000.00, ''),
('KTG007', 'Grit: The Power of Passion and Perseverance', 'Angela Duckworth', 'Scribner', 2016, 12, 140000.00, ''),
('KTG007', 'Ikigai: Rahasia Hidup Bahagia Orang Jepang', 'Héctor García', 'Gramedia Pustaka Utama', 2016, 28, 98000.00, '');

-- KTG008: Agama & Spiritualitas
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG008', 'La Tahzan (Jangan Bersedih)', 'Aidh al-Qarni', 'Qisthi Press', 2005, 30, 105000.00, ''),
('KTG008', 'The Purpose Driven Life', 'Rick Warren', 'Zondervan', 2002, 15, 115000.00, ''),
('KTG008', 'Fiqih Sunnah', 'Sayyid Sabiq', 'Darul Fath', 2000, 10, 250000.00, ''),
('KTG008', 'The Power of Now', 'Eckhart Tolle', 'New World Library', 1997, 12, 140000.00, ''),
('KTG008', 'Riyadhus Shalihin', 'Imam An-Nawawi', 'Ummul Qura', 2015, 14, 160000.00, ''),
('KTG008', 'Tafsir Al-Misbah', 'M. Quraish Shihab', 'Lentera Hati', 2002, 8, 320000.00, ''),
('KTG008', 'Sirah Nabawiyah', 'Syafiyyurrahman Al-Mubarakfuri', 'Ummul Qura', 2013, 20, 130000.00, ''),
('KTG008', 'Mereka Bertanya Islam Menjawab', 'Dr. Zakir Naik', 'Aqwam', 2016, 18, 85000.00, ''),
('KTG008', 'Imitation of Christ', 'Thomas a Kempis', 'Catholic Way Publishing', 2012, 6, 95000.00, ''),
('KTG008', 'Sejarah Tuhan', 'Karen Armstrong', 'Mizan', 2001, 11, 125000.00, '');

-- KTG009: Kesehatan & Kedokteran
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG009', 'Anatomi Klinis Berdasarkan Sistem', 'Richard S. Snell', 'EGC', 2011, 8, 450000.00, ''),
('KTG009', 'Buku Ajar Ilmu Penyakit Dalam', 'Siti Setiati, et al.', 'InternaPublishing', 2014, 5, 650000.00, ''),
('KTG009', 'The Emperor of All Maladies', 'Siddhartha Mukherjee', 'Scribner', 2010, 7, 185000.00, ''),
('KTG009', 'Farmakologi dan Terapi Edisi 6', 'Departemen Farmakologi UI', 'Badan Penerbit FKUI', 2017, 12, 210000.00, ''),
('KTG009', 'Badan Sehat dengan Diet Ketogenik', 'Dr. Piprim Basarah', 'Elex Media Komputindo', 2018, 15, 75000.00, ''),
('KTG009', 'Sembuh dengan Satu Menit Pijat', 'Prof. Dr. Li Changdu', 'VisiMedia', 2016, 20, 68000.00, ''),
('KTG009', 'The Blue Zones Solution', 'Dan Buettner', 'National Geographic', 2015, 9, 160000.00, ''),
('KTG009', 'Medical Mini Notes: Pediatri', 'dr. Stella', 'MMN Publishing', 2020, 25, 95000.00, ''),
('KTG009', 'Panduan Sehat Ibu Hamil', 'dr. Suririnah', 'Gramedia Pustaka Utama', 2015, 14, 60000.00, ''),
('KTG009', 'Gizi Kesehatan Masyarakat', 'Michael J. Gibney', 'EGC', 2009, 10, 140000.00, '');

-- KTG010: Hukum & Politik
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG010', 'Pengantar Ilmu Hukum', 'Prof. Dr. Peter Mahmud Marzuki', 'Kencana Prenada', 2008, 15, 110000.00, ''),
('KTG010', 'Hukum Tata Negara Indonesia', 'Prof. Dr. Jimly Asshiddiqie', 'Rajawali Pers', 2014, 11, 135000.00, ''),
('KTG010', 'The Republic', 'Plato', 'Penguin Classics', 2007, 8, 115000.00, ''),
('KTG010', 'Hukum Acara Pidana', 'Prof. Andi Hamzah', 'Sinar Grafika', 2015, 13, 98000.00, ''),
('KTG010', 'Politik Kuasa Media', 'Noam Chomsky', 'Pustaka Pelajar', 2012, 7, 85000.00, ''),
('KTG010', 'Catatan Pinggir 1', 'Goenawan Mohamad', 'Tempo Publishing', 2011, 10, 90000.00, ''),
('KTG010', 'Teori Hukum: Strategi Tertib Hukum', 'Prof. Dr. Satjipto Rahardjo', 'Genta Publishing', 2010, 9, 78000.00, ''),
('KTG010', 'Demokrasi di Indonesia: Kegagalan dan Masa Depan', 'Anies Baswedan', 'Mizan', 2013, 14, 65000.00, ''),
('KTG010', 'International Law', 'Malcolm N. Shaw', 'Cambridge University Press', 2017, 4, 620000.00, ''),
('KTG010', 'Sistem Hukum Indonesia', 'Dr. Sahnan', 'Pustaka Bangsa', 2016, 12, 72000.00, '');

-- KTG011: Seni & Fotografi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG011', 'The Story of Art', 'E.H. Gombrich', 'Phaidon Press', 1950, 5, 540000.00, ''),
('KTG011', 'Komposisi Fotografi untuk Pemula', 'Arbain Rambey', 'Elex Media Komputindo', 2015, 12, 85000.00, ''),
('KTG011', 'Understanding Exposure', 'Bryan Peterson', 'Amphoto Books', 2016, 8, 260000.00, ''),
('KTG011', 'Seni Rupa Modern Indonesia', 'Sanento Yuliman', 'Dewan Kesenian Jakarta', 2011, 6, 120000.00, ''),
('KTG011', 'Kamera DSLR Itu Mudah', 'Jubilee Enterprise', 'Elex Media Komputindo', 2017, 15, 68000.00, ''),
('KTG011', 'Ways of Seeing', 'John Berger', 'Penguin Books', 1972, 10, 110000.00, ''),
('KTG011', 'Lighting Teknik untuk Fotografi', 'Hadi S.', 'Maxikom', 2018, 11, 55000.00, ''),
('KTG011', 'Steal Like an Artist', 'Austin Kleon', 'Workman Publishing', 2012, 24, 125000.00, ''),
('KTG011', 'Seni Ilustrasi Komtemporer', 'Iwan Z.', 'Pustaka Seni', 2019, 7, 95000.00, ''),
('KTG011', 'The Photographer’s Eye', 'Michael Freeman', 'Ilex Press', 2007, 9, 230000.00, '');

-- KTG012: Komik & Manga
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG012', 'One Piece Vol. 100', 'Eiichiro Oda', 'Elex Media Komputindo', 2022, 50, 45000.00, ''),
('KTG012', 'Naruto Vol. 72', 'Masashi Kishimoto', 'Elex Media Komputindo', 2015, 30, 40000.00, ''),
('KTG012', 'Attack on Titan Vol. 34', 'Hajime Isayama', 'Level Comics', 2021, 25, 45000.00, ''),
('KTG012', 'Demon Slayer Vol. 1', 'Koyoharu Gotouge', 'Elex Media Komputindo', 2020, 40, 42000.00, ''),
('KTG012', 'Detektif Conan Vol. 101', 'Gosho Aoyama', 'Elex Media Komputindo', 2023, 35, 45000.00, ''),
('KTG012', 'Jujutsu Kaisen Vol. 1', 'Gege Akutami', 'Elex Media Komputindo', 2021, 28, 45000.00, ''),
('KTG012', 'Doraemon Vol. 45', 'Fujiko F. Fujio', 'Elex Media Komputindo', 2010, 20, 35000.00, ''),
('KTG012', 'Si Juki the Movie: Panitia Hari Akhir', 'Faza Meonk', 'Elex Media Komputindo', 2017, 15, 65000.00, ''),
('KTG012', 'Tintin di Tibet', 'Herge', 'Gramedia Pustaka Utama', 2008, 12, 85000.00, ''),
('KTG012', 'Slam Dunk Vol. 1', 'Takehiko Inoue', 'Elex Media Komputindo', 2012, 18, 40000.00, '');

-- KTG013: Anak-anak & Parenting
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG013', 'The Whole-Brain Child', 'Daniel J. Siegel', 'Bantam Books', 2011, 12, 145000.00, ''),
('KTG013', 'Kisah 25 Nabi dan Rasul untuk Anak', 'Sayyid Quthb', 'Gema Insani', 2015, 30, 75000.00, ''),
('KTG013', 'Parenting Tanpa Galau', 'Irma Gustiana', 'Bentang Pustaka', 2018, 15, 69000.00, ''),
('KTG013', 'Montessori di Rumah', 'Vidya Dwina', 'Kawan Pustaka', 2019, 20, 98000.00, ''),
('KTG013', 'Buku Pintar Ibu Menyusui', 'dr. Utami Roesli', 'Puspa Swara', 2014, 14, 55000.00, ''),
('KTG013', 'Kumpulan Dongeng Sebelum Tidur', 'Kak Andi', 'Laksana Child', 2017, 22, 60000.00, ''),
('KTG013', 'Ensiklopedia Anak Pintar', 'Tim Widya Utama', 'Widya Cahaya', 2016, 11, 180000.00, ''),
('KTG013', 'Positive Parenting', 'Rebecca Eanes', 'TarcherPerigee', 2016, 10, 135000.00, ''),
('KTG013', 'Seni Mendidik Anak Zaman Now', 'Ayah Edy', 'Noura Books', 2019, 17, 74000.00, ''),
('KTG013', 'Anakku Bukan Milikku', 'Najeela Shihab', 'Noura Books', 2017, 25, 68000.00, '');

-- KTG014: Bahasa & Kamus
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG014', 'Kamus Besar Bahasa Indonesia (KBBI) V', 'Tim Badan Bahasa', 'Balai Pustaka', 2016, 10, 580000.00, ''),
('KTG014', 'Kamus Inggris-Indonesia / Indonesia-Inggris', 'John M. Echols', 'Gramedia Pustaka Utama', 2014, 40, 150000.00, ''),
('KTG014', 'English Grammar in Use', 'Raymond Murphy', 'Cambridge University Press', 2019, 25, 290000.00, ''),
('KTG014', 'Tata Bahasa Baku Bahasa Indonesia', 'Moeliono, et al.', 'Balai Pustaka', 2017, 15, 120000.00, ''),
('KTG014', 'Kamus Saku Bahasa Jepang', 'Tim Sakura', 'GagasMedia', 2018, 20, 48000.00, ''),
('KTG014', 'Mastering TOEFL Test', 'Tim TOEFL Indonesia', 'Edoo Media', 2020, 30, 135000.00, ''),
('KTG014', 'Kamus Idiom Bahasa Inggris', 'Pius Abdillah', 'Arkola', 2013, 14, 55000.00, ''),
('KTG014', 'Lancar Bahasa Arab dari Nol', 'Ustadz Mas\'ud', 'Divapress', 2016, 18, 65000.00, ''),
('KTG014', 'Kamus Saku Bahasa Korea', 'Yong-He Shin', 'Gramedia Pustaka Utama', 2015, 22, 52000.00, ''),
('KTG014', 'Pedoman Umum Ejaan Bahasa Indonesia (PUEBI)', 'Tim Redaksi Pustaka', 'Pustaka Setia', 2016, 50, 25000.00, '');

-- KTG015: Kuliner & Resep Makanan
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG015', 'Koleksi Resep Masakan Indonesia Populer', 'Siswa Suryanto', 'Gramedia Pustaka Utama', 2015, 15, 95000.00, ''),
('KTG015', 'Baking Demystified: Buku Kue Komplit', 'Fatmah Bahalwan', 'Kawan Pustaka', 2018, 12, 140000.00, ''),
('KTG015', '30 Menu Masakan Sehari-hari', 'Siti Fatimah', 'Demedia Pustaka', 2017, 25, 55000.00, ''),
('KTG015', 'Resep MPASI Sehat Bayi Lahir', 'dr. Meta Hanindita', 'Gramedia Pustaka Utama', 2019, 30, 85000.00, ''),
('KTG015', 'Seni Menikmati Kopi Tradisional', 'Tony Wahid', 'Agromedia', 2016, 11, 78000.00, ''),
('KTG015', 'Jajanan Pasar Legendaris', 'Tim NCC', 'Kawan Pustaka', 2014, 20, 65000.00, ''),
('KTG015', 'The Food Lab: Better Home Cooking Through Science', 'J. Kenji López-Alt', 'W. W. Norton', 2015, 5, 520000.00, ''),
('KTG015', 'Diet Kenyang ala Dewi Hughes', 'Dewi Hughes', 'Gramedia Pustaka Utama', 2017, 18, 88000.00, ''),
('KTG015', 'Masakan Padang Autentik', 'Uni Zal', 'Demedia', 2016, 14, 48000.00, ''),
('KTG015', 'Buku Resep Pastry & Bakery Klasik', 'Chef Juna', 'Noura Books', 2020, 8, 175000.00, '');

-- KTG016: Sastra & Puisi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG016', 'Hujan Bulan Juni', 'Sapardi Djoko Damono', 'Grasindo', 1994, 20, 60000.00, ''),
('KTG016', 'Aku Ini Binatang Jalang', 'Chairil Anwar', 'Gramedia Pustaka Utama', 1986, 15, 65000.00, ''),
('KTG016', 'Melihat Api Bekerja', 'Maan Mansyur', 'Gramedia Pustaka Utama', 2015, 12, 58000.00, ''),
('KTG016', 'Nyanyian Akar Rumput', 'Wiji Thukul', 'Gramedia Pustaka Utama', 2014, 10, 70000.00, ''),
('KTG016', 'Saman', 'Ayu Utami', 'Kepustakaan Populer Gramedia', 1998, 14, 75000.00, ''),
('KTG016', 'Ronggeng Dukuh Paruk', 'Ahmad Tohari', 'Gramedia Pustaka Utama', 1982, 18, 110000.00, ''),
('KTG016', 'Tenggelamnya Kapal Van Der Wijck', 'HAMKA', 'Bulan Bintang', 1938, 25, 68000.00, ''),
('KTG016', 'Buku Puisi Tidak Ada New York Hari Ini', 'Maan Mansyur', 'Gramedia Pustaka Utama', 2016, 22, 62000.00, ''),
('KTG016', 'Duka-Mu Abadi', 'Sapardi Djoko Damono', 'Gramedia Pustaka Utama', 2017, 11, 55000.00, ''),
('KTG016', 'Robohnya Surau Kami', 'A.A. Navis', 'Gramedia Pustaka Utama', 1956, 13, 50000.00, '');

-- KTG017: Traveling & Geografi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG017', 'The Naked Traveler 1', 'Trinity', 'B-First', 2007, 25, 68000.00, ''),
('KTG017', 'Atlas Dunia Lengkap Kontemporer', 'Tim Geografi', 'Gramedia Pustaka Utama', 2018, 10, 195000.00, ''),
('KTG017', 'Garis Batas: Perjalanan di Asia Tengah', 'Agustinus Wibowo', 'Gramedia Pustaka Utama', 2011, 14, 98000.00, ''),
('KTG017', 'Titik Nol: Makna Sebuah Perjalanan', 'Agustinus Wibowo', 'Gramedia Pustaka Utama', 2013, 16, 110000.00, ''),
('KTG017', 'Lonely Planet: Indonesia Guide', 'Lonely Planet', 'Lonely Planet', 2019, 8, 380000.00, ''),
('KTG017', 'Ransel Mini Keliling Eropa', 'Claudia Kaunang', 'Gramedia Pustaka Utama', 2015, 12, 75000.00, ''),
('KTG017', 'Geografi Regional Indonesia', 'Prof. Dr. Sumardi', 'Rajawali Pers', 2014, 7, 85000.00, ''),
('KTG017', 'Backpacking Keliling Jepang Baru', 'Asuka K.', 'GagasMedia', 2017, 20, 88000.00, ''),
('KTG017', 'Jejak Langkah Petualang Nusantara', 'Riyanni Djangkaru', 'Bentang Pustaka', 2014, 11, 72000.00, ''),
('KTG017', 'Selimut Debu', 'Agustinus Wibowo', 'Gramedia Pustaka Utama', 2010, 15, 90000.00, '');

-- KTG018: Edukasi & Buku Sekolah
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG018', 'Matematika SMA Kelas X Kurikulum Merdeka', 'Kemendikbud', 'Balai Pustaka', 2022, 50, 45000.00, ''),
('KTG018', 'Fisika untuk SMA/MA Kelas XI', 'Marthen Kanginan', 'Erlangga', 2016, 30, 145000.00, ''),
('KTG018', 'Biologi Jilid 1 untuk SMA', 'Irnaningtyas', 'Erlangga', 2016, 25, 150000.00, ''),
('KTG018', 'Kimia Dasar Universitas Edisi 3', 'Raymond Chang', 'Erlangga', 2005, 15, 280000.00, ''),
('KTG018', 'Buku Wangsit SBMPTN Saintek', 'Tim Wangsit', 'Wangsit Education', 2021, 40, 185000.00, ''),
('KTG018', 'Pedoman Metodologi Penelitian Kualitatif', 'Prof. Dr. Sugiyono', 'Alfabeta', 2017, 35, 95000.00, ''),
('KTG018', 'Sosiologi untuk SMA Kelas XII', 'Kun Maryati', 'Erlangga', 2016, 20, 120000.00, ''),
('KTG018', 'Metode Statistika Dasar', 'Prof. Dr. Sudjana', 'Tarsito', 2005, 14, 85000.00, ''),
('KTG018', 'Sejarah Indonesia untuk SMA Kelas XI', 'Kemendikbud', 'Balai Pustaka', 2021, 45, 42000.00, ''),
('KTG018', 'RPAL Lengkap untuk SD', 'Tim Guru Pintar', 'Wahyu Media', 2015, 60, 38000.00, '');

-- KTG019: Filsafat & Pemikiran
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG019', 'Dunia Sophie (Sophie\'s World)', 'Jostein Gaarder', 'Mizan', 1991, 20, 135000.00, ''),
('KTG019', 'Filosofi Teras (Stoikisme)', 'Henry Manampiring', 'Kompas', 2018, 45, 98000.00, ''),
('KTG019', 'Thus Spoke Zarathustra', 'Friedrich Nietzsche', 'Ernst Schmeitzner', 1883, 6, 140000.00, ''),
('KTG019', 'Critique of Pure Reason', 'Immanuel Kant', 'Hartknoch', 1781, 4, 320000.00, ''),
('KTG019', 'Madilog', 'Tan Malaka', 'Pusat Data Purba', 1943, 15, 110000.00, ''),
('KTG019', 'Filsafat Hukum: Teori dan Praktik', 'Prof. Dr. Sukarno', 'Rajawali Pers', 2015, 9, 89000.00, ''),
('KTG019', 'The Myth of Sisyphus', 'Albert Camus', 'Gallimard', 1942, 8, 95000.00, ''),
('KTG019', 'Sejarah Filsafat Barat', 'Bertrand Russell', 'Pustaka Pelajar', 2002, 7, 210000.00, ''),
('KTG019', 'Filsafat Ilmu Dasar Utama', 'Jujun S. Suriasumantri', 'Pustaka Sinar Harapan', 2009, 14, 78000.00, ''),
('KTG019', 'Beyond Good and Evil', 'Friedrich Nietzsche', 'C. G. Naumann', 1886, 5, 125000.00, '');

-- KTG020: Misteri & Thriller
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG020', 'The Da Vinci Code', 'Dan Brown', 'Doubleday', 2003, 15, 115000.00, ''),
('KTG020', 'Sherlock Holmes: Studi Merah Darah', 'Sir Arthur Conan Doyle', 'Gramedia Pustaka Utama', 2010, 20, 65000.00, ''),
('KTG020', 'And Then There Were None (Lalu Semuanya Lenyap)', 'Agatha Christie', 'Collins Crime Club', 1939, 25, 72000.00, ''),
('KTG020', 'Angels & Demons', 'Dan Brown', 'Pocket Books', 2000, 14, 110000.00, ''),
('KTG020', 'Gone Girl', 'Gillian Flynn', 'Crown Publishing', 2012, 11, 125000.00, ''),
('KTG020', 'The Girl with the Dragon Tattoo', 'Stieg Larsson', 'Norstedts Förlag', 2005, 9, 140000.00, ''),
('KTG020', 'Murder on the Orient Express', 'Agatha Christie', 'Collins Crime Club', 1934, 18, 68000.00, ''),
('KTG020', 'Origin', 'Dan Brown', 'Doubleday', 2017, 13, 135000.00, ''),
('KTG020', 'Katarsis', 'Anastasia Aemilia', 'Gramedia Pustaka Utama', 2013, 10, 60000.00, ''),
('KTG020', 'The Silent Patient', 'Alex Michaelides', 'Celadon Books', 2019, 16, 118000.00, '');

-- KTG021: Fantasi & Sci-Fi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG021', 'Harry Potter dan Batu Bertuah', 'J.K. Rowling', 'Gramedia Pustaka Utama', 2000, 30, 145000.00, ''),
('KTG021', 'The Lord of the Rings: Sembilan Pembawa Cincin', 'J.R.R. Tolkien', 'Gramedia Pustaka Utama', 2002, 15, 195000.00, ''),
('KTG021', 'The Hobbit', 'J.R.R. Tolkien', 'George Allen & Unwin', 1937, 12, 120000.00, ''),
('KTG021', 'Dune (Gumuk Pasir)', 'Frank Herbert', 'Chilton Books', 1965, 10, 210000.00, ''),
('KTG021', 'Percy Jackson & The Olympians: Pencuri Petir', 'Rick Riordan', 'Mizan Fantasi', 2008, 18, 89000.00, ''),
('KTG021', 'The Chronicles of Narnia: Singa, Penyihir, dan Lemari', 'C.S. Lewis', 'Gramedia Pustaka Utama', 2005, 22, 85000.00, ''),
('KTG021', 'Ready Player One', 'Ernest Cline', 'Crown Publishing', 2011, 8, 135000.00, ''),
('KTG021', 'Supernova: Ksatria, Puteri, dan Bintang Jatuh', 'Dee Lestari', 'Truedee Books', 2001, 14, 90000.00, ''),
('KTG021', 'The Hunger Games', 'Suzanne Collins', 'Scholastic Press', 2008, 25, 95000.00, ''),
('KTG021', 'Neuromancer', 'William Gibson', 'Ace Books', 1984, 5, 160000.00, '');

-- KTG022: Psikologi & Hubungan
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG022', 'Thinking, Fast and Slow', 'Daniel Kahneman', 'Farrar, Straus and Giroux', 2011, 12, 220000.00, ''),
('KTG022', 'Man\'s Search for Meaning', 'Viktor E. Frankl', 'Beacon Press', 1946, 20, 85000.00, ''),
('KTG022', 'The Five Love Languages', 'Gary Chapman', 'Moody Publishers', 1992, 18, 90000.00, ''),
('KTG022', 'Psikologi Komunikasi', 'Jalaluddin Rakhmat', 'Remaja Rosdakarya', 2007, 14, 88000.00, ''),
('KTG022', 'Men Are from Mars, Women Are from Venus', 'John Gray', 'HarperCollins', 1992, 15, 110000.00, ''),
('KTG022', 'Emotional Intelligence', 'Daniel Goleman', 'Bantam Books', 1995, 17, 135000.00, ''),
('KTG022', 'The Interpretation of Dreams', 'Sigmund Freud', 'Franz Deuticke', 1899, 6, 175000.00, ''),
('KTG022', 'Quiet: The Power of Introverts', 'Susan Cain', 'Crown Publishing', 2012, 22, 145000.00, ''),
('KTG022', 'Seni Memahami Kekasih', 'Dr. Fahruddin Faiz', 'Mizan', 2020, 25, 68000.00, ''),
('KTG022', 'Buku Pengantar Psikologi Umum', 'Sarlito W. Sarwono', 'Rajawali Pers', 2010, 11, 79000.00, '');

-- KTG023: Sosial & Antropologi
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG023', 'The Tipping Point', 'Malcolm Gladwell', 'Little, Brown', 2000, 15, 125000.00, ''),
('KTG023', 'Pengantar Antropologi jilid 1', 'Koentjaraningrat', 'Rineka Cipta', 2009, 14, 85000.00, ''),
('KTG023', 'Outliers: Kisah di Balik Sukses', 'Malcolm Gladwell', 'Little, Brown', 2008, 20, 130000.00, ''),
('KTG023', 'Imagined Communities', 'Benedict Anderson', 'Verso', 1983, 8, 145000.00, ''),
('KTG023', 'Struktur Sosial Masyarakat Indonesia', 'Prof. Dr. Soerjono Soekanto', 'Rajawali Pers', 2012, 11, 95000.00, ''),
('KTG023', 'Suicide (Bunuh Diri: Studi Sosiologi)', 'Emile Durkheim', 'Free Press', 1951, 5, 160000.00, ''),
('KTG023', 'Das Kapital Edisi Ringkas', 'Karl Marx', 'Pustaka Pelajar', 2010, 7, 120000.00, ''),
('KTG023', 'Masyarakat Utama Tradisional', 'Selo Soemardjan', 'Balai Pustaka', 1980, 6, 75000.00, ''),
('KTG023', 'Foucault: Arkeologi Pengetahuan', 'Michel Foucault', 'Pustaka Pelajar', 2012, 9, 92000.00, ''),
('KTG023', 'The Division of Labour in Society', 'Emile Durkheim', 'Free Press', 1893, 4, 185000.00, '');

-- KTG024: Olahraga & Kebugaran
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG024', 'Mamba Mentality: How I Play', 'Kobe Bryant', 'MCD Books', 2018, 10, 380000.00, ''),
('KTG024', 'Buku Pintar Sepakbola Dasar', 'Tim PSSI', 'Pastel Books', 2016, 15, 65000.00, ''),
('KTG024', 'Panduan Kebugaran dan Fitness Rumah', 'Ade Rai', 'Kawan Pustaka', 2015, 20, 85000.00, ''),
('KTG024', 'Yoga untuk Pemula Sehat', 'Pujiastuti Sindhu', 'Qanita', 2014, 12, 98000.00, ''),
('KTG024', 'Fisiologi Olahraga Klinik', 'Dr. Sukadi', 'EGC', 2012, 8, 140000.00, ''),
('KTG024', 'Born to Run', 'Christopher McDougall', 'Knopf', 2009, 11, 135000.00, ''),
('KTG024', 'Manajemen Olahraga Modern', 'Dr. H. Harsuki', 'Rajawali Pers', 2013, 9, 88000.00, ''),
('KTG024', 'Nutrisi Atlit Berprestasi', 'dr. Samuel Oetoro', 'Gramedia Pustaka Utama', 2017, 14, 75000.00, ''),
('KTG024', 'Buku Dasar-dasar Atletik', 'Eddy Purnomo', 'UNY Press', 2011, 18, 55000.00, ''),
('KTG024', 'The Fitness Mindset', 'Brian Keane', 'Rethink Press', 2017, 13, 120000.00, '');

-- KTG025: Arsitektur & Desain
INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar) VALUES
('KTG025', 'The Architecture of Happiness', 'Alain de Botton', 'Pantheon Books', 2006, 6, 185000.00, ''),
('KTG025', 'Dasar-dasar Desain Grafis', 'Hendratman', 'Informatika', 2017, 15, 95000.00, ''),
('KTG025', 'Design of Everyday Things', 'Don Norman', 'Basic Books', 1988, 10, 240000.00, ''),
('KTG025', 'Arsitektur Rumah Minimalis Tropis', 'Imbuh S.', 'Griya Kreasi', 2016, 12, 78000.00, ''),
('KTG025', 'Thinking Architecture', 'Peter Zumthor', 'Birkhäuser', 1998, 4, 390000.00, ''),
('KTG025', 'Prinsip-prinsip Desain Interior', 'Francis D.K. Ching', 'Erlangga', 2011, 9, 280000.00, ''),
('KTG025', 'Wastu Citra: Pengantar Arsitektur', 'Y.B. Mangunwijaya', 'Gramedia Pustaka Utama', 1988, 14, 110000.00, ''),
('KTG025', 'Grid Systems in Graphic Design', 'Josef Müller-Brockmann', 'Niggli', 1981, 7, 450000.00, ''),
('KTG025', 'Sejarah Arsitektur Dunia', 'Prof. Dr. Gunawan', 'Pustaka Utama', 2015, 5, 160000.00, ''),
('KTG025', 'Seni Tata Ruang Kota Klasik', 'Ir. Shirley L.', 'Andi Offset', 2014, 11, 85000.00, '');

-- 1. MEMBUAT TABEL CART (KERANJANG)
CREATE TABLE cart (
    cart_id VARCHAR(50) PRIMARY KEY,
    user_id VARCHAR(20),
    id_buku INT,
    quantity INT DEFAULT 1,
    CONSTRAINT fk_cart_user FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    CONSTRAINT fk_cart_buku FOREIGN KEY (id_buku) REFERENCES buku(id_buku) ON DELETE CASCADE
);

-- 2. MEMBUAT TABEL ORDERS (REKAP PESANAN)
CREATE TABLE orders (
    order_id VARCHAR(50) PRIMARY KEY,
    user_id VARCHAR(20),
    total_amount DECIMAL(10,2) NOT NULL,
    status VARCHAR(20) DEFAULT 'completed',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_orders_user FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);
ALTER TABLE buku ADD sinopsis TEXT;

-- 3. MEMBUAT TABEL ORDER_ITEMS (DETAIL BARANG YANG DIBELI)
CREATE TABLE order_items (
    id_item INT AUTO_INCREMENT PRIMARY KEY,
    order_id VARCHAR(50),
    id_buku INT,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_items_order FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    CONSTRAINT fk_items_buku FOREIGN KEY (id_buku) REFERENCES buku(id_buku) ON DELETE SET NULL
);

-- 4. MEMBUAT TABEL RATINGS (RATING BUKU)
CREATE TABLE ratings (
    rating_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(20),
    id_buku INT,
    score INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_ratings_user FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    CONSTRAINT fk_ratings_buku FOREIGN KEY (id_buku) REFERENCES buku(id_buku) ON DELETE CASCADE
);

select * from kategori;
select * from users;
select * from buku;
select * from orders;

-- run ini untuk reset tabel buku (hapus dummy data yg lama baru insert lagi data buku yg baru)
-- 1. Matikan pengecekan relasi Foreign Key untuk sementara waktu
SET FOREIGN_KEY_CHECKS = 0;

-- 2. Bersihkan tabel anak yang merujuk ke tabel buku agar data tidak korup/gantung
TRUNCATE TABLE cart;
TRUNCATE TABLE order_items;
TRUNCATE TABLE ratings;

-- 3. Kosongkan tabel buku sekaligus mereset AUTO_INCREMENT ke angka 1
TRUNCATE TABLE buku;

-- 4. Hidupkan kembali pengecekan relasi Foreign Key demi keamanan database
SET FOREIGN_KEY_CHECKS = 1;