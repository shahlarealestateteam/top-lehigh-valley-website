<?php
/**
 * Lead form handler for toplehighvalleyhomes.com
 * - Emails every lead to Shahla.
 * - Also sends it to Follow Up Boss when an API key is set in
 *   /home/<user>/domains/<domain>/fub-config.php  (ONE LEVEL ABOVE public_html, never in GitHub):
 *
 *     <?php
 *     define('FUB_API_KEY', 'your-follow-up-boss-api-key');
 *
 * Nothing secret is stored in this file.
 */

const LEAD_EMAIL  = 'shahla@toplehighvalleyhomes.com';
const SITE_NAME   = 'Top Lehigh Valley Homes';
const FROM_DOMAIN = 'toplehighvalleyhomes.com';

$wantsJson = isset($_SERVER['HTTP_ACCEPT']) && strpos($_SERVER['HTTP_ACCEPT'], 'application/json') !== false;

function respond($ok, $error = '', $next = '') {
    global $wantsJson;
    if ($wantsJson) {
        header('Content-Type: application/json');
        echo json_encode(['ok' => $ok, 'error' => $error]);
    } else {
        if (!$ok) $next = '/contact.html?error=1';
        elseif ($next === '') $next = '/thank-you.html';
        header('Location: ' . $next, true, 303);
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    http_response_code(405);
    respond(false, 'Method not allowed.');
}

// Spam trap: real people leave this empty
if (!empty($_POST['company_website'])) {
    respond(true);
}

function field($name, $max = 500) {
    $v = trim(strip_tags((string)($_POST[$name] ?? '')));
    $v = str_replace(["\r", "\0"], '', $v);
    return mb_substr($v, 0, $max);
}

$type      = field('form_type', 40) ?: 'contact';
$firstName = field('first_name', 80);
$lastName  = field('last_name', 80);
$email     = field('email', 160);
$phone     = field('phone', 40);
$message   = field('message', 4000);
$interest  = field('interest', 80);
$street    = field('street', 160);
$city      = field('city', 80);
$zip       = field('zip', 12);
$beds      = field('beds', 10);
$baths     = field('baths', 10);
$timeline  = field('timeline', 60);
$page      = field('page', 200);
$emailConsent = field('consent_email', 10) === 'yes' ? 'Yes' : 'No';
$smsConsent   = field('consent_sms', 10) === 'yes' ? 'Yes' : 'No';
$adoptInterest = field('interested_adopt', 10) === 'yes' ? 'Yes' : 'No';
// The newsletter form is the email opt-in. It has no text-message box.
if ($type === 'newsletter') $emailConsent = 'Yes';
// Rockin Rescues signup is an email-updates opt-in. Phone is optional. No SMS box.
if ($type === 'rockin') $emailConsent = 'Yes';

if ($type === 'rockin') {
    if ($firstName === '' || $lastName === '' || $email === '') {
        respond(false, 'Please add your first name, last name, and email.');
    }
} elseif ($firstName === '' || ($email === '' && $phone === '')) {
    respond(false, 'Please add your name and an email or phone number.');
}
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    respond(false, 'That email address does not look right. Please check it.');
}
if ($type === 'rockin' && $email === '') {
    respond(false, 'Please add your email.');
}
if ($type === 'valuation' && $street === '') {
    respond(false, 'Please add the property address.');
}

// Basic rate limit: 5 submissions per IP per 10 minutes
$ip = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$rlFile = sys_get_temp_dir() . '/tlvh_rl_' . md5($ip);
$hits = [];
if (is_file($rlFile)) {
    $hits = array_filter(array_map('intval', explode(',', (string)file_get_contents($rlFile))), function ($t) { return $t > time() - 600; });
}
if (count($hits) >= 5) {
    respond(false, 'Too many submissions. Please call 484-547-8259 (cell) or 888-397-7352 (office).');
}
$hits[] = time();
@file_put_contents($rlFile, implode(',', $hits));

$labels = [
    'contact'   => 'Website inquiry',
    'valuation' => 'Home value request',
    'buyer'     => 'Buyer inquiry',
    'showing'   => 'Showing request',
    'newsletter'=> 'Newsletter sign-up',
    'rockin'    => 'Rockin Rescues sign-up',
];
$label = $labels[$type] ?? 'Website inquiry';

// ---------- Email ----------
$lines = [
    "New $label from " . SITE_NAME,
    '',
    "Name: $firstName $lastName",
    "Email: $email",
    "Phone: $phone",
    "Email consent: $emailConsent",
    "SMS consent: $smsConsent",
];
if ($interest !== '') $lines[] = "Interested in: $interest";
if ($type === 'rockin') $lines[] = "Interested in adopting: $adoptInterest";
if ($street !== '')   $lines[] = "Property: $street, $city PA $zip";
if ($beds !== '' || $baths !== '') $lines[] = "Beds/Baths: $beds / $baths";
if ($timeline !== '') $lines[] = "Timeline: $timeline";
if ($message !== '')  { $lines[] = ''; $lines[] = 'Message:'; $lines[] = $message; }
$lines[] = '';
$lines[] = 'Page: ' . $page;
$lines[] = 'Sent: ' . date('Y-m-d H:i T');

$subject = '=?UTF-8?B?' . base64_encode("$label: $firstName $lastName") . '?=';
$headers = [
    'From: ' . SITE_NAME . ' <noreply@' . FROM_DOMAIN . '>',
    'Content-Type: text/plain; charset=UTF-8',
];
if ($email !== '') $headers[] = 'Reply-To: ' . $email;
$mailed = @mail(LEAD_EMAIL, $subject, implode("\n", $lines), implode("\r\n", $headers));

// ---------- Follow Up Boss ----------
$fubSent = false;
$configPath = dirname(__DIR__, 2) . '/fub-config.php';
if (is_file($configPath)) {
    require_once $configPath;
}
// Rockin Rescues signups are emailed only. They are not real estate leads.
if ($type !== 'rockin' && defined('FUB_API_KEY') && FUB_API_KEY !== '' && function_exists('curl_init')) {
    $person = ['firstName' => $firstName, 'lastName' => $lastName, 'tags' => ['Website', $label]];
    if ($email !== '') $person['emails'] = [['value' => $email]];
    if ($phone !== '') $person['phones'] = [['value' => $phone]];
    $event = [
        'source'  => FROM_DOMAIN,
        'system'  => 'TopLehighValleyHomes',
        'type'    => $type === 'valuation' ? 'Seller Inquiry' : ($type === 'buyer' ? 'Property Search' : ($type === 'newsletter' ? 'Registration' : 'General Inquiry')),
        'message' => trim(implode("\n", array_filter([
            $interest ? "Interested in: $interest" : '',
            $timeline ? "Timeline: $timeline" : '',
            $message,
            "Email consent: $emailConsent",
            "SMS consent: $smsConsent",
        ]))),
        'person'  => $person,
    ];
    if ($street !== '') {
        $event['property'] = ['street' => $street, 'city' => $city, 'state' => 'PA', 'code' => $zip];
    }
    $ch = curl_init('https://api.followupboss.com/v1/events');
    curl_setopt_array($ch, [
        CURLOPT_POST           => true,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT        => 10,
        CURLOPT_USERPWD        => FUB_API_KEY . ':',
        CURLOPT_HTTPHEADER     => ['Content-Type: application/json', 'X-System: TopLehighValleyHomes'],
        CURLOPT_POSTFIELDS     => json_encode($event),
    ]);
    curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    $fubSent = $code >= 200 && $code < 300;
}

if (!$mailed && !$fubSent) {
    respond(false, 'Sorry, that did not go through. Please call 484-547-8259 (cell) or 888-397-7352 (office).');
}
$allowedForms = ['contact', 'valuation', 'buyer', 'showing', 'newsletter', 'rockin'];
$safeForm = in_array($type, $allowedForms, true) ? $type : 'contact';
$safePage = (preg_match('#^/[A-Za-z0-9._/-]*$#', $page) && strpos($page, '..') === false) ? $page : '';
$next = '/thank-you.html?form=' . rawurlencode($safeForm);
if ($safePage !== '') $next .= '&page=' . rawurlencode($safePage);
respond(true, '', $next);
