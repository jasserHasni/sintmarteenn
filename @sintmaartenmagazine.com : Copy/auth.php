<?php
session_start();

// Database setup
$db_dir = '/var/www/secretsmagazine/db';
if (!file_exists($db_dir)) {
    $db_dir = __DIR__ . '/db';
    if (!file_exists($db_dir)) {
        mkdir($db_dir, 0775, true);
    }
}
$db_file = $db_dir . '/users.db';
$db = new PDO("sqlite:$db_file");
$db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

// Log request for debugging
file_put_contents($db_dir . '/auth.log', date('Y-m-d H:i:s') . " - " . $_SERVER['REQUEST_METHOD'] . " " . $_SERVER['REQUEST_URI'] . "\n", FILE_APPEND);

// Create table if not exists
$db->exec("CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT,
    firstname TEXT,
    lastname TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)");

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $action = $_GET['action'] ?? '';
    
    if ($action === 'update_profile') {
        if (!isset($_SESSION['user_id'])) {
            header("Location: /login");
            exit;
        }
        $firstname = $_POST['firstname'] ?? '';
        $lastname = $_POST['lastname'] ?? '';
        
        $stmt = $db->prepare("UPDATE users SET firstname = ?, lastname = ? WHERE id = ?");
        $stmt->execute([$firstname, $lastname, $_SESSION['user_id']]);
        
        $_SESSION['firstname'] = $firstname;
        setcookie("user_name", $firstname, time() + (86400 * 30), "/");
        header("Location: /my-account?updated=1");
        exit;
    }

    $is_register = isset($_GET['create_account']);

    if ($is_register) {
        $email = $_POST['email'] ?? '';
        $password = $_POST['password'] ?? '';
        $firstname = $_POST['firstname'] ?? '';
        $lastname = $_POST['lastname'] ?? '';

        if (empty($email) || empty($password)) {
            header("Location: /login-create_account=1?error=missing_fields");
            exit;
        }

        $hash = password_hash($password, PASSWORD_DEFAULT);

        try {
            $stmt = $db->prepare("INSERT INTO users (email, password, firstname, lastname) VALUES (?, ?, ?, ?)");
            $stmt->execute([$email, $hash, $firstname, $lastname]);
            header("Location: /login?registered=1");
        } catch (PDOException $e) {
            header("Location: /login-create_account=1?error=email_exists");
        }
    } else {
        // Login
        $email = $_POST['email'] ?? '';
        $password = $_POST['password'] ?? '';

        $stmt = $db->prepare("SELECT * FROM users WHERE email = ?");
        $stmt->execute([$email]);
        $user = $stmt->fetch(PDO::FETCH_ASSOC);

        if ($user && password_verify($password, $user['password'])) {
            $_SESSION['user_id'] = $user['id'];
            $_SESSION['email'] = $user['email'];
            $_SESSION['firstname'] = $user['firstname'];
            setcookie("user_name", $user['firstname'], time() + (86400 * 30), "/");
            header("Location: /?login_success=1");
        } else {
            header("Location: /login?error=invalid_credentials");
        }
    }
    exit;
}

// Optional: Handle logout
if (isset($_GET['mylogout'])) {
    session_destroy();
    setcookie("user_name", "", time() - 3600, "/");
    header("Location: /");
    exit;
}
?>
