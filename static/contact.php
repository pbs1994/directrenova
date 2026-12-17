<?php
/**
 * DirectRenova — réception du formulaire de devis (OVH mutualisé, PHP 8).
 * Règle : une demande n'est jamais rejetée sur simple soupçon ; elle est signalée
 * (« Spam probable » dans l'objet). Seul un échec Turnstile, s'il est activé, bloque.
 */
declare(strict_types=1);

$cfg = [
    'to'        => 'directrenova@hotmail.com',
    'from'      => 'site@directrenova.com',   // adresse du domaine (OVH : doit exister ou être un alias)
    'turnstile' => '',                         // clé secrète Cloudflare Turnstile (laisser vide pour désactiver)
];
if (is_file(__DIR__ . '/contact-config.php')) {
    $cfg = array_merge($cfg, (array) require __DIR__ . '/contact-config.php');
}

$wantsJson = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');

function reply(bool $ok, string $error = ''): never {
    global $wantsJson;
    if ($wantsJson) {
        http_response_code($ok ? 200 : 400);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'error' => $error], JSON_UNESCAPED_UNICODE);
    } elseif ($ok) {
        header('Location: /merci/', true, 303);
    } else {
        http_response_code(400);
        header('Content-Type: text/html; charset=utf-8');
        echo '<p>' . htmlspecialchars($error) . '</p><p><a href="/contact/">Retour au formulaire</a> ou appelez le 07 60 17 98 24.</p>';
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: /contact/', true, 303);
    exit;
}

function field(string $k, int $max = 200): string {
    $v = $_POST[$k] ?? '';
    if (!is_string($v)) return '';
    $v = trim(str_replace(["\r", "\0"], '', $v));
    return mb_substr($v, 0, $max);
}
function listField(string $k): array {
    $v = $_POST[$k] ?? [];
    if (!is_array($v)) return [];
    return array_slice(array_map(fn($x) => mb_substr(trim((string) $x), 0, 60), $v), 0, 12);
}

// Cloudflare Turnstile (optionnel)
if ($cfg['turnstile'] !== '') {
    $token = $_POST['cf-turnstile-response'] ?? '';
    $ctx = stream_context_create(['http' => [
        'method' => 'POST',
        'header' => 'Content-Type: application/x-www-form-urlencoded',
        'content' => http_build_query(['secret' => $cfg['turnstile'], 'response' => $token, 'remoteip' => $_SERVER['REMOTE_ADDR'] ?? '']),
        'timeout' => 8,
    ]]);
    $res = json_decode((string) @file_get_contents('https://challenges.cloudflare.com/turnstile/v0/siteverify', false, $ctx), true);
    if (!($res['success'] ?? false)) reply(false, 'La vérification anti-robot a échoué. Rechargez la page et réessayez.');
}

$prenom  = field('prenom', 80);
$nom     = field('nom', 80);
$tel     = field('telephone', 40);
$email   = field('email', 120);
$cp      = field('code_postal', 10);
$commune = field('commune', 80);
$delai   = field('delai', 60);
$surface = field('surface', 5);
$message = field('message', 4000);
$travaux = listField('travaux');
$pieces  = listField('pieces');
$hp      = field('site_web', 200);
$bien    = field('bien', 40);
$rappel  = listField('rappel');
$profil  = field('profil', 20);
$societe = field('societe', 120);
$profils = ['particulier' => 'Particulier', 'professionnel' => 'Professionnel', 'entreprise' => 'Entreprise du bâtiment (sous-traitance)'];
$profilTxt = $profils[$profil] ?? '-';

if ($prenom === '' && $nom === '' && $tel === '') {
    reply(false, 'Indiquez au moins votre nom et votre téléphone pour être rappelé.');
}

// Signaux de spam : on signale, on ne bloque pas
$flags = [];
if ($hp !== '') $flags[] = 'champ caché rempli';
$digits = preg_replace('/\D/', '', $tel);
if (strlen($digits) < 9 || strlen($digits) > 13) $flags[] = 'téléphone inhabituel';
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) $flags[] = 'e-mail invalide';
if (preg_match_all('#https?://#i', $message) > 1) $flags[] = 'liens dans le message';
if ($cp !== '' && !preg_match('/^\d{5}$/', $cp)) $flags[] = 'code postal invalide';

$surfaceTxt = $surface === '' ? '-' : ((int) $surface >= 150 ? '150 m² et plus' : ((int) $surface) . ' m²');
$lines = [
    'Nouvelle demande de devis depuis directrenova.com',
    '',
    'Profil    : ' . $profilTxt,
    'Société   : ' . ($societe ?: '-'),
    'Nom       : ' . trim("$prenom $nom"),
    'Téléphone : ' . $tel,
    'E-mail    : ' . ($email ?: '-'),
    'Lieu      : ' . trim("$cp $commune"),
    '',
    'Travaux   : ' . ($travaux ? implode(', ', $travaux) : '-'),
    'Bien      : ' . ($bien ?: '-'),
    'Pièces    : ' . ($pieces ? implode(', ', $pieces) : '-'),
    'Surface   : ' . $surfaceTxt,
    'Délai     : ' . ($delai ?: '-'),
    'Rappel    : ' . ($rappel ? implode(', ', $rappel) : '-'),
    '',
    'Description :',
    $message !== '' ? $message : '-',
    '',
    '---',
    'Envoyé le ' . date('d/m/Y à H:i') . ' depuis ' . ($_SERVER['REMOTE_ADDR'] ?? '?'),
];
if ($flags) $lines[] = 'Signaux de spam : ' . implode(', ', $flags);

// Photos jointes (facultatives) : 6 au plus, 8 Mo chacune, 20 Mo au total
$photos = [];
$total = 0;
if (!empty($_FILES['photos']['name']) && is_array($_FILES['photos']['name'])) {
    $finfo = class_exists('finfo') ? new finfo(FILEINFO_MIME_TYPE) : null;
    $allowed = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp', 'image/heic' => 'heic', 'image/heif' => 'heif'];
    foreach ($_FILES['photos']['name'] as $i => $name) {
        if (count($photos) >= 6) break;
        if (($_FILES['photos']['error'][$i] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_OK) continue;
        $tmp  = $_FILES['photos']['tmp_name'][$i];
        $size = (int) $_FILES['photos']['size'][$i];
        if ($size <= 0 || $size > 8 * 1024 * 1024 || $total + $size > 20 * 1024 * 1024) continue;
        $mime = $finfo ? (string) $finfo->file($tmp) : (string) ($_FILES['photos']['type'][$i] ?? '');
        if (!is_uploaded_file($tmp)) continue;
        if (!isset($allowed[$mime])) continue;
        $data = file_get_contents($tmp);
        if ($data === false) continue;
        $total += $size;
        $photos[] = ['name' => 'photo-' . (count($photos) + 1) . '.' . $allowed[$mime], 'mime' => $mime, 'data' => $data];
    }
}
$lines[] = 'Photos jointes : ' . count($photos);

$subject = ($flags ? '[Spam probable] ' : '') . ($profil === 'entreprise' ? 'Sous-traitance : ' : 'Demande de devis : ') . trim(($societe ? "$societe, " : '') . "$prenom $nom") . ($cp ? " ($cp)" : '');
$headers = [
    'From: DirectRenova <' . $cfg['from'] . '>',
    'MIME-Version: 1.0',
    'X-Mailer: directrenova.com',
];
if ($email !== '' && filter_var($email, FILTER_VALIDATE_EMAIL)) {
    $headers[] = 'Reply-To: ' . $email;
}
$text = implode("\n", $lines);

if ($photos) {
    $boundary = 'dr-' . bin2hex(random_bytes(12));
    $headers[] = 'Content-Type: multipart/mixed; boundary="' . $boundary . '"';
    $body  = "--$boundary\r\n";
    $body .= "Content-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n";
    $body .= chunk_split(base64_encode($text)) . "\r\n";
    foreach ($photos as $p) {
        $body .= "--$boundary\r\n";
        $body .= 'Content-Type: ' . $p['mime'] . '; name="' . $p['name'] . "\"\r\n";
        $body .= "Content-Transfer-Encoding: base64\r\n";
        $body .= 'Content-Disposition: attachment; filename="' . $p['name'] . "\"\r\n\r\n";
        $body .= chunk_split(base64_encode($p['data'])) . "\r\n";
    }
    $body .= "--$boundary--\r\n";
} else {
    $headers[] = 'Content-Type: text/plain; charset=UTF-8';
    $headers[] = 'Content-Transfer-Encoding: 8bit';
    $body = $text;
}

$sent = mail(
    $cfg['to'],
    '=?UTF-8?B?' . base64_encode($subject) . '?=',
    $body,
    implode("\r\n", $headers),
    '-f' . $cfg['from']
);

// Copie de secours hors du web si l'envoi échoue
if (!$sent) {
    @file_put_contents(__DIR__ . '/../devis-non-envoyes.log', $text . "\n\n", FILE_APPEND | LOCK_EX);
    reply(false, "L'envoi n'a pas abouti. Appelez-nous au 07 60 17 98 24.");
}
reply(true);
