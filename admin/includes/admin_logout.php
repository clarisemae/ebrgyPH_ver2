<?php
if (session_status() === PHP_SESSION_NONE) {
    session_start();
}

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['confirm_logout'])) {
    // Remove all session data and invalidate cookie.
    $_SESSION = [];

    if (ini_get('session.use_cookies')) {
        $params = session_get_cookie_params();
        setcookie(
            session_name(),
            '',
            time() - 42000,
            $params['path'],
            $params['domain'],
            $params['secure'],
            $params['httponly']
        );
    }

    session_destroy();
    header('Location: ../admin_login.php');
    exit();
}
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Logout</title>
</head>
<body>
<script>
    if (confirm('Are you sure you want to log out?')) {
        const form = document.createElement('form');
        form.method = 'POST';
        form.action = 'admin_logout.php';

        const input = document.createElement('input');
        input.type = 'hidden';
        input.name = 'confirm_logout';
        input.value = '1';

        form.appendChild(input);
        document.body.appendChild(form);
        form.submit();
    } else {
        window.location.href = '../ebrgydashboard.php';
    }
</script>
</body>
</html>
