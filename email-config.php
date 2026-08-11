<?php
/**
 * Email Configuration for Al Ain Approval Contact Form
 *
 * IMPORTANT: Update these settings with your cPanel email details
 */

// =================================================
// EMAIL SETTINGS - UPDATE THESE!
// =================================================

// Admin email - where contact form submissions are sent
define('ADMIN_EMAIL', 'info@alainapproval.com');

// Sender email - the "From" address (must be a valid email on your domain)
// This should be an email created in your cPanel (e.g., noreply@alainapproval.com)
define('SENDER_EMAIL', 'noreply@alainapproval.com');

// Sender name
define('SENDER_NAME', 'Al Ain Approval Contact Form');

// Send confirmation email to customer? (true/false)
define('SEND_CONFIRMATION', true);

// Public site URL (used to build attachment links in the admin notification email)
define('SITE_URL', 'https://www.alainapproval.com');

// File upload settings (contact form attachments)
define('UPLOAD_MAX_BYTES', 10 * 1024 * 1024); // 10 MB per file
define('UPLOAD_MAX_FILES', 5);                 // max files per submission
define('UPLOAD_ALLOWED_EXT', 'pdf,doc,docx,jpg,jpeg,png'); // comma-separated allowlist

// =================================================
// SETUP INSTRUCTIONS
// =================================================

/*
 * HOW TO SET UP:
 *
 * 1. CREATE EMAIL IN CPANEL:
 *    - Login to cPanel
 *    - Go to "Email Accounts"
 *    - Create new email: noreply@alainapproval.com
 *    - Set any password (you don't need to remember it)
 *
 * 2. UPDATE THIS FILE:
 *    - Change ADMIN_EMAIL to the inbox where you want to receive leads
 *    - Change SENDER_EMAIL to the email you created in step 1
 *
 * 3. UPLOAD FILES:
 *    - Upload contact-handler.php and this file (email-config.php)
 *    - Keep them in the same directory as contact.html
 *
 * 4. TEST:
 *    - Submit a test form on contact.html
 *    - Check your ADMIN_EMAIL inbox (and spam folder)
 *
 * TROUBLESHOOTING:
 *
 * - Emails not arriving?
 *   -> Check spam/junk folder
 *   -> Verify SENDER_EMAIL exists in cPanel
 *   -> Contact your hosting provider
 *
 * - Getting errors?
 *   -> Check file permissions (644 for .php files)
 *   -> Set DEBUG_MODE to true below to see errors
 *   -> Check cPanel error logs
 */

// =================================================
// ADVANCED SETTINGS (Optional)
// =================================================

// Enable error reporting (set to false in production)
define('DEBUG_MODE', false);

if (DEBUG_MODE) {
    error_reporting(E_ALL);
    ini_set('display_errors', 1);
} else {
    error_reporting(0);
    ini_set('display_errors', 0);
}

// Timezone
date_default_timezone_set('Asia/Dubai');

?>
