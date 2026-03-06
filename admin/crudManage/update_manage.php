<?php
include '../includes/access_control.php';
include '../includes/db_connection.php';

require_role(['SuperAdmin']);

header('Content-Type: application/json');

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $id = (int)($_POST['id'] ?? 0);
    $adminName = trim($_POST['adminName'] ?? '');
    $adminUsername = trim($_POST['adminUsername'] ?? '');
    $email = trim($_POST['email'] ?? '');
    $phone = trim($_POST['phone'] ?? '');
    $role = trim($_POST['role'] ?? '');

    if (!$id || !$adminName || !$adminUsername || !$email || !$phone || !$role) {
        echo json_encode(["status" => "error", "message" => "All fields are required."]);
        exit;
    }

    $stmt = $conn->prepare("UPDATE admin SET adminName = ?, adminUsername = ?, email = ?, phone = ?, role = ? WHERE id = ?");

    if (!$stmt) {
        echo json_encode(["status" => "error", "message" => "Prepare failed: " . $conn->error]);
        exit;
    }

    $stmt->bind_param("sssssi", $adminName, $adminUsername, $email, $phone, $role, $id);

    if ($stmt->execute()) {
        echo json_encode(["status" => "success", "message" => "Account updated successfully."]);
    } else {
        echo json_encode(["status" => "error", "message" => "Failed to update account: " . $stmt->error]);
    }

    $stmt->close();
} else {
    echo json_encode(["status" => "error", "message" => "Invalid request method."]);
}

$conn->close();
?>
