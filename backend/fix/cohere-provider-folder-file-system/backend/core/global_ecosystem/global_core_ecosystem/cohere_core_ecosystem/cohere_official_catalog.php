<?php
/**
 * Official Cohere product/model/API inventory snapshot.
 * Source date: 2026-12-01. Availability varies by model, platform and account.
 */
return [
    'source_date' => '2026-12-01',
    'sources' => [
        'products' => 'https://cohere.com/products',
        'models' => 'https://docs.cohere.com/docs/models',
        'api' => 'https://docs.cohere.com/reference/about',
        'platforms' => 'https://docs.cohere.com/docs/get-started-installation',
    ],
    'products' => [
        'North', 'Compass', 'Command', 'Embed', 'Rerank', 'Parse', 'Cohere Transcribe',
    ],
    'model_families' => [
        'command' => [
            'command-a-plus-05-2026', 'command-a-03-2025',
            'command-r7b-12-2024', 'command-a-translate-08-2025',
            'command-a-reasoning-08-2025', 'command-a-vision-07-2025',
            'command-r-08-2024', 'command-r-plus-08-2024',
        ],
        'north' => ['north-small-translate-1.0', 'north-mini-code-1.0'],
        'embed' => [
            'embed-v5.0-pro', 'embed-v5.0-fast', 'embed-v4.0',
            'embed-english-v3.0', 'embed-english-light-v3.0',
            'embed-multilingual-v3.0', 'embed-multilingual-light-v3.0',
        ],
        'rerank' => [
            'rerank-v5.0-pro', 'rerank-v5.0-fast', 'rerank-v4.0-pro',
            'rerank-v4.0-fast', 'rerank-v3.5', 'rerank-english-v3.0',
            'rerank-multilingual-v3.0',
        ],
        'parse' => ['parse-v5.0'],
        'transcribe' => ['cohere-transcribe-03-2026', 'cohere-transcribe-arabic-07-2026'],
        'aya' => [
            'tiny-aya-global', 'tiny-aya-earth', 'tiny-aya-fire',
            'tiny-aya-water', 'c4ai-aya-expanse-32b', 'c4ai-aya-vision-32b',
        ],
    ],
    'api_endpoints' => [
        ['name' => 'Chat', 'method' => 'POST', 'path' => '/v2/chat'],
        ['name' => 'Embed', 'method' => 'POST', 'path' => '/v2/embed'],
        ['name' => 'Rerank', 'method' => 'POST', 'path' => '/v2/rerank'],
        ['name' => 'Parse', 'method' => 'POST', 'path' => '/v2/parse'],
        ['name' => 'Audio Transcriptions', 'method' => 'POST', 'path' => '/v2/audio/transcriptions'],
    ],
    'access_platforms' => [
        'Cohere Platform', 'Model Vault', 'Private Deployments',
        'Amazon Bedrock', 'Amazon SageMaker', 'Microsoft Azure AI Foundry',
        'Oracle OCI Generative AI Service', 'OpenRouter',
    ],
    'sdk_languages' => ['Python', 'TypeScript', 'Java', 'Go'],
    'coverage_note' => 'Live model-catalogue snapshot only; legacy/deprecated/retired IDs excluded. Availability varies.',
];
