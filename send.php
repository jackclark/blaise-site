<?php
// Form handler for blaisebrogan.com (same method and safety as theodeblic.fr).
// Today it takes one form, "review". Add more forms to $FORMS below as the site grows.
//
// The destination address is NOT stored in this repository. It lives in a private
// file one level above the website folder: <home>/.blaisebrogan-mail.php
//   <?php return ['to' => 'someone@example.com'];

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function done($ok, $code = 200, $why = '') {
    // Private one-line log (no message content) so failures can be traced.
    $lf = dirname($_SERVER['DOCUMENT_ROOT']) . '/.blaisebrogan-mail.log';
    @file_put_contents($lf, gmdate('c') . ' ' . ($ok ? 'ok' : 'fail') . ' ' . $code . ' ' . $why . "\n", FILE_APPEND | LOCK_EX);
    http_response_code($code);
    echo json_encode(['ok' => $ok]);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { http_response_code(405); echo json_encode(['ok' => false]); exit; }

// Only accept posts coming from our own pages.
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
$host = strtolower((string) parse_url($origin, PHP_URL_HOST));
if (!preg_match('/(^|\.)blaisebrogan\.com$/', $host)) done(false, 403, 'origin ' . $host);

// Spam trap: a hidden field humans never fill in, and a minimum time on the page.
if (trim((string) ($_POST['fax_ref'] ?? '')) !== '') done(true, 200, 'honeypot filled (no email sent)'); // pretend success
if ((int) ($_POST['t'] ?? 0) < 2500) done(false, 400, 'too fast');

// Simple rate limit: 5 messages per hour per visitor.
$ip = $_SERVER['REMOTE_ADDR'] ?? 'x';
$rl = sys_get_temp_dir() . '/bb_rl_' . md5($ip);
$now = time();
$hits = [];
if (is_file($rl)) {
    foreach (explode("\n", (string) file_get_contents($rl)) as $t) {
        if ((int) $t > $now - 3600) $hits[] = (int) $t;
    }
}
if (count($hits) >= 5) done(false, 429, 'rate limit');
$hits[] = $now;
@file_put_contents($rl, implode("\n", $hits), LOCK_EX);

// Clean the fields. Single-line fields lose line breaks (stops header injection).
function one($k, $max) {
    $v = (string) ($_POST[$k] ?? '');
    $v = preg_replace('/[\r\n\t]+/', ' ', $v);
    return trim(mb_substr($v, 0, $max));
}
function many($k, $max) {
    $v = str_replace("\r", '', (string) ($_POST[$k] ?? ''));
    return trim(mb_substr($v, 0, $max));
}

// Each form builds its own subject and body, or rejects the post.
// A future contact form would add 'contact' => function () { ... } here.
$FORMS = [
    'review' => function () {
        $rating = (int) ($_POST['rating'] ?? 0);
        $quote  = many('quote', 200);
        $name   = one('name', 60);
        if ($rating < 1 || $rating > 5 || $quote === '') done(false, 400, 'review: invalid rating/quote');
        $stars = str_repeat('★', $rating) . str_repeat('☆', 5 - $rating);
        $who = $name === '' ? 'Anonymous' : $name;
        return [
            'subject' => "$stars review from $who",
            'body'    => "Rating: $stars ($rating/5)\nName: $who\n\nReview:\n$quote\n",
            'replyTo' => null,
        ];
    },
];

$form = (string) ($_POST['form'] ?? '');
if (!isset($FORMS[$form])) done(false, 400, 'unknown form');
$mail = $FORMS[$form]();

// Private config, kept outside the website folder and outside GitHub.
$cfgFile = dirname($_SERVER['DOCUMENT_ROOT']) . '/.blaisebrogan-mail.php';
$cfg = is_file($cfgFile) ? include $cfgFile : null;
$to = is_array($cfg) ? ($cfg['to'] ?? '') : '';
if (!filter_var($to, FILTER_VALIDATE_EMAIL)) done(false, 500, 'no destination configured');

$from = 'noreply@blaisebrogan.com';
$headers = [
    'From: ' . mb_encode_mimeheader('Blaise Brogan website', 'UTF-8') . ' <' . $from . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
];
// For forms that collect an email: a quoted or encoded display name, so commas or
// angle brackets in a name cannot be read as extra addresses.
if (!empty($mail['replyTo']) && filter_var($mail['replyTo'][1], FILTER_VALIDATE_EMAIL)) {
    [$rn, $re] = $mail['replyTo'];
    $rn = preg_match('/[^\x20-\x7e]/', $rn) ? mb_encode_mimeheader($rn, 'UTF-8') : '"' . addcslashes($rn, '"\\') . '"';
    $headers[] = 'Reply-To: ' . $rn . ' <' . $re . '>';
}
$ok = mail($to, mb_encode_mimeheader($mail['subject'], 'UTF-8'), $mail['body'], implode("\r\n", $headers), '-f' . $from);
done((bool) $ok, $ok ? 200 : 500, $form . ' mail() ' . ($ok ? 'accepted' : 'refused'));
