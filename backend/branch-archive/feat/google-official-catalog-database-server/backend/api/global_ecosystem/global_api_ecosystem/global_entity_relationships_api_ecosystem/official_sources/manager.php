<?php
/** API-facing contract adapter; CORE remains the source of truth. */
final class OfficialSourcesAPIManager
{
    public function __construct(private OfficialSourceRegistryManager $core) {}

    public function status(): array
    {
        return ['success' => true, 'api_mode' => 'READ_ONLY_ADAPTER', 'core' => $this->core->status()];
    }

    public function listSources(?string $jurisdiction = null, ?string $authorityType = null): array
    {
        return $this->core->listSources($jurisdiction, $authorityType);
    }
}
