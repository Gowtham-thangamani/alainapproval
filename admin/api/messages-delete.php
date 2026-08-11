<?php
/**
 * POST - delete messages by id.
 *   ids = comma-separated list of message ids
 */
header('Content-Type: application/json; charset=utf-8');
require_once __DIR__ . '/_store.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    echo json_encode(['success' => false, 'message' => 'POST required']);
    exit;
}

$idsRaw = isset($_POST['ids']) ? $_POST['ids'] : '';
$ids = array_filter(array_map('trim', explode(',', $idsRaw)), function ($v) {
    return $v !== '';
});

if (empty($ids)) {
    echo json_encode(['success' => false, 'message' => 'No ids provided']);
    exit;
}

$messages = read_messages();
$before = count($messages);

$messages = array_filter($messages, function ($m) use ($ids) {
    return !in_array((isset($m['id']) ? $m['id'] : ''), $ids, true);
});

write_messages($messages);
echo json_encode(['success' => true, 'deleted' => $before - count($messages)]);
?>
