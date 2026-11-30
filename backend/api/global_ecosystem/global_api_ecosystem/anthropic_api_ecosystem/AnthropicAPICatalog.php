<?php
declare(strict_types=1);

/** Static Anthropic API family inventory. */
final class AnthropicAPICatalog
{
    private const ITEMS = [
        [
            'id' => 'messages',
            'name' => 'Messages API',
            'folder' => 'anthropic_messages_api_ecosystem',
            'status' => 'DOCUMENTED',
            'methods' => ['POST /v1/messages'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/messages',
        ],
        [
            'id' => 'batches',
            'name' => 'Message Batches API',
            'folder' => 'anthropic_batches_api_ecosystem',
            'status' => 'DOCUMENTED',
            'methods' => ['POST /v1/messages/batches', 'GET /v1/messages/batches', 'GET /v1/messages/batches/{message_batch_id}', 'POST /v1/messages/batches/{message_batch_id}/cancel', 'DELETE /v1/messages/batches/{message_batch_id}', 'GET /v1/messages/batches/{message_batch_id}/results'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/messages/batches',
        ],
        [
            'id' => 'models',
            'name' => 'Models API',
            'folder' => 'anthropic_models_api_ecosystem',
            'status' => 'DOCUMENTED',
            'methods' => ['GET /v1/models', 'GET /v1/models/{model_id}'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/models',
        ],
        [
            'id' => 'token_counting',
            'name' => 'Token Counting API',
            'folder' => 'anthropic_token_counting_api_ecosystem',
            'status' => 'DOCUMENTED',
            'methods' => ['POST /v1/messages/count_tokens'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/messages/count_tokens',
        ],
        [
            'id' => 'files',
            'name' => 'Files API',
            'folder' => 'anthropic_files_api_ecosystem',
            'status' => 'DOCUMENTED',
            'methods' => ['POST /v1/files', 'GET /v1/files', 'GET /v1/files/{file_id}', 'DELETE /v1/files/{file_id}'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/files',
        ],
        [
            'id' => 'skills',
            'name' => 'Skills API',
            'folder' => 'anthropic_skills_api_ecosystem',
            'status' => 'PREVIEW',
            'methods' => ['POST /v1/skills', 'GET /v1/skills'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/skills',
        ],
        [
            'id' => 'agents',
            'name' => 'Managed Agents API',
            'folder' => 'anthropic_agents_api_ecosystem',
            'status' => 'BETA',
            'methods' => ['POST /v1/agents', 'GET /v1/agents', 'GET /v1/agents/{agent_id}'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/agents',
        ],
        [
            'id' => 'sessions',
            'name' => 'Managed Agent Sessions API',
            'folder' => 'anthropic_sessions_api_ecosystem',
            'status' => 'BETA',
            'methods' => ['POST /v1/sessions', 'GET /v1/sessions/{session_id}', 'GET /v1/sessions/{session_id}/events/stream'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/sessions',
        ],
        [
            'id' => 'environments',
            'name' => 'Managed Agent Environments API',
            'folder' => 'anthropic_environments_api_ecosystem',
            'status' => 'BETA',
            'methods' => ['POST /v1/environments', 'GET /v1/environments', 'GET /v1/environments/{environment_id}'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/environments',
        ],
        [
            'id' => 'admin_workspaces',
            'name' => 'Admin API and Workspaces',
            'folder' => 'anthropic_admin_workspaces_api_ecosystem',
            'status' => 'DOCUMENTED',
            'methods' => ['Admin API endpoints; individual operations require reference verification'],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/admin',
        ],
        [
            'id' => 'managed_agents',
            'name' => 'Managed Agents API umbrella',
            'folder' => 'anthropic_managed_agents_api_ecosystem',
            'status' => 'UMBRELLA',
            'methods' => [],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/agents-and-tools/managed-agents/overview',
        ],
        [
            'id' => 'tool_use',
            'name' => 'Tool Use capability',
            'folder' => 'anthropic_tool_use_api_ecosystem',
            'status' => 'CAPABILITY_NOT_STANDALONE_ENDPOINT',
            'methods' => [],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview',
        ],
        [
            'id' => 'auth_identity',
            'name' => 'Authentication and Workload Identity',
            'folder' => 'anthropic_auth_identity_ecosystem',
            'status' => 'AUTHENTICATION_CAPABILITY_NOT_PRODUCT_API',
            'methods' => [],
            'official_documentation_url' => 'https://platform.claude.com/docs/en/api/overview',
        ]
    ];

    public static function list(): array
    {
        return self::ITEMS;
    }

    public static function get(string $apiId): ?array
    {
        $needle = strtolower(trim($apiId));
        if ($needle === '') {
            return null;
        }
        foreach (self::ITEMS as $item) {
            if (strtolower($item['id']) === $needle || strtolower($item['folder']) === $needle) {
                return $item;
            }
        }
        return null;
    }
}
