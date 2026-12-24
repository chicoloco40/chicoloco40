<?php
// Load API key safely from environment variable (never hardcode keys in GitHub!)
$odooUrl = getenv('ODOO_MCP_URL') ?: 'https://odoo.com';
$odooApiKey = getenv('ODOO_API_KEY') ?: 'PASTE_YOUR_API_KEY_IN_SERVER_ENV';

function callOdooEndpoint(string $url, string $apiKey, array $payload): array {
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_POST           => true,
        CURLOPT_HTTPHEADER     => [
            'Content-Type: application/json',
            'Authorization: Bearer ' . $apiKey,
        ],
        CURLOPT_POSTFIELDS     => json_encode($payload),
        CURLOPT_TIMEOUT        => 15,
    ]);

    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $error    = curl_error($ch);
    curl_close($ch);

    if ($error) {
        return ['ok' => false, 'error' => $error];
    }

    return [
        'ok'     => $httpCode >= 200 && $httpCode < 300,
        'status' => $httpCode,
        'data'   => json_decode($response, true) ?? $response,
    ];
}

// Example MCP initialization ping
$result = callOdooEndpoint($odooUrl, $odooApiKey, [
    'jsonrpc' => '2.0',
    'id'      => 1,
    'method'  => 'initialize',
    'params'  => [
        'protocolVersion' => '2024-11-05',
        'capabilities'    => new stdClass(),
        'clientInfo'      => [
            'name'    => 'WR-Beats-PRO-Client',
            'version' => '1.0.0',
        ],
    ],
]);

header('Content-Type: application/json');
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES);
