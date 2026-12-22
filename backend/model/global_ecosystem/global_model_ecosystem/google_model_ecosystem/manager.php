<?php
declare(strict_types=1);

/** Provider-neutral, secret-free Google ecosystem model contract. */
final class GoogleProviderReference
{
    public function __construct(
        public readonly ?string $projectId = null,
        public readonly ?string $region = null,
        public readonly ?string $service = null,
        public readonly string $environment = 'development'
    ) {}

    public function validate(): self
    {
        if ($this->projectId !== null && trim($this->projectId) === '') throw new InvalidArgumentException('project_id cannot be blank');
        if ($this->region !== null && trim($this->region) === '') throw new InvalidArgumentException('region cannot be blank');
        if ($this->service !== null && trim($this->service) === '') throw new InvalidArgumentException('service cannot be blank');
        if (!in_array($this->environment, ['development','staging','production'], true)) throw new InvalidArgumentException('Unsupported environment');
        return $this;
    }

    public function toArray(): array
    {
        return ['project_id'=>$this->projectId,'region'=>$this->region,'service'=>$this->service,'environment'=>$this->environment];
    }
}
