-- phpMyAdmin SQL Dump
-- version 5.0.2
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 09 Jan 2026 pada 11.15
-- Versi server: 10.4.32-MariaDB
-- Versi PHP: 7.4.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `pertambangan2`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `checklistunit`
--

CREATE TABLE `checklistunit` (
  `Id` int(11) NOT NULL,
  `ListUnit` varchar(100) NOT NULL,
  `operator_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `checklistunit`
--

INSERT INTO `checklistunit` (`Id`, `ListUnit`, `operator_id`) VALUES
(3, 'Cek Level Oli Mesin', 6),
(4, 'Periksa Tekanan Ban', 11),
(5, 'Cek Kebersihan Radiator dan air pendingin', 7),
(6, 'Periksa Rem dan lampu utama', 9);

-- --------------------------------------------------------

--
-- Struktur dari tabel `hauling`
--

CREATE TABLE `hauling` (
  `id` int(11) NOT NULL,
  `Loading` varchar(100) DEFAULT NULL,
  `Dumping` varchar(100) DEFAULT NULL,
  `LokasiLoading` varchar(100) DEFAULT NULL,
  `LokasiHauling` varchar(100) DEFAULT NULL,
  `Waktu` datetime DEFAULT NULL,
  `operator_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `hauling`
--

INSERT INTO `hauling` (`id`, `Loading`, `Dumping`, `LokasiLoading`, `LokasiHauling`, `Waktu`, `operator_id`) VALUES
(17, 'Loading Point A', 'Dumping Area 1', 'Pit A Block 1', 'Disposal Area Utara', '2026-01-07 17:03:40', 6),
(18, 'Loading Point B', 'Dumping Area 2', 'Pit B Block 3', 'Disposal Area Selatan', '2026-01-31 11:00:46', 7),
(19, 'Loading Point C', 'Dumping Area 3', 'Pit C Block 5', 'Disposal Area Utara', '2026-01-04 20:06:48', 10);

-- --------------------------------------------------------

--
-- Struktur dari tabel `operator`
--

CREATE TABLE `operator` (
  `ID` int(11) NOT NULL,
  `nama` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `operator`
--

INSERT INTO `operator` (`ID`, `nama`) VALUES
(6, 'Budi Santoso'),
(7, 'Ahmad Fauzi'),
(9, 'Siti Rahayu'),
(10, 'Budi Sosilo'),
(11, 'Eko Wahyudi');

-- --------------------------------------------------------

--
-- Struktur dari tabel `troubleunit`
--

CREATE TABLE `troubleunit` (
  `id` int(11) NOT NULL,
  `keteranganUnit` text DEFAULT NULL,
  `operator_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `troubleunit`
--

INSERT INTO `troubleunit` (`id`, `keteranganUnit`, `operator_id`) VALUES
(2, 'Mesin mati mendadak saat operasi, kemungkinan masalah pada sistem bahan bakar atau alternator bermasalah', 6),
(3, 'Ban depan kanan bocor, ditemukan paku di tapak ban, perlu diganti dengan ban cadangan', 7),
(4, 'Lampu sein kiri tidak berfungsi, kemungkinan fuse putus atau lampu sudah rusak', 10);

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `checklistunit`
--
ALTER TABLE `checklistunit`
  ADD PRIMARY KEY (`Id`),
  ADD KEY `operator_id` (`operator_id`);

--
-- Indeks untuk tabel `hauling`
--
ALTER TABLE `hauling`
  ADD PRIMARY KEY (`id`),
  ADD KEY `operator_id` (`operator_id`);

--
-- Indeks untuk tabel `operator`
--
ALTER TABLE `operator`
  ADD PRIMARY KEY (`ID`);

--
-- Indeks untuk tabel `troubleunit`
--
ALTER TABLE `troubleunit`
  ADD PRIMARY KEY (`id`),
  ADD KEY `operator_id` (`operator_id`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `checklistunit`
--
ALTER TABLE `checklistunit`
  MODIFY `Id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT untuk tabel `hauling`
--
ALTER TABLE `hauling`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT untuk tabel `operator`
--
ALTER TABLE `operator`
  MODIFY `ID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT untuk tabel `troubleunit`
--
ALTER TABLE `troubleunit`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `checklistunit`
--
ALTER TABLE `checklistunit`
  ADD CONSTRAINT `checklistunit_ibfk_1` FOREIGN KEY (`operator_id`) REFERENCES `operator` (`ID`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Ketidakleluasaan untuk tabel `hauling`
--
ALTER TABLE `hauling`
  ADD CONSTRAINT `hauling_ibfk_1` FOREIGN KEY (`operator_id`) REFERENCES `operator` (`ID`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Ketidakleluasaan untuk tabel `troubleunit`
--
ALTER TABLE `troubleunit`
  ADD CONSTRAINT `troubleunit_ibfk_1` FOREIGN KEY (`operator_id`) REFERENCES `operator` (`ID`) ON DELETE SET NULL ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
