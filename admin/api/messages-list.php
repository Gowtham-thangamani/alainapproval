<?php
/**
 * GET - returns all stored contact messages (newest first), normalized.
 */
header('Content-Type: application/json; charset=utf-8');
require_once __DIR__ . '/_store.php';

$messages = array_map('normalize_message', read_messages());

// Sort newest first
usort($messages, function ($a, $b) {
    return strcmp($b['timestamp'], $a['timestamp']);
});

echo json_encode(['success' => true, 'messages' => $messages]);
?>
