/*
Project: "Aura Mart" Inventory Management System
Author: Sachini
Date: 2026-06-01
Description: This script creates the database and tables for the project.
*/

-- Creating database
create database auramart;

-- Use database
use auramart;

-- Creating product table
create table product (
product_id int primary key auto_increment,
product_name varchar(50),
product_price decimal(10,2),
quantity int
);

select * from product;