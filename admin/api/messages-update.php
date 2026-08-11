<?php
/**
 * POST - update message status.
 *   - Single: id + status
 *   - Bulk:   markAllRead=1  (marks every 'unread' message as 'read')
 */
header('Content-Type: application/json; charset=utf-8');
require_once __DIR__ . '/_store.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    echo json_encode(['success' => false, 'message' => 'POST required']);
    exit;
}

$messages = read_messages();
$allowed = ['unread', 'read', 'replied', 'pending', 'archived'];

// Bulk: mark all as read
if (!empty($_POST['markAllRead'])) {
    $changed = 0;
    foreach ($messages as &$m) {
        $status = isset($m['status']) ? $m['status'] : (!empty($m['read']) ? 'read' : 'unread');
        if ($status === 'unread') {
            $m['status'] = 'read';
            $m['read'] = true;
            $changed++;
        }
    }
    unset($m);
    if ($changed > 0) write_messages($messages);
    echo json_encode(['success' => true, 'changed' => $changed]);
    exit;
}

// Single update
$id = isset($_POST['id']) ? trim($_POST['id']) : '';
$status = isset($_POST['status']) ? trim($_POST['status']) : '';

if ($id === '' || !in_array($status, $allowed, true)) {
    echo json_encode(['success' => false, 'message' => 'Invalid parameters']);
    exit;
}

$found = false;
foreach ($messages as &$m) {
    if ((isset($m['id']) ? $m['id'] : '') === $id) {
        $m['status'] = $status;
        $m['read'] = ($status !== 'unread');
        $found = true;
        break;
    }
}
unset($m);

if ($found) write_messages($messages);
echo json_encode(['success' => $found]);
?>
