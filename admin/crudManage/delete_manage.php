<?php
include '../includes/access_control.php';
include '../includes/db_connection.php';

require_role(['SuperAdmin']);

if (isset($_POST['delete_manage'])) {
    $admin_id = (int)($_POST['admin_id'] ?? 0);

    if ($admin_id <= 0) {
        http_response_code(400);
        echo "Invalid admin id.";
        exit;
    }

    $stmt = $conn->prepare("DELETE FROM admin WHERE id = ?");
    $stmt->bind_param("i", $admin_id);

    if ($stmt->execute()) {
        echo "Admin account deleted successfully.";
    } else {
        echo "Error: " . $stmt->error;
    }

    $stmt->close();
}

$conn->close();
?>
