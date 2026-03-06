<?php
require_once __DIR__ . '/admin_auth.php';

if (!defined('SKIP_ADMIN_AUTH') || SKIP_ADMIN_AUTH !== true) {
    require_admin_auth();
}

$servername = "localhost";
$username = "root";
$password = "";
$dbname = "ebrgyph";

$conn = new mysqli($servername, $username, $password, $dbname);

if ($conn->connect_error) {
    error_log("Database Connection Failed: " . $conn->connect_error, 3, '/var/log/php_errors.log');
    die("Unable to connect to the database. Please try again later.");
}

$conn_residents = $conn;
$conn_documents = $conn;
$conn_announcements = $conn;
?>
