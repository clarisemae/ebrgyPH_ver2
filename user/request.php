<?php
require_once __DIR__ . '/db_connection.php';
session_start();

if (!isset($_SESSION['username'])) {
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        http_response_code(401);
        die("Unauthorized.");
    }
    header("Location: login.php");
    exit();
}

// Connect to the database
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $fullname = trim($_POST['fullname'] ?? '');
    $date = $_POST['date'] ?? '';
    $purpose = trim($_POST['purpose'] ?? '');
    $document = trim($_POST['document'] ?? '');
    $email = trim($_POST['email'] ?? '');
    $id_type = trim($_POST['id-type'] ?? '');

    if ($fullname === '' || $date === '' || $purpose === '' || $document === '' || $email === '' || $id_type === '') {
        http_response_code(400);
        die("Missing required fields.");
    }

    $id_photo = null;
    if (isset($_FILES['id-photo']) && $_FILES['id-photo']['error'] === UPLOAD_ERR_OK) {
        $allowedExtensions = ['jpg', 'jpeg', 'png', 'webp'];
        $allowedMimeTypes = ['image/jpeg', 'image/png', 'image/webp'];

        $originalName = $_FILES['id-photo']['name'];
        $extension = strtolower(pathinfo($originalName, PATHINFO_EXTENSION));
        $mimeType = mime_content_type($_FILES['id-photo']['tmp_name']);

        if (!in_array($extension, $allowedExtensions, true) || !in_array($mimeType, $allowedMimeTypes, true)) {
            http_response_code(400);
            die("Invalid file type.");
        }

        $uploadDir = __DIR__ . DIRECTORY_SEPARATOR . 'uploads';
        if (!is_dir($uploadDir) && !mkdir($uploadDir, 0755, true)) {
            http_response_code(500);
            die("Failed to create uploads directory.");
        }

        $safeFileName = uniqid('id_', true) . '.' . $extension;
        $targetPath = $uploadDir . DIRECTORY_SEPARATOR . $safeFileName;

        if (!move_uploaded_file($_FILES['id-photo']['tmp_name'], $targetPath)) {
            http_response_code(500);
            die("Failed to upload file.");
        }

        $id_photo = 'uploads/' . $safeFileName;
    }

    $sql = "INSERT INTO document_requests (fullname, date, purpose, document, email, id_type, id_photo)
            VALUES (?, ?, ?, ?, ?, ?, ?)";
    $stmt = $conn->prepare($sql);

    if (!$stmt) {
        http_response_code(500);
        die("Failed to prepare request.");
    }

    $stmt->bind_param("sssssss", $fullname, $date, $purpose, $document, $email, $id_type, $id_photo);

    if ($stmt->execute()) {
        header("Location: requestsubmission.html");
        exit();
    }

    http_response_code(500);
    echo "Failed to submit request.";
    $stmt->close();
}

$conn->close();
?>

