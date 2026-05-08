-- MySQL dump 10.13  Distrib 8.0.44, for macos15 (arm64)
--
-- Host: 127.0.0.1    Database: vendorecommerce
-- ------------------------------------------------------
-- Server version	8.0.45

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `addresses`
--

DROP TABLE IF EXISTS `addresses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `addresses` (
  `address_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `receiver_name` varchar(100) NOT NULL,
  `contact_number` varchar(20) NOT NULL,
  `address_line1` varchar(255) NOT NULL,
  `address_line2` varchar(255) DEFAULT NULL,
  `city` varchar(100) NOT NULL,
  `state` varchar(100) NOT NULL,
  `zip_code` varchar(20) NOT NULL,
  `address_type` enum('home','office') DEFAULT 'home',
  `is_default` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`address_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `addresses_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `addresses`
--

LOCK TABLES `addresses` WRITE;
/*!40000 ALTER TABLE `addresses` DISABLE KEYS */;
INSERT INTO `addresses` VALUES (1,6,'wdiodao jfsalegolnw','1717394339','lemon street','12','lancaster','Pennsylvania','17603','home',0),(2,6,'wdiodao jfsalegolnw','1717394339','lemon street','12','lancaster','Pennsylvania','17603','office',0),(3,3,'john nolan','1717394339','chicken street','12','lancaster','CSET','17601','office',0),(5,3,'wdiodao jfsalegolnw','1717394339','lemon street','12','lancaster','Pennsylvania','17603','home',1),(6,1,'wdiodao jfsalegolnw','1717394339','lemon street','12','lancaster','Pennsylvania','17603','home',0),(7,8,'wdiodao jfsalegolnw','1717394339','lemon street','12','lancaster','Pennsylvania','17603','home',1),(8,8,'jswqowod','7172903827','orange street','19','CSET','Pennsylvania','17609','office',0);
/*!40000 ALTER TABLE `addresses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cart`
--

DROP TABLE IF EXISTS `cart`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cart` (
  `cart_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `product_id` int NOT NULL,
  `quantity` int DEFAULT '1',
  `color` varchar(50) DEFAULT NULL,
  `size` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`cart_id`),
  KEY `user_id` (`user_id`),
  KEY `product_id` (`product_id`),
  CONSTRAINT `cart_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `cart_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`product_id`)
) ENGINE=InnoDB AUTO_INCREMENT=49 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cart`
--

LOCK TABLES `cart` WRITE;
/*!40000 ALTER TABLE `cart` DISABLE KEYS */;
/*!40000 ALTER TABLE `cart` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `interactions`
--

DROP TABLE IF EXISTS `interactions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `interactions` (
  `interaction_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `product_id` int DEFAULT NULL,
  `line_item_id` int DEFAULT NULL,
  `type` enum('review','complaint','order') NOT NULL,
  `rating` int DEFAULT NULL,
  `description` text,
  `image_url` varchar(255) DEFAULT NULL,
  `demand` enum('return','refund','warranty') DEFAULT NULL,
  `status` enum('pending','rejected','confirmed','processing','complete') DEFAULT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `review_date` datetime DEFAULT CURRENT_TIMESTAMP,
  `title` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`interaction_id`),
  KEY `user_id` (`user_id`),
  KEY `product_id` (`product_id`),
  KEY `line_item_id` (`line_item_id`),
  CONSTRAINT `interactions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `interactions_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`product_id`),
  CONSTRAINT `interactions_ibfk_3` FOREIGN KEY (`line_item_id`) REFERENCES `line_items` (`line_item_id`),
  CONSTRAINT `interactions_chk_1` CHECK (((`rating` >= 1) and (`rating` <= 5)))
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `interactions`
--

LOCK TABLES `interactions` WRITE;
/*!40000 ALTER TABLE `interactions` DISABLE KEYS */;
INSERT INTO `interactions` VALUES (4,6,14,NULL,'order',NULL,NULL,NULL,NULL,'pending','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(5,6,15,NULL,'order',NULL,NULL,NULL,NULL,'pending','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(6,6,22,NULL,'order',NULL,NULL,NULL,NULL,'pending','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(7,6,14,NULL,'review',5,'best laptop ever!!','default_review.jpg',NULL,'complete','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(8,1,14,21,'complaint',NULL,'i just want a refund',NULL,'refund','rejected','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(9,6,14,NULL,'review',3,'it a average laptop to me','default_review.jpg',NULL,'complete','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(10,6,14,NULL,'review',1,'it was not good at all','default_review.jpg',NULL,'complete','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(11,8,15,25,'complaint',NULL,'i need that refund please',NULL,'refund','processing','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(12,6,14,NULL,'review',5,'so cool','default_review.jpg',NULL,'complete','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(13,6,14,NULL,'review',3,'it alright','default_review.jpg',NULL,'complete','2026-05-06 09:16:38','2026-05-06 09:17:55',NULL),(15,1,14,27,'complaint',NULL,'testing testing',NULL,'return','pending','2026-05-07 10:18:28','2026-05-07 10:18:28','item came broken');
/*!40000 ALTER TABLE `interactions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `line_items`
--

DROP TABLE IF EXISTS `line_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `line_items` (
  `line_item_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `product_id` int NOT NULL,
  `total_price` decimal(10,2) DEFAULT NULL,
  `quantity` int NOT NULL DEFAULT '1',
  `color` varchar(50) DEFAULT NULL,
  `size` varchar(50) DEFAULT NULL,
  `price_at_purchase` decimal(10,2) DEFAULT NULL,
  `status` enum('cart','pending','confirmed','handed to delivery partner','shipped','cancelled') DEFAULT 'cart',
  `order_date` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`line_item_id`),
  KEY `user_id` (`user_id`),
  KEY `product_id` (`product_id`),
  CONSTRAINT `line_items_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `line_items_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`product_id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `line_items`
--

LOCK TABLES `line_items` WRITE;
/*!40000 ALTER TABLE `line_items` DISABLE KEYS */;
INSERT INTO `line_items` VALUES (16,6,15,20.00,1,'Black','Standard',20.00,'pending','2026-04-28 08:20:34'),(20,3,25,50.00,1,'Gold','L',50.00,'pending','2026-04-28 21:20:09'),(21,1,14,1200.00,1,'Silver','15-inch',1200.00,'pending','2026-05-03 18:28:04'),(22,1,22,10.00,1,'White','2-meter',10.00,'pending','2026-05-03 23:57:40'),(23,1,16,60.00,1,'Black','Adjustable',60.00,'pending','2026-05-03 23:57:40'),(24,8,14,1200.00,1,'Silver','15-inch',1200.00,'shipped','2026-05-04 08:20:50'),(25,8,15,20.00,1,'Black','Standard',20.00,'pending','2026-05-04 08:21:11'),(26,1,25,50.00,1,NULL,'XL',50.00,'pending','2026-05-05 23:34:38'),(27,1,14,1200.00,1,'Silver','15-inch',1200.00,'pending','2026-05-06 10:49:18'),(28,3,25,100.00,1,NULL,'XL',100.00,'pending','2026-05-08 08:53:40'),(29,3,25,100.00,1,NULL,'XL',100.00,'pending','2026-05-08 08:55:44'),(30,3,23,50.00,1,NULL,NULL,50.00,'pending','2026-05-08 08:59:00');
/*!40000 ALTER TABLE `line_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `messages`
--

DROP TABLE IF EXISTS `messages`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `messages` (
  `chat_id` int NOT NULL AUTO_INCREMENT,
  `sender_id` int NOT NULL,
  `recipient_id` int NOT NULL,
  `content` text,
  `image_url` varchar(255) DEFAULT NULL,
  `sent_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`chat_id`),
  KEY `sender_id` (`sender_id`),
  KEY `recipient_id` (`recipient_id`),
  CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `users` (`id`),
  CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`recipient_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `messages`
--

LOCK TABLES `messages` WRITE;
/*!40000 ALTER TABLE `messages` DISABLE KEYS */;
INSERT INTO `messages` VALUES (1,6,3,'is blue available?',NULL,'2026-04-13 07:54:55'),(2,3,6,'only red for now.',NULL,'2026-04-13 07:54:55'),(3,6,1,'status on my refund?',NULL,'2026-04-13 07:54:55'),(4,1,6,'we are currently reviewing it.',NULL,'2026-04-13 07:54:55'),(5,1,6,'not yet',NULL,'2026-05-03 23:56:11'),(6,1,2,'hello',NULL,'2026-05-03 23:56:27'),(7,3,6,'out of stock',NULL,'2026-05-04 08:33:08'),(8,3,2,'hello',NULL,'2026-05-04 08:33:16'),(9,3,2,'efsetsrtgdrg',NULL,'2026-05-08 09:04:39');
/*!40000 ALTER TABLE `messages` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `products`
--

DROP TABLE IF EXISTS `products`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `products` (
  `product_id` int NOT NULL AUTO_INCREMENT,
  `vendor_id` int NOT NULL,
  `title` varchar(255) NOT NULL,
  `description` text,
  `warranty_months` int DEFAULT '0',
  `inventory` int DEFAULT '0',
  `base_price` decimal(10,2) NOT NULL,
  `sale_price` decimal(10,2) DEFAULT NULL,
  `sale_end` datetime DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `color` varchar(50) DEFAULT NULL,
  `size` varchar(20) DEFAULT NULL,
  `image_url` varchar(255) DEFAULT 'default_product.jpg',
  PRIMARY KEY (`product_id`),
  KEY `vendor_id` (`vendor_id`),
  CONSTRAINT `products_ibfk_1` FOREIGN KEY (`vendor_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=35 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `products`
--

LOCK TABLES `products` WRITE;
/*!40000 ALTER TABLE `products` DISABLE KEYS */;
INSERT INTO `products` VALUES (14,3,'Laptop Pro','High performance laptop',12,10,1200.00,1000.00,'2026-05-06 10:34:00','Electronics','Silver, Yellow','15-inch','laptop_pro.jpg'),(15,3,'Wireless Mouse','Ergonomic design',6,50,25.00,20.00,NULL,'Electronics','Black','Standard','wireless_mouse.jpg'),(16,3,'Gaming Headset','Noise cancelling',12,15,80.00,60.00,'2026-05-01 00:00:00','Electronics','Black','Adjustable','gaming_headset.jpg'),(17,4,'Summer Dress','Floral print cotton',0,20,45.00,NULL,NULL,'Apparel','','','download.webp'),(18,4,'Leather Belt','Genuine brown leather',0,30,15.00,10.00,NULL,'Apparel','','','belt.webp'),(19,4,'Winter Jacket','Heavy duty insulation',24,5,150.00,120.00,'2026-04-15 12:00:00','Apparel','','','winterjacket.webp'),(20,5,'Coffee Table','Modern wood finish',0,8,200.00,NULL,NULL,'Home','','','coffeetable.webp'),(21,5,'Desk Lamp','Adjustable brightness',12,40,35.00,NULL,NULL,'Home','','','deaklamp.jpeg'),(22,3,'USB-C Cable','Fast charging 2m',3,100,10.00,NULL,NULL,'Electronics','White','2-meter','usb_cable.jpg'),(23,5,'Wall Clock','Minimalist design',12,11,50.00,NULL,NULL,'Home','','','wallclock.jpeg'),(25,4,'Leather jacket','jacket',NULL,122,100.00,50.00,'2026-04-30 19:27:00','Apparel','','XL, L, S','leatherjacket.jpeg'),(26,3,'AeroGlow Smart Watch','Track your fitness, heart rate, and notifications with this sleek, water-resistant smartwatch.',12,45,129.99,99.99,'2026-12-31 23:59:00','Electronics','Black, Silver','','smartwatch.webp'),(27,3,'Noise-Cancelling Wireless Earbuds','Crystal clear audio with active noise cancellation and a 24-hour battery life charging case.',6,120,89.50,NULL,NULL,'Electronics','White, Black','','earbuds.png'),(28,3,'Ultra-Fast Portable Power Bank','10000mAh portable charger that can charge your phone from 0 to 50% in just 30 minutes.',12,85,45.00,34.99,'2026-06-01 12:00:00','Electronics','Black, Navy','','powerbank.jpeg'),(29,4,'Classic Denim Jacket','Vintage-wash denim jacket perfect for layering. Features reinforced stitching and durable metal buttons.',NULL,30,65.00,NULL,NULL,'Apparel','Blue, Black','S, M, L, XL','denim_jacket.webp'),(30,4,'Breathable Running Sneakers','Lightweight mesh sneakers designed for optimal comfort and performance on the track or the street.',NULL,50,75.00,59.99,'2026-08-15 23:59:00','Apparel','White, Grey, Black','8, 9, 10, 11','sneakers.webp'),(31,4,'Organic Cotton Graphic Tee','Incredibly soft, 100% organic cotton t-shirt featuring a minimalist mountain graphic.',NULL,100,25.00,NULL,NULL,'Apparel','White, Sage, Charcoal','S, M, L','graphic_sneaker.jpeg'),(32,5,'Ceramic Artisan Coffee Mug','Hand-crafted 12oz ceramic mug. Microwave and dishwasher safe with a unique reactive glaze finish.',NULL,60,18.50,NULL,NULL,'Home','Cream, Terracotta, Forest Green','','coffee_mug.jpeg'),(33,5,'Minimalist LED Desk Lamp','Adjustable color temperature and brightness settings with a built-in USB charging port.',24,40,42.00,35.00,'2026-05-30 23:59:00','Home','Matte Black, Brass','','desk_lamp.png'),(34,5,'Chunky Knit Throw Blanket','Cozy up with this ultra-soft, hand-woven chunky knit blanket. Perfect for your couch or bed.',NULL,25,55.00,NULL,NULL,'Home','Ivory, Slate Grey, Mustard','','throw_blanket.webp');
/*!40000 ALTER TABLE `products` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `first_name` varchar(50) NOT NULL,
  `last_name` varchar(50) NOT NULL,
  `username` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('vendor','admin','customer') NOT NULL,
  `shipping_address` text,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'alice','smith','alice_admin','alice@store.com','pass123','admin',NULL),(2,'bob','jones','bob_admin','bob@store.com','pass123','admin',NULL),(3,'tech','supplies','tech_vendor','sales@tech.com','pass123','vendor',NULL),(4,'fashion','hub','fashion_vendor','info@fashion.com','pass123','vendor',NULL),(5,'home','decor','home_vendor','contact@home.com','pass123','vendor',NULL),(6,'charlie','jackson','charlie_c','charlie@gmail.com','pass123','customer',NULL),(7,'david','miller','david_m','david@gmail.com','pass123','customer',NULL),(8,'Eve','davis','eve_d','eve@gmail.com','pass123','customer',NULL),(9,'frank','wilson','frank_w','frank@gmail.com','pass123','customer',NULL),(10,'grace','lee','grace_l','grace@gmail.com','pass123','customer',NULL),(11,'bob','marshal','bobmarshal132','bobmarshal394@gmail.com','chcieknbutt','customer',NULL);
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-05-08  9:35:43
