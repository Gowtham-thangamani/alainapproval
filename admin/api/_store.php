<?php
/**
 * Shared message store helpers for the Al Ain Approval admin API.
 * Reads/writes admin/data/messages.json (written by /contact-handler.php).
 */

define('MESSAGES_FILE', __DIR__ . '/../data/messages.json');

function read_messages() {
    if (!file_exists(MESSAGES_FILE)) return [];
    $content = file_get_contents(MESSAGES_FILE);
    $decoded = json_decode($content, true);
    return is_array($decoded) ? $decoded : [];
}

function write_messages($messages) {
    $dir = dirname(MESSAGES_FILE);
    if (!is_dir($dir)) {
        mkdir($dir, 0755, true);
    }
    file_put_contents(MESSAGES_FILE, json_encode(array_values($messages), JSON_PRETTY_PRINT));
}

/**
 * Normalize a stored message into the shape the admin panel expects.
 */
function normalize_message($m) {
    $status = isset($m['status'])
        ? $m['status']
        : (!empty($m['read']) ? 'read' : 'unread');

    $timestamp = isset($m['timestamp'])
        ? $m['timestamp']
        : (isset($m['createdAt']) ? $m['createdAt'] : date('c'));

    $attachments = [];
    if (!empty($m['attachments']) && is_array($m['attachments'])) {
        foreach ($m['attachments'] as $a) {
            if (is_array($a)) {
                $attachments[] = [
                    'name' => isset($a['name']) ? $a['name'] : 'file',
                    'url'  => isset($a['url']) ? $a['url'] : (isset($a['path']) ? $a['path'] : '#'),
                ];
            }
        }
    }

    return [
        'id'          => isset($m['id']) ? $m['id'] : '',
        'name'        => isset($m['name']) ? $m['name'] : '',
        'email'       => isset($m['email']) ? $m['email'] : '',
        'phone'       => isset($m['phone']) ? $m['phone'] : '',
        'company'     => isset($m['company']) ? $m['company'] : '',
        'service'     => isset($m['service']) ? $m['service'] : '',
        'subject'     => isset($m['subject']) ? $m['subject'] : '',
        'message'     => isset($m['message']) ? $m['message'] : '',
        'attachments' => $attachments,
        'status'      => $status,
        'timestamp'   => $timestamp,
    ];
}
?>
