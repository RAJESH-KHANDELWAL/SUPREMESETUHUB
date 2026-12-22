<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 9);
require_once $repoRoot . '/backend/model/global_ecosystem/global_model_ecosystem/google_model_ecosystem/manager.php';

function expectGoogleModel(bool $condition, string $message): void { if (!$condition) throw new RuntimeException($message); }
$reference = new GoogleProviderReference('demo-project','asia-south1',null,'production');
expectGoogleModel($reference->validate() === $reference, 'Valid Google provider reference should pass.');
expectGoogleModel(($reference->toArray()['environment'] ?? null) === 'production', 'Environment must be preserved.');
try { (new GoogleProviderReference(' ',null,null))->validate(); throw new RuntimeException('Blank project ID was accepted.'); } catch (InvalidArgumentException $e) { expectGoogleModel($e->getMessage() === 'project_id cannot be blank', 'Unexpected project validation error.'); }
try { (new GoogleProviderReference(null,null,null,'preview'))->validate(); throw new RuntimeException('Unsupported environment was accepted.'); } catch (InvalidArgumentException $e) { expectGoogleModel($e->getMessage() === 'Unsupported environment', 'Unexpected environment validation error.'); }
echo "GOOGLE MODEL PHP TESTS: PASS\n";
