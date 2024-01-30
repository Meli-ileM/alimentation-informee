-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Hôte : 127.0.0.1:3306
-- Généré le : mar. 30 jan. 2024 à 13:54
-- Version du serveur : 8.2.0
-- Version de PHP : 8.2.13

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données : `aql`
--

-- --------------------------------------------------------

--
-- Structure de la table `admin`
--

DROP TABLE IF EXISTS `admin`;
CREATE TABLE IF NOT EXISTS `admin` (
  `id_adm` int NOT NULL AUTO_INCREMENT,
  `nom_adm` varchar(50) NOT NULL,
  `email` varchar(128) NOT NULL,
  `motdepass` varchar(256) NOT NULL,
  PRIMARY KEY (`id_adm`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Déchargement des données de la table `admin`
--

INSERT INTO `admin` (`id_adm`, `nom_adm`, `email`, `motdepass`) VALUES
(1, 'admin', 'admin@example.com', 'scrypt:32768:8:1$XcFYegOacLzSDCkv$b53ff792c4faf7308e1dfe2b587e04e13d37318ebdefdb06d71c5d9d5affb2a1d279cc7092c7efd4d4be75f666bd7b26188a727842018a7bba6caa0a3a369a82');

-- --------------------------------------------------------

--
-- Structure de la table `produit`
--

DROP TABLE IF EXISTS `produit`;
CREATE TABLE IF NOT EXISTS `produit` (
  `id_prod` int NOT NULL AUTO_INCREMENT,
  `nom_prod` varchar(256) NOT NULL,
  `description` varchar(256) NOT NULL,
  `composant` varchar(256) NOT NULL,
  `pointpositif` varchar(256) NOT NULL,
  `pointnegatif` varchar(256) NOT NULL,
  `image` varchar(255) NOT NULL,
  PRIMARY KEY (`id_prod`)
) ENGINE=MyISAM AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Déchargement des données de la table `produit`
--

INSERT INTO `produit` (`id_prod`, `nom_prod`, `description`, `composant`, `pointpositif`, `pointnegatif`, `image`) VALUES
(10, 'Biscuits BIMO', 'se dégustent au petit-déjeuner ', 'Farine, Sucre, Matières grasses végétales, lactosérum, Poudre de lait, Extrait de malt, Agent levant : Bicarbonate d’acide d’ammonium SIN 503(ii), bicarbonate d’acide de sodium SIN500 (ii), Pyrophosphate de sodium SIN 450(i), Sel, Emulsifiant : Lécithine S', 'Sel en faible quantité (0,00035%)', 'Matières grasse en quantité élevée ( 26,3%), acides graces saturées en quantités elevées(11,5%), Sucres en quantité élevée (27%) ', 'bimo.png'),
(11, 'Berkoukes', 'couscous à gros grain', 'Sel, Eau, Semoule, Farine.', 'VALEUR AU QUOTIDIEN : Consistant et riche en fibres, le berkoukes se cuisine avec toutes sortes de légumes et d\'épices aux vertus médicinales comme l\'origan ou le thym.  Faible teneur en lipides (1,5g/100g), Bonne source de protéines (13g/100g)', 'Élevée en glucides (75g/100g), Valeur énergétique élevée (355Kcal/100g).', 'barkoukes.png'),
(14, 'Prod4', 'produit', 'a', 'd', 'fd', 'sol.jpg'),
(13, 'le lait - candia', 'goût doux et facile à digérer', 'Eau, poudres de lait (entier et écrémé)', 'Faible en matières grasses (1,5 g/100 g), Faible en acides gras saturés (1 g/100 g), Sans sucres ajoutés, Source de protéines (3 g/100 g) et de calcium (120 mg/100 g), Faible en sel (0,1 g/100 g).', 'Faible en apport énergétique (45 kcal/100 g), Absence de fibres alimentaires, Ne contribue pas aux apports de fruits, légumes, noix, et huiles.', 'lait-candia.jpg');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
