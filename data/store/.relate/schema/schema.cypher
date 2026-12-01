CREATE CONSTRAINT `product_name` FOR (n:`Product`) REQUIRE (n.`name`) IS UNIQUE;
CREATE CONSTRAINT `release_name` FOR (n:`Release`) REQUIRE (n.`name`) IS UNIQUE;
