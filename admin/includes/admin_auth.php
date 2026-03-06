<?php
if (!function_exists('admin_base_path')) {
    function admin_base_path(): string
    {
        $script = $_SERVER['SCRIPT_NAME'] ?? '';
        $normalized = str_replace('\\', '/', $script);
        $adminPos = stripos($normalized, '/admin/');

        if ($adminPos === false) {
            return '/admin/';
        }

        return substr($normalized, 0, $adminPos + 7);
    }
}

if (!function_exists('is_json_request')) {
    function is_json_request(): bool
    {
        $accept = $_SERVER['HTTP_ACCEPT'] ?? '';
        $xhr = $_SERVER['HTTP_X_REQUESTED_WITH'] ?? '';
        $contentType = $_SERVER['CONTENT_TYPE'] ?? '';
        $script = str_replace('\\', '/', $_SERVER['SCRIPT_NAME'] ?? '');

        return stripos($accept, 'application/json') !== false
            || stripos($contentType, 'application/json') !== false
            || strtolower($xhr) === 'xmlhttprequest'
            || strpos($script, '/admin/crud') !== false
            || strpos($script, '/admin/fetch') !== false
            || strpos($script, '/admin/send') !== false;
    }
}

if (!function_exists('deny_admin_access')) {
    function deny_admin_access(): void
    {
        http_response_code(401);

        if (is_json_request()) {
            header('Content-Type: application/json');
            echo json_encode([
                'status' => 'error',
                'message' => 'Unauthorized admin access.',
            ]);
            exit();
        }

        header('Location: ' . admin_base_path() . 'admin_login.php');
        exit();
    }
}

if (!function_exists('require_admin_auth')) {
    function require_admin_auth(array $allowedRoles = ['Staff', 'Admin', 'SuperAdmin']): void
    {
        if (session_status() === PHP_SESSION_NONE) {
            session_start();
        }

        if (
            !isset($_SESSION['admin_id']) ||
            !isset($_SESSION['role']) ||
            !in_array($_SESSION['role'], $allowedRoles, true)
        ) {
            deny_admin_access();
        }

        if ($_SESSION['role'] !== 'SuperAdmin' && !isset($_SESSION['barangay_id'])) {
            deny_admin_access();
        }
    }
}
?>
