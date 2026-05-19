<?php
session_start();

if (!isset($_SESSION['user_id'])) {
    header("Location: /login");
    exit;
}

$db_dir = '/var/www/secretsmagazine/db';
if (!file_exists($db_dir)) {
    $db_dir = __DIR__ . '/db';
    if (!file_exists($db_dir)) {
        mkdir($db_dir, 0775, true);
    }
}
$db_file = $db_dir . '/users.db';
$db = new PDO("sqlite:$db_file");
$stmt = $db->prepare("SELECT * FROM users WHERE id = ?");
$stmt->execute([$_SESSION['user_id']]);
$user = $stmt->fetch(PDO::FETCH_ASSOC);

$html = file_get_contents('login.html');

// Replace the main content
$title = "<h1>Your Profile</h1>";
if (isset($_GET['updated'])) {
    $title .= '<div class="alert alert-success">Profile updated successfully!</div>';
}

$form_html = '
<section id="content" class="page-content card card-block">
    <form action="/auth.php?action=update_profile" method="post">
        <div class="form-group row">
            <label class="col-md-3 form-control-label">First Name</label>
            <div class="col-md-6">
                <input class="form-control" name="firstname" type="text" value="' . htmlspecialchars($user['firstname']) . '" required>
            </div>
        </div>
        <div class="form-group row">
            <label class="col-md-3 form-control-label">Last Name</label>
            <div class="col-md-6">
                <input class="form-control" name="lastname" type="text" value="' . htmlspecialchars($user['lastname']) . '" required>
            </div>
        </div>
        <div class="form-group row">
            <label class="col-md-3 form-control-label">Email</label>
            <div class="col-md-6">
                <input class="form-control" name="email" type="email" value="' . htmlspecialchars($user['email']) . '" readonly disabled>
                <small class="text-muted">Email address cannot be changed.</small>
            </div>
        </div>
        <footer class="form-footer text-sm-center clearfix">
            <button class="btn btn-primary" type="submit">Save Changes</button>
        </footer>
    </form>
</section>';

// Replace the page title
$html = str_replace('<h1>Log in to your account</h1>', $title, $html);

// Replace the login form and the "No account" section
$html = preg_replace('/<section class="login-form">.*?<\/section>/s', $form_html, $html);
$html = preg_replace('/<div class="no-account">.*?<\/div>/s', '', $html);

// Also remove the second slider if it exists
$sliders = explode('<!-- begin module:ps_imageslider/views/templates/hook/slider.tpl -->', $html);
if (count($sliders) > 2) {
    $html = $sliders[0] . '<!-- begin module:ps_imageslider/views/templates/hook/slider.tpl -->' . $sliders[1] . '<!-- end module:ps_imageslider/views/templates/hook/slider.tpl -->' . end($sliders);
}

echo $html;
?>
