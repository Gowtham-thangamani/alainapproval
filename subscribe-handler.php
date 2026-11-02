<?php
/**
 * Newsletter subscription handler for alainapproval.com.
 *
 * Accepts POST (multipart/form-data, x-www-form-urlencoded or JSON) with `email` and optional `name`,
 * forwards the subscriber to the DAS central admin (POST /api/subscribers, source "alain-approval")
 * and reports success only when the central admin answers 2xx. No local storage, no email.
 */

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'message' => 'Method not allowed.']);
    exit;
}

$input = $_POST;
if (empty($input)) {
    $raw = file_get_contents('php://input');
    $json = json_decode($raw ?: '', true);
    if (is_array($json)) {
        $input = $json;
    }
}

// Honeypot: bots fill the hidden "website" field.
if (!empty($input['website'])) {
    echo json_encode(['success' => true, 'message' => 'Thank you.']);
    exit;
}

$email = trim((string)($input['email'] ?? ''));
$name  = trim(strip_tags((string)($input['name'] ?? '')));
if (strlen($name) > 120) {
    $name = substr($name, 0, 120);
}

if ($email === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 254) {
    http_response_code(422);
    echo json_encode(['success' => false, 'message' => 'Please enter a valid email address.']);
    exit;
}

$payload = json_encode([
    'name'   => $name,
    'email'  => $email,
    'source' => 'alain-approval',
    'date'   => date('Y-m-d'),
]);

$endpoint = 'https://www.dasandpartnersengineering.com/api/subscribers';
$ok = false;

if (function_exists('curl_init')) {
    $ch = curl_init($endpoint);
    curl_setopt_array($ch, [
        CURLOPT_POST           => true,
        CURLOPT_POSTFIELDS     => $payload,
        CURLOPT_HTTPHEADER     => ['Content-Type: application/json', 'Accept: application/json'],
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT        => 8,
        CURLOPT_CONNECTTIMEOUT => 5,
    ]);
    curl_exec($ch);
    $status = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    $ok = $status >= 200 && $status < 300;
} else {
    $ctx = stream_context_create([
        'http' => [
            'method'        => 'POST',
            'header'        => "Content-Type: application/json\r\nAccept: application/json\r\n",
            'content'       => $payload,
            'timeout'       => 8,
            'ignore_errors' => true,
        ],
    ]);
    @file_get_contents($endpoint, false, $ctx);
    $status = 0;
    if (isset($http_response_header[0]) && preg_match('/\s(\d{3})\s/', $http_response_header[0], $m)) {
        $status = (int)$m[1];
    }
    $ok = $status >= 200 && $status < 300;
}

if ($ok) {
    echo json_encode(['success' => true, 'message' => 'Thank you — you are subscribed to Al Ain Approval insights.']);
} else {
    http_response_code(502);
    echo json_encode(['success' => false, 'message' => 'We could not save your subscription right now.']);
}
