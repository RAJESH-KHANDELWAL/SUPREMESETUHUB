<?php
declare(strict_types=1);
/** Read-only architecture metadata manager for GlobalSetuHub. */
return new class {
 private array $data;
 public function __construct() { $this->data=json_decode((string)file_get_contents(__DIR__.'/ecosystem_manifest.json'),true,512,JSON_THROW_ON_ERROR); }
 public function getMetadata(): array { return $this->data; }
 public function getReadiness(): array { return ['success'=>true,'ecosystem_id'=>$this->data['ecosystem_id'],'architecture_ready'=>true,'runtime_ready'=>false,'production_ready'=>false,'status'=>'ARCHITECTURE_FOUNDATION']; }
};
