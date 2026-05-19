<?php
/**
 * Router for PHP built-in server (php -S host:port router.php).
 * Mirrors nginx_secretsmagazine.conf: try_files, clean URLs, /my-account.
 */
declare(strict_types=1);

$root = __DIR__;
$uri = parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH);
$uri = $uri === false || $uri === '' ? '/' : str_replace('\\', '/', rawurldecode($uri));

if (str_contains($uri, '..')) {
    http_response_code(403);
    echo 'Forbidden';
    return true;
}

// Trailing slash -> no slash (301 like nginx)
if ($uri !== '/' && str_ends_with($uri, '/')) {
    header('Location: ' . rtrim($uri, '/') ?: '/', true, 301);
    return true;
}

// /index.html and /index -> /
if ($uri === '/index.html' || $uri === '/index') {
    header('Location: /', true, 301);
    return true;
}

// *.html -> clean URL (301 like nginx)
if (preg_match('#^/(.+)\.html$#', $uri, $m)) {
    header('Location: /' . $m[1], true, 301);
    return true;
}

$path = $root . $uri;

// /my-account runs my-account.php (nginx location = /my-account)
if ($uri === '/my-account' && is_file($root . '/my-account.php')) {
    require $root . '/my-account.php';
    return true;
}

// Direct hit: existing file (css, js, images, .php, etc.)
if (is_file($path)) {
    return false;
}

// try_files: $uri.html
$htmlPath = $path . '.html';
if (is_file($htmlPath)) {
    header('Content-Type: text/html; charset=UTF-8');
    readfile($htmlPath);
    return true;
}

// try_files: $uri/ (directory)
if (is_dir($path)) {
    return false;
}

// try_files: /index.html
$index = $root . '/index.html';
if (is_file($index)) {
    header('Content-Type: text/html; charset=UTF-8');
    readfile($index);
    return true;
}

http_response_code(404);
echo 'Not Found';
return true;
