<?php
/**
 * Contact Form Handler - Al Ain Approval
 * 1. Validates form data
 * 2. Saves the enquiry to admin/data/messages.json
 * 3. Emails a notification to the admin
 * 4. Emails a confirmation to the visitor
 *
 * Returns JSON: { "success": bool, "message": string }
 */

session_start();
require_once __DIR__ . '/email-config.php';

/**
 * Send this enquiry to the DAS central leads inbox (dasandpartnersengineering.com).
 * This is the authoritative destination, not a mirror: the caller MUST surface a
 * failure to the visitor rather than reporting success for a lead that never landed.
 * Returns true only on a 2xx response from /api/contact.
 */
if (!function_exists('das_forward_central')) {
    function das_forward_central(array $fields) {
        $endpoint = 'https://www.dasandpartnersengineering.com/api/contact';
        $payload  = json_encode($fields);
        try {
            if (function_exists('curl_init')) {
                $ch = curl_init($endpoint);
                curl_setopt_array($ch, [
                    CURLOPT_POST           => true,
                    CURLOPT_POSTFIELDS     => $payload,
                    CURLOPT_HTTPHEADER     => ['Content-Type: application/json'],
                    CURLOPT_RETURNTRANSFER => true,
                    CURLOPT_FOLLOWLOCATION => true,
                    CURLOPT_POSTREDIR      => 7,
                    CURLOPT_TIMEOUT        => 8,
                    CURLOPT_CONNECTTIMEOUT => 5,
                ]);
                curl_exec($ch);
                $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
                curl_close($ch);
                return ($code >= 200 && $code < 300);
            }
            $resp = @file_get_contents($endpoint, false, stream_context_create([
                'http' => ['method' => 'POST', 'header' => "Content-Type: application/json\r\n", 'content' => $payload, 'timeout' => 8, 'ignore_errors' => true],
            ]));
            if (isset($http_response_header[0]) && preg_match('/\s(\d{3})\s/', $http_response_header[0], $m)) {
                $c = (int) $m[1];
                return ($c >= 200 && $c < 300);
            }
            return ($resp !== false);
        } catch (Throwable $e) {
            return false;
        }
    }
}

header('Content-Type: application/json; charset=utf-8');

/**
 * Sanitize input data
 */
function sanitize_input($data) {
    return htmlspecialchars(stripslashes(trim($data)), ENT_QUOTES, 'UTF-8');
}

/**
 * Rate limiting - max 3 submissions per hour per session
 */
function check_rate_limit() {
    if (!isset($_SESSION['form_submissions'])) {
        $_SESSION['form_submissions'] = [];
    }
    $now = time();
    $_SESSION['form_submissions'] = array_filter($_SESSION['form_submissions'], function ($t) use ($now) {
        return ($now - $t) < 3600;
    });
    if (count($_SESSION['form_submissions']) >= 3) {
        return false;
    }
    $_SESSION['form_submissions'][] = $now;
    return true;
}

/**
 * Handle uploaded attachments: validate + move to /uploads.
 * Returns an array of ['name' => original, 'path' => 'uploads/xxx', 'url' => full URL].
 */
function handle_uploads() {
    $saved = [];
    if (empty($_FILES['attachment']) || !isset($_FILES['attachment']['name'])) {
        return $saved;
    }

    $allowed = array_map('trim', explode(',', strtolower(UPLOAD_ALLOWED_EXT)));
    $upload_dir = __DIR__ . '/uploads';
    if (!is_dir($upload_dir)) {
        mkdir($upload_dir, 0755, true);
    }

    // Normalize to arrays (a single-file input is not an array)
    $names = $_FILES['attachment']['name'];
    if (!is_array($names)) {
        $_FILES['attachment'] = [
            'name'     => [$_FILES['attachment']['name']],
            'type'     => [$_FILES['attachment']['type']],
            'tmp_name' => [$_FILES['attachment']['tmp_name']],
            'error'    => [$_FILES['attachment']['error']],
            'size'     => [$_FILES['attachment']['size']],
        ];
        $names = $_FILES['attachment']['name'];
    }

    $count = 0;
    foreach ($names as $i => $orig_name) {
        if ($count >= UPLOAD_MAX_FILES) break;
        if ($_FILES['attachment']['error'][$i] !== UPLOAD_ERR_OK) continue;
        if ($_FILES['attachment']['size'][$i] <= 0 || $_FILES['attachment']['size'][$i] > UPLOAD_MAX_BYTES) continue;

        $ext = strtolower(pathinfo($orig_name, PATHINFO_EXTENSION));
        if (!in_array($ext, $allowed, true)) continue;

        $tmp = $_FILES['attachment']['tmp_name'][$i];
        if (!is_uploaded_file($tmp)) continue;

        $safe = 'att_' . time() . '_' . bin2hex(random_bytes(4)) . '.' . $ext;
        $dest = $upload_dir . '/' . $safe;
        if (move_uploaded_file($tmp, $dest)) {
            $saved[] = [
                'name' => preg_replace('/[\r\n"]/', '', $orig_name),
                'path' => 'uploads/' . $safe,
                'url'  => rtrim(SITE_URL, '/') . '/uploads/' . $safe,
            ];
            $count++;
        }
    }
    return $saved;
}

/**
 * Save the enquiry to admin/data/messages.json
 */
function save_message_to_file($msg) {
    $data_dir = __DIR__ . '/admin/data';
    $file_path = $data_dir . '/messages.json';

    if (!is_dir($data_dir)) {
        mkdir($data_dir, 0755, true);
    }

    $messages = [];
    if (file_exists($file_path)) {
        $content = file_get_contents($file_path);
        if ($content) {
            $decoded = json_decode($content, true);
            if (is_array($decoded)) {
                $messages = $decoded;
            }
        }
    }

    array_unshift($messages, $msg);
    $messages = array_slice($messages, 0, 500); // keep last 500
    file_put_contents($file_path, json_encode($messages, JSON_PRETTY_PRINT));
}

// Only accept POST
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    echo json_encode(['success' => false, 'message' => 'Invalid request method.']);
    exit;
}

// Honeypot spam check (bots fill hidden fields)
if (!empty($_POST['website'])) {
    // Pretend success so bots move on
    echo json_encode(['success' => true, 'message' => 'Thank you for your message!']);
    exit;
}

// Rate limit
if (!check_rate_limit()) {
    echo json_encode(['success' => false, 'message' => 'Too many submissions. Please try again later.']);
    exit;
}

// Collect + sanitize form data
$name    = isset($_POST['name']) ? sanitize_input($_POST['name']) : '';
$email   = isset($_POST['email']) ? sanitize_input($_POST['email']) : '';
$phone   = isset($_POST['phone']) ? sanitize_input($_POST['phone']) : '';
$company = isset($_POST['company']) ? sanitize_input($_POST['company']) : '';
$service = isset($_POST['service']) ? sanitize_input($_POST['service']) : 'General Inquiry';
$subject = isset($_POST['subject']) ? sanitize_input($_POST['subject']) : '';
$message = isset($_POST['message']) ? sanitize_input($_POST['message']) : '';

// Validate required fields
if (empty($name) || empty($email) || empty($phone) || empty($message)) {
    echo json_encode(['success' => false, 'message' => 'Please fill in all required fields (Name, Email, Phone, Message).']);
    exit;
}

// Validate email format
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    echo json_encode(['success' => false, 'message' => 'Please enter a valid email address.']);
    exit;
}

// Handle any uploaded attachments
$attachments = handle_uploads();

// Save the enquiry to the JSON store
$new_message = [
    'id'          => 'msg_' . time() . '_' . mt_rand(1000, 9999),
    'name'        => $name,
    'email'       => $email,
    'phone'       => $phone,
    'company'     => $company,
    'service'     => $service,
    'subject'     => $subject,
    'message'     => $message,
    'attachments' => $attachments,
    'read'        => false,
    'createdAt'   => date('c'),
    'ip'          => $_SERVER['REMOTE_ADDR'] ?? ''
];
save_message_to_file($new_message);

// Send to the DAS central leads inbox (authoritative destination)
$central_ok = das_forward_central([
    'source'    => 'alain-approval',
    'form_type' => 'contact',
    'name'      => $name,
    'email'     => $email,
    'phone'     => $phone,
    'company'   => $company,
    'service'   => $service . ($subject !== '' ? ' (' . $subject . ')' : ''),
    'message'   => $message,
    'page_url'  => $_SERVER['HTTP_REFERER'] ?? '',
]);

// Build a plain-text attachments block for the admin email
$attachments_text = '';
if (!empty($attachments)) {
    $attachments_text = "\nAttachments:\n";
    foreach ($attachments as $att) {
        $attachments_text .= '  - ' . $att['name'] . ': ' . $att['url'] . "\n";
    }
}

// -------- Email to admin --------
$admin_subject = 'New Enquiry: ' . $service . ' - ' . $name;
$admin_body = "
=================================================
NEW CONTACT FORM SUBMISSION - AL AIN APPROVAL
=================================================

Name:      $name
Email:     $email
Phone:     $phone
Company:   " . ($company !== '' ? $company : 'Not provided') . "
Service:   $service
Subject:   $subject

Message:
-------------------------------------------------
$message
-------------------------------------------------
$attachments_text
Submitted: " . date('Y-m-d H:i:s') . "
IP:        " . ($_SERVER['REMOTE_ADDR'] ?? '') . "
=================================================
";

$admin_headers  = 'From: ' . SENDER_NAME . ' <' . SENDER_EMAIL . ">\r\n";
$admin_headers .= 'Reply-To: ' . $name . ' <' . $email . ">\r\n";
$admin_headers .= 'X-Mailer: PHP/' . phpversion() . "\r\n";
$admin_headers .= "Content-Type: text/plain; charset=UTF-8\r\n";

$mail_ok = mail(ADMIN_EMAIL, $admin_subject, $admin_body, $admin_headers);

// -------- Confirmation email to visitor --------
if (SEND_CONFIRMATION) {
    $cust_subject = 'Thank you for contacting Al Ain Approval';
    $cust_body = "
Dear $name,

Thank you for contacting Al Ain Approval. We have received your enquiry regarding \"$service\" and one of our consultants will get back to you within 24 hours.

Your Message:
-------------------------------------------------
$message
-------------------------------------------------

For urgent matters, call us on +971 2 546 4741 or WhatsApp +971 50 351 2542.

Best regards,
Al Ain Approval Team
info@alainapproval.com
https://www.alainapproval.com
";
    $cust_headers  = 'From: ' . SENDER_NAME . ' <' . SENDER_EMAIL . ">\r\n";
    $cust_headers .= 'Reply-To: ' . ADMIN_EMAIL . "\r\n";
    $cust_headers .= 'X-Mailer: PHP/' . phpversion() . "\r\n";
    $cust_headers .= "Content-Type: text/plain; charset=UTF-8\r\n";

    mail($email, $cust_subject, $cust_body, $cust_headers);
}

// The enquiry is stored locally and emailed regardless, but success is reported only
// once it has actually landed in the DAS central admin panel — a lead that never
// arrived must not be reported to the visitor as submitted.
if (!$central_ok) {
    http_response_code(502);
    echo json_encode([
        'success' => false,
        'message' => 'We could not submit your enquiry right now. Please try again in a moment.'
    ]);
    exit;
}

echo json_encode([
    'success' => true,
    'message' => 'Thank you ' . $name . '! Your enquiry has been submitted successfully. We will contact you within 24 hours.'
]);
?>
