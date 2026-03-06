<?php
if (!function_exists('user_db_connect')) {
    function user_db_connect(string $database = 'ebrgyph'): mysqli
    {
        $conn = new mysqli('localhost', 'root', '', $database);

        if ($conn->connect_error) {
            die('Connection failed: ' . $conn->connect_error);
        }

        return $conn;
    }
}

if (!isset($conn) || !($conn instanceof mysqli)) {
    $conn = user_db_connect();
}
?>
