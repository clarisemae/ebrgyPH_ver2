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
    $age = trim($_POST['age'] ?? '');
    $status = trim($_POST['status'] ?? '');
    $citizen = trim($_POST['citizen'] ?? '');
    $address = trim($_POST['address'] ?? '');
    $requested_date = $_POST['requested_date'] ?? '';
    $email = trim($_POST['email'] ?? '');
    $document_type = trim($_POST['document'] ?? '');

    $barangay_certificate_purpose = isset($_POST['barangay_certificate_purpose']) ? implode(", ", (array)$_POST['barangay_certificate_purpose']) : null;
    $barangay_other_details = isset($_POST['barangay_other_details']) ? trim($_POST['barangay_other_details']) : null;
    $indigency_purpose = isset($_POST['indigency_purpose']) ? implode(", ", (array)$_POST['indigency_purpose']) : null;
    $indigency_other_details = isset($_POST['indigency_other_details']) ? trim($_POST['indigency_other_details']) : null;
    $national_id_certificate_purpose = isset($_POST['national_id_certificate_purpose']) ? implode(", ", (array)$_POST['national_id_certificate_purpose']) : null;
    $national_id_other_details = isset($_POST['national_id_other_details']) ? trim($_POST['national_id_other_details']) : null;

    $subject_name = $_POST['subject_name'] ?? null;
    $subject_birthdate = $_POST['subject_birthdate'] ?? null;
    $subject_age = $_POST['subject_age'] ?? null;
    $remarks = $_POST['remarks'] ?? null;
    $date_of_birth = $_POST['date_of_birth'] ?? null;
    $id_type = $_POST['id_type'] ?? null;

    if (isset($_FILES['id-photo']) && $_FILES['id-photo']['error'] === UPLOAD_ERR_OK) {
        $uploadDir = __DIR__ . DIRECTORY_SEPARATOR . 'uploads';
        if (!is_dir($uploadDir)) {
            mkdir($uploadDir, 0755, true);
        }

        $extension = strtolower(pathinfo($_FILES['id-photo']['name'], PATHINFO_EXTENSION));
        $safeName = uniqid('id_', true) . '.' . $extension;
        $fullPath = $uploadDir . DIRECTORY_SEPARATOR . $safeName;

        if (!move_uploaded_file($_FILES['id-photo']['tmp_name'], $fullPath)) {
            echo "Error uploading file.";
            exit;
        }

        $id_photo_url = 'uploads/' . $safeName;
    } else {
        $id_photo_url = null;
    }

    $sql = "INSERT INTO document_requests (
        fullname, age, status, citizen, address, requested_date, email,
        document_type, barangay_certificate_purpose, barangay_other_details,
        indigency_purpose, indigency_other_details, national_id_certificate_purpose,
        national_id_other_details, subject_name, subject_birthdate, subject_age,
        remarks, date_of_birth, id_type, id_photo_url)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";

    if ($stmt = $conn->prepare($sql)) {
        $stmt->bind_param(
            "sssssssssssssssssssss",
            $fullname,
            $age,
            $status,
            $citizen,
            $address,
            $requested_date,
            $email,
            $document_type,
            $barangay_certificate_purpose,
            $barangay_other_details,
            $indigency_purpose,
            $indigency_other_details,
            $national_id_certificate_purpose,
            $national_id_other_details,
            $subject_name,
            $subject_birthdate,
            $subject_age,
            $remarks,
            $date_of_birth,
            $id_type,
            $id_photo_url
        );

        if ($stmt->execute()) {
            header("Location: requestsubmission.html");
            exit;
        }

        echo "Error: " . $stmt->error;
        $stmt->close();
    } else {
        echo "Error: " . $conn->error;
    }

    $conn->close();
}
?>

